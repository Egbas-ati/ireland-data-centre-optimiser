-- Q1
SELECT scenario,ROUND(pue,3) pue FROM fact_scenario ORDER BY pue;
-- Q2
SELECT scenario,total_mwh,market_co2_t FROM fact_scenario ORDER BY market_co2_t;
-- Q3
SELECT month,total_mwh FROM fact_monthly WHERE scenario_key='liquid';
-- Q4
SELECT scenario,water_m3 FROM fact_scenario ORDER BY water_m3;
-- Q5
SELECT scenario,opex_eur,capex_eur,npv_cost_eur FROM fact_scenario ORDER BY npv_cost_eur;
-- Q6
SELECT AVG(pue) avg_pue,MIN(pue) best_pue FROM fact_scenario;
-- Q7
SELECT scenario,cru80_gap_mwh FROM fact_scenario;
-- Q8
SELECT scenario,battery_value_eur,heat_revenue_eur FROM fact_scenario;
-- Q9
SELECT month,tamb_c,cooling_mwh FROM fact_monthly WHERE scenario_key='air_chiller' ORDER BY cooling_mwh DESC;
-- Q10
SELECT scenario,peak_mw,shaved_peak_mw FROM fact_scenario;
-- Q11
SELECT scenario,grid_co2_t-market_co2_t AS renewable_saving_t FROM fact_scenario;
-- Q12
SELECT * FROM dim_scenario;