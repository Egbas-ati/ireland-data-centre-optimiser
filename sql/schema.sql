CREATE TABLE dim_scenario(key TEXT PRIMARY KEY,scenario TEXT,cooling TEXT);
CREATE TABLE fact_scenario(scenario_key TEXT,scenario TEXT,pue REAL,total_mwh REAL,market_co2_t REAL,grid_co2_t REAL,water_m3 REAL,opex_eur REAL,capex_eur REAL,npv_cost_eur REAL,peak_mw REAL,shaved_peak_mw REAL,cru80_gap_mwh REAL,battery_value_eur REAL,heat_revenue_eur REAL);
CREATE TABLE fact_monthly(scenario_key TEXT,month INT,tamb_c REAL,it_mwh REAL,cooling_mwh REAL,total_mwh REAL,pue REAL);
