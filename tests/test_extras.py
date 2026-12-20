"""Offline tests voor de 2Y- en VIX-uitbreiding (geen netwerk nodig)."""
import datetime as dt

import numpy as np
import pandas as pd
import pytest

from tracker import datasources as ds
from tracker.config import load_config
from tracker.history import COLUMNS, merge_rows, to_timeseries
from tracker.signals import (status_ust2y, status_vix, confirming_statuses,
                             all_statuses, overall_status)

CFG = load_config()


def _daily(start, end, f):
    idx = pd.bdate_range(start, end)
    return pd.Series([f(i) for i in range(len(idx))], index=idx, dtype="float64")


@pytest.fixture
def fake_sources(monkeypatch):
    def fake_fred(series_id, start):
        s = {
            "DGS10": _daily("2025-01-01", "2027-12-31", lambda i: 4.0 + 0.001 * i),
            "BAMLH0A0HYM2": _daily("2025-01-01", "2027-12-31", lambda i: 3.0),
            "DGS2": _daily("2025-01-01", "2027-12-31", lambda i: 3.5 + 0.002 * i),
            "DFEDTARU": pd.Series(4.0, index=pd.date_range("2025-01-01", "2027-12-31"), dtype="float64"),
            "VIXCLS": _daily("2025-01-01", "2027-12-31", lambda i: 15.0 + (i % 10)),
        }[series_id]
        return s[s.index >= pd.Timestamp(start)]

    monkeypatch.setattr(ds, "fetch_fred", fake_fred)
    monkeypatch.setattr(ds, "fetch_close", lambda t, start: _daily("2025-01-01", "2027-12-31", lambda i: 60.0 + 0.01 * i))
    monkeypatch.setattr(ds, "ttm_yield_series", lambda t, start: _daily("2025-01-01", "2027-12-31", lambda i: 5.0))


def test_weekly_frame_has_new_columns(fake_sources):
    f = ds.build_weekly_frame(CFG, start=dt.date(2026, 6, 1), end=dt.date(2026, 12, 11))
    for c in ("ust2y_close", "fedfunds_upper", "vix_close", "vix_week_max"):
        assert c in f.columns and f[c].notna().all(), c
    assert (f["vix_week_max"] >= f["vix_close"]).all()
    assert set(f.columns) <= set(COLUMNS) | {"week_end"}


def test_optional_sources_never_block(fake_sources, monkeypatch):
    orig = ds.fetch_fred
    def flaky(series_id, start):
        if series_id in ("DGS2", "DFEDTARU", "VIXCLS"):
            raise RuntimeError("down")
        return orig(series_id, start)
    monkeypatch.setattr(ds, "fetch_fred", flaky)
    f = ds.build_weekly_frame(CFG, start=dt.date(2026, 6, 1), end=dt.date(2026, 12, 11))
    assert f["ust10y_close"].notna().all()          # kern blijft werken
    assert f["ust2y_close"].isna().all() and f["vix_close"].isna().all()
    df = to_timeseries(merge_rows(pd.DataFrame(columns=COLUMNS), f))
    c = confirming_statuses(df, CFG)
    assert c["ust2y"].status == "GEEN DATA" and c["vix"].status == "GEEN DATA"


def test_old_history_without_new_columns_still_loads(tmp_path):
    from tracker.history import load_history
    old = pd.read_csv("data/history.csv")
    old = old.drop(columns=[c for c in ("ust2y_close", "fedfunds_upper", "vix_close", "vix_week_max") if c in old.columns])
    p = tmp_path / "h.csv"; old.to_csv(p, index=False)
    h = load_history(p)
    assert list(h.columns) == COLUMNS and h["ust2y_close"].isna().all()


def _df(y2, ffr, vix, y10=5.0):
    return pd.DataFrame({"week_end": [pd.Timestamp("2026-12-04")], "ust2y_close": [y2], "fedfunds_upper": [ffr],
                         "vix_close": [vix], "vix_week_max": [vix], "ust10y_close": [y10]})


@pytest.mark.parametrize("y2,ffr,exp", [
    (4.10, 4.00, "GROEN"), (4.00, 4.00, "GROEN"), (4.25, 4.00, "GEEL"), (3.74, 4.00, "GEEL"),
    (4.82, 4.00, "GEEL"), (5.00, 4.00, "ROOD"), (2.90, 4.00, "ROOD")])
