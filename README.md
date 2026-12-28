# 🇮🇪 Ireland Data Centre Cooling, Power & Carbon Optimiser

![Hero](assets/hero.svg)
*Illustrative photorealistic render — not a real site.*

**▶ Watch the narrated HD project presentation** — `assets/narrated_hd.mp4` (professional audio explains the engineering work, methods and headline results).

By **Atigbi Egbaseimokumor** — MSc Renewable & Sustainable Energy Engineering, BEng Marine Engineering · [GitHub](https://github.com/Egbas-ati)

Dublin hyperscale/colocation **screening model**: IT load, PUE, cooling (air-cooled chiller / free-air adiabatic / direct liquid / liquid + heat reuse), UPS & distribution losses, diesel backup testing, battery peak shaving, grid carbon, water (WUE), heat reuse, CAPEX/OPEX/NPV, CRU 80% additional-renewables gap, sensitivity & Monte Carlo.

## Headline results (default, calculated)
20 MW IT, 75% utilisation, €160/MWh, 40% renewables, 5 MW/10 MWh battery:

| Scenario | PUE | MWh/yr | CO₂e t/yr | Water m³/yr | OPEX €m/yr | CAPEX €m |
|---|---|---|---|---|---|---|
| Air-cooled chiller | 1.342 | 176,316 | 24,114 | 19,710 | 30.0 | 184 |
| Free-air / adiabatic | 1.155 | 151,815 | 20,787 | 59,130 | 25.8 | 200 |
| Direct liquid cooling | **1.095** | **143,941** | **19,718** | 10,512 | 24.5 | 234 |
| Liquid + heat reuse | 1.097 | 144,204 | 19,754 | 10,512 | **22.9** | 252 |

Liquid cooling saves ~32,375 MWh/yr and ~4,396 tCO₂e/yr vs chiller; heat reuse adds ~€1.61m/yr revenue. Honest trade-off: liquid CAPEX is higher, so 15-yr NPV cost is similar to baseline — free-air has lowest NPV cost in default. CRU 80% gap at 40% renewable share ≈57,576 MWh/yr (liquid).

![PUE results](assets/results.svg)

## Data provenance — read this
- **Published:** Met Éireann Dublin Airport 1991–2020 monthly temperatures; SEAI 2024 grid factor 226.3 gCO₂/kWh & diesel 2.682 kgCO₂/L; EPA 224 g/kWh 2024; CRU Dec 2025 connection policy (22% of demand 2024, generation/storage matching MIC, ≥80% additional Irish renewables).
- **Assumed:** COP curves, free-cooling fractions, UPS/distribution/aux losses, WUE, CAPEX, prices, battery spread, diesel test regime.
- **Synthetic:** flat monthly IT profile; no site telemetry.
- **Calculated:** all outputs. Full detail: [docs/data_sources.md](docs/data_sources.md), [docs/methodology.md](docs/methodology.md).
- **Screening only** — not MEP design, planning, grid-connection, EPA licensing or compliance advice.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
PYTHONPATH=src pytest tests -q   # 18 tests
python examples/run_default.py
```
SQL: `sql/schema.sql` + 12 analyst queries `sql/queries.sql` (SQLite sample in `sample_data/`). Power BI-ready CSVs + 28 DAX measures in `powerbi/` (no .pbix claimed).

## Skills demonstrated
Data centre cooling & PUE/WUE · power systems & UPS · BESS peak shaving · carbon accounting (location/market) · heat reuse · Python/Streamlit/Plotly · SQL · Power BI/DAX · Monte Carlo · Irish energy policy (CRU/EirGrid/SEAI)
