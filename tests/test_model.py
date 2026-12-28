import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"src"))
from ireland_dc import *
from ireland_dc.model import DUBLIN_T,cooling_power_mw,SCENARIOS
def test_pue_above_1():
 for r in compare(): assert r["pue"]>1
def test_liquid_beats_chiller_pue():
 d={r["key"]:r for r in compare()}; assert d["liquid"]["pue"]<d["air_chiller"]["pue"]
def test_free_air_beats_chiller():
 d={r["key"]:r for r in compare()}; assert d["free_air"]["total_mwh"]<d["air_chiller"]["total_mwh"]
def test_monthly_sums():
 r=simulate(Inputs(),"liquid"); assert abs(sum(m["total_mwh"] for m in r["monthly"])-r["total_mwh"])<1
def test_it_energy():
 r=simulate(Inputs(it_mw=20,utilisation=.75),"liquid"); assert abs(r["it_mwh"]-20*.75*8760)<1
def test_carbon_scales():
 a=simulate(Inputs(grid_g_kwh=100),"liquid");b=simulate(Inputs(grid_g_kwh=200),"liquid")
 assert abs(b["grid_co2_t"]-2*a["grid_co2_t"])<1
def test_renewable_reduces_market():
 a=simulate(Inputs(renewable_share=0),"liquid");b=simulate(Inputs(renewable_share=.8),"liquid")
 assert b["market_co2_t"]<a["market_co2_t"] and b["cru80_gap_mwh"]==0
def test_heat_reuse_revenue():
 r=simulate(Inputs(),"liquid_heat_reuse"); assert r["heat_reuse_mwh"]>0 and r["heat_revenue_eur"]>0
def test_battery_shaves_peak():
 r=simulate(Inputs(battery_mw=5),"liquid"); assert r["shaved_peak_mw"]==r["peak_mw"]-5
def test_no_battery_no_value():
 r=simulate(Inputs(battery_mw=0,battery_mwh=0),"liquid"); assert r["battery_value_eur"]==0
def test_diesel_positive():
 r=simulate(Inputs(),"liquid"); assert r["diesel_l"]>0 and r["diesel_co2_t"]>0
def test_water_wue():
 r=simulate(Inputs(),"free_air"); assert r["water_m3"]>simulate(Inputs(),"liquid")["water_m3"]
def test_cooling_warmer_more():
 sc=SCENARIOS["air_chiller"]; assert cooling_power_mw(15,25,sc)[0]>cooling_power_mw(15,5,sc)[0]
def test_dublin_climate():
 assert len(DUBLIN_T)==12 and DUBLIN_T[6]>DUBLIN_T[0]
def test_sensitivity():
 s=sensitivity(); assert len(s)==7
def test_monte_carlo_order():
 m=monte_carlo(n=100); assert m["opex_eur"]["p10"]<=m["opex_eur"]["p50"]<=m["opex_eur"]["p90"]
def test_capex_liquid_higher():
 d={r["key"]:r for r in compare()}; assert d["liquid"]["capex_eur"]>d["air_chiller"]["capex_eur"]
def test_invalid():
 import pytest
 with pytest.raises(AssertionError): Inputs(utilisation=2).validate()
