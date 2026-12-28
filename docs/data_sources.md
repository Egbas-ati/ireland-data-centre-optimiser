# Data sources & provenance (accessed 28 Dec 2026)
## Published / measured
- Met Éireann Dublin Airport 1991–2020 averages: monthly mean T 5.2…15.4…5.5 °C, annual 9.7 °C. https://www.met.ie/cms/assets/uploads/2023/08/dublin_9120.htm
- SEAI 2024 provisional electricity factor 226.3 gCO2/kWh; diesel 2.682 kgCO2/L — reproduced in EPA licence filing for Amazon Data Services Ireland. https://leap.epa.ie/docs/4961193e-ebe1-48da-bd37-4050038527bb.pdf ; SEAI: https://www.seai.ie/data-and-insights/seai-statistics/conversion-factors
- EPA Ireland GHG 1990–2024: power intensity 224 gCO2/kWh in 2024. https://www.epa.ie/publications/monitoring--assessment/climate-change/air-emissions/EPA-Final-GHG-Emissions-Report-1990-2024.pdf
- CRU Dec 2025 connection policy: data centres 22% of national demand 2024; new centres generation/storage matching MIC; ≥80% annual demand additional Irish renewables. https://www.cru.ie/about-us/news/the-cru-publishes-its-decision-on-new-electricity-connection-policy-for-data-centres/
- EirGrid/CSO context via CRU above (22% 2024, forecast 31% 2034).
## Assumed (screening defaults, user-editable)
Cooling COP curves/free-cooling fractions, UPS/distribution/aux losses, WUE, CAPEX €/MW, battery €350k/MWh & €60/MWh spread, electricity €160/MWh, carbon €80/t, diesel 0.27 L/kWh & 24 test h/yr, heat €35/MWh.
## Synthetic
Monthly profile shape only (flat IT utilisation); no measured site telemetry.
## Calculated
PUE, energy, water, CO2e, costs, NPV, CRU-80% gap, sensitivity, Monte Carlo.
## Limitations
Screening only — not MEP design, planning, grid-connection, EPA licence or compliance advice. No hourly weather/price/carbon, redundancy (N+1/2N), part-load curves, humidity, water stress, embodied carbon, or SEM trading modelled in detail.