def test_ust2y_levels(y2, ffr, exp):
    assert status_ust2y(_df(y2, ffr, 15), CFG).status == exp


@pytest.mark.parametrize("v,exp", [(14.8, "GROEN"), (19.99, "GROEN"), (20, "GEEL"), (29.9, "GEEL"), (30, "ROOD"), (35.89, "ROOD")])
def test_vix_levels(v, exp):
    assert status_vix(_df(4.0, 4.0, v), CFG).status == exp


def test_confirming_do_not_change_overall():
    df = _df(5.2, 4.0, 40.0)      # beide rood
    core = pd.DataFrame({"ust10y_close": [4.0], "ust10y_max_consec_days_above_trigger": [0],
                         "kre_close": [70.0], "kre_drawdown_pct": [-2.0], "kre_52w_high": [71.0], "hy_oas": [3.0]})
    st = all_statuses(core, CFG)
    assert overall_status(st) == "GROEN"
    assert confirming_statuses(df, CFG)["ust2y"].status == "ROOD"


# ---------------------------------------------------------------- FRED-toegang (403-fix)
class _Resp:
    def __init__(self, status=200, text="", js=None):
        self.status_code, self.text, self._js = status, text, js
    def json(self): return self._js
    def raise_for_status(self):
        if self.status_code >= 400:
            import requests
            raise requests.HTTPError(f"{self.status_code}", response=self)


def test_fred_uses_api_when_key_present(monkeypatch):
    calls = []
    def fake_get(url, params=None, headers=None, timeout=None):
        calls.append(url)
        return _Resp(js={"observations": [{"date": "2026-12-01", "value": "4.50"},
                                          {"date": "2026-12-02", "value": "."},
                                          {"date": "2026-12-03", "value": "4.60"}]})
    monkeypatch.setenv("FRED_API_KEY", "abc")
    monkeypatch.setattr(ds.requests, "get", fake_get)
    s = ds.fetch_fred("DGS10", dt.date(2026, 12, 1))
    assert list(s.values) == [4.5, 4.6] and len(s) == 2        # "." wordt weggefilterd
    assert calls == [ds.FRED_API]


def test_fred_api_failure_falls_back_to_csv(monkeypatch):
    def fake_get(url, params=None, headers=None, timeout=None):
        if url == ds.FRED_API:
            return _Resp(400, js={})
        return _Resp(text="observation_date,DGS10\n2026-12-01,4.5\n2026-12-02,.\n")
    monkeypatch.setenv("FRED_API_KEY", "abc")
    monkeypatch.setattr(ds.requests, "get", fake_get)
    assert list(ds.fetch_fred("DGS10", dt.date(2026, 12, 1)).values) == [4.5]


def test_fred_403_without_key_gives_clear_message(monkeypatch):
    monkeypatch.delenv("FRED_API_KEY", raising=False)
    monkeypatch.setattr(ds.requests, "get", lambda *a, **k: _Resp(403))
    with pytest.raises(RuntimeError, match="FRED_API_KEY"):
        ds.fetch_fred("DGS10", dt.date(2026, 12, 1))


def test_retry_on_temporary_errors(monkeypatch):
    seq = iter([_Resp(503), _Resp(429), _Resp(200, js={"observations": [{"date": "2026-12-01", "value": "1.0"}]})])
    monkeypatch.setenv("FRED_API_KEY", "abc")
    monkeypatch.setattr(ds.requests, "get", lambda *a, **k: next(seq))
    monkeypatch.setattr(ds.time, "sleep", lambda s: None)
    assert list(ds.fetch_fred("DGS10", dt.date(2026, 12, 1)).values) == [1.0]


def test_update_script_end_to_end(fake_sources, monkeypatch, tmp_path):
    """scripts/update.py bouwt, merge't en bewaart zonder netwerk; tweede run wist niets."""
    import importlib.util, pathlib
    spec = importlib.util.spec_from_file_location("update_script", pathlib.Path("scripts/update.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    target = tmp_path / "history.csv"
    monkeypatch.setattr(mod, "history_path", lambda cfg: target)
    monkeypatch.setenv("FRED_API_KEY", "abc")
    mod.run_update(weeks=20)
    first = pd.read_csv(target)
    assert len(first) >= 15 and first["vix_close"].notna().all()
    mod.run_update(weeks=4)
    second = pd.read_csv(target)
    assert len(second) == len(first)                       # niets verloren, niets dubbel
    assert set(first.week_end) == set(second.week_end)
