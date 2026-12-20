# Market Stability Tracker

Streamlit-dashboard met drie kernsignalen (10Y-rente, regionale banken/KRE, high yield credit spread) en twee
bevestigende indicatoren (2Y-rente vs Fed funds, VIX). Historiek op weekbasis in `data/history.csv`.

## Hoe de wekelijkse update werkt
`.github/workflows/weekly_update.yml` draait elke vrijdag 22:30 UTC en maandag 07:00 UTC op GitHub, ook als niemand
de app opent. De workflow haalt de data op (FRED via je secret `FRED_API_KEY`, KRE/HYG/AGG via Yahoo Finance), werkt
`data/history.csv` bij en commit dat bestand. De Streamlit-app leest die CSV.

## Eenmalige installatie
1. **Secret toevoegen:** repo -> Settings -> Secrets and variables -> Actions -> New repository secret.
   Name `FRED_API_KEY`, Secret = je sleutel (gratis via https://fredaccount.stlouisfed.org/apikeys).
2. **Schrijfrechten voor de workflow:** repo -> Settings -> Actions -> General -> Workflow permissions ->
   *Read and write permissions* -> Save.
3. **Eerste run:** Actions -> *Weekly history update* -> Run workflow -> vink *Volledige historiek opnieuw opbouwen* aan.
4. **Streamlit Cloud (alleen voor de Update-knop in de app):** app -> Settings -> Secrets ->
   `FRED_API_KEY = "je-sleutel"`.

## Handmatig draaien
```
export FRED_API_KEY="je-sleutel"        # PowerShell: $env:FRED_API_KEY="je-sleutel"
python scripts/update.py --weeks 4      # laatste weken bijwerken
python scripts/update.py --backfill     # hele historiek opnieuw opbouwen
streamlit run app.py
```

## Tests
`pip install pytest && python -m pytest -q tests` (geen internet nodig).

## Bestanden
- `config.yaml` - alle drempels
- `tracker/` - databronnen, signaallogica, grafieken, duidingsteksten
- `scripts/update.py` - update vanaf de commandoregel/CI
- `data/history.csv` - weekhistoriek (wordt nooit gewist, enkel aangevuld)
