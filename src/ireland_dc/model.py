"""Screening model — NOT design/compliance. Provenance in docs/data_sources.md.
Measured/published: Met Éireann Dublin Airport 1991-2020 monthly mean T; SEAI/EPA grid
224-226.3 gCO2/kWh (2024); diesel 2.682 kgCO2/L (SEAI via EPA filing).
Assumed: all equipment efficiencies, prices, CAPEX, profiles. Synthetic: hourly shapes.
Calculated: everything returned."""
from dataclasses import dataclass, field
import math, random, statistics

# Met Éireann Dublin Airport 1991-2020 mean temperature °C (published)
DUBLIN_T=[5.2,5.3,6.6,8.2,10.7,13.3,15.4,15.1,13.2,10.4,7.3,5.5]
DAYS=[31,28,31,30,31,30,31,31,30,31,30,31]
GRID_G_PER_KWH=226.3      # SEAI 2024 provisional, via EPA filing
DIESEL_KG_PER_L=2.682     # SEAI diesel/gasoil

@dataclass
class Inputs:
    it_mw: float=20.0; utilisation: float=0.75; hours: int=8760
    electricity_eur_mwh: float=160.0; carbon_price_eur_t: float=80.0
    grid_g_kwh: float=GRID_G_PER_KWH; renewable_share: float=0.40  # PPA/additional, assumed
    battery_mw: float=5.0; battery_mwh: float=10.0; battery_cycles_yr: float=250
    diesel_test_hours_yr: float=24.0; diesel_load_frac: float=0.5
    heat_reuse_share: float=0.0; heat_price_eur_mwh: float=35.0
    discount_rate: float=0.07; life_years: int=15
    def validate(self):
        assert 0<self.it_mw<=500 and 0<self.utilisation<=1
        assert 0<=self.renewable_share<=1 and 0<=self.heat_reuse_share<=1
        assert self.battery_mw>=0 and self.battery_mwh>=0

@dataclass
class Scenario:
    name:str; cooling:str; capex_eur_per_mw_it:float; wue_l_per_kwh_it:float
    ups_eff:float; dist_loss_frac:float; aux_frac:float
    # cooling COP model: cop = base + slope*(20-Tamb), capped; free-cooling fraction below threshold
    cop_base:float; cop_slope:float; free_below_c:float; free_frac:float

SCENARIOS={
 "air_chiller": Scenario("Air-cooled chiller (baseline)","chiller",9_000_000,0.15,0.94,0.02,0.02,3.2,0.08,8,0.25),
 "free_air": Scenario("Free-air / adiabatic","free_air",9_800_000,0.45,0.95,0.02,0.018,4.5,0.15,14,0.85),
 "liquid": Scenario("Direct liquid cooling + dry coolers","liquid",11_500_000,0.08,0.96,0.015,0.015,6.5,0.20,16,0.90),
 "liquid_heat_reuse": Scenario("Liquid cooling + heat reuse","liquid",12_400_000,0.08,0.96,0.015,0.017,6.5,0.20,16,0.90),
}

def cooling_power_mw(it_mw, tamb, sc:Scenario):
    cop=max(1.5, sc.cop_base+sc.cop_slope*(20-tamb))
    mech=it_mw/cop
    if tamb<=sc.free_below_c: mech*= (1-sc.free_frac)
    fans=0.012*it_mw  # assumed fan/pump parasitic
    return mech+fans, cop

def simulate(inp:Inputs, key:str):
    inp.validate(); sc=SCENARIOS[key]
    it_avg=inp.it_mw*inp.utilisation
    rows=[]; tot_it=tot_cool=tot_total=0.0
    for m in range(12):
        h=DAYS[m]*24; tamb=DUBLIN_T[m]
        cool,cop=cooling_power_mw(it_avg,tamb,sc)
        ups_loss=it_avg*(1/sc.ups_eff-1); dist=it_avg*sc.dist_loss_frac; aux=it_avg*sc.aux_frac
        total=it_avg+cool+ups_loss+dist+aux
        rows.append(dict(month=m+1,tamb_c=tamb,it_mwh=it_avg*h,cooling_mwh=cool*h,
            ups_loss_mwh=ups_loss*h,total_mwh=total*h,pue=total/it_avg,cop=cop))
        tot_it+=it_avg*h; tot_cool+=cool*h; tot_total+=total*h
    pue=tot_total/tot_it
    # Battery peak shaving: assumed discharge at peak price spread €60/MWh, 88% RTE (assumed)
    batt_dis=min(inp.battery_mwh*inp.battery_cycles_yr, tot_total*0.05) if inp.battery_mw>0 else 0
    batt_value=batt_dis*60 - batt_dis/0.88*0  # spread value net of charging energy in spread def.
    peak_mw=inp.it_mw*(pue)  # approx at full IT, annual-average PUE
    shaved_peak=max(0,peak_mw-inp.battery_mw)
    # Diesel backup testing (assumed hours/load, 0.27 L/kWh assumed)
    diesel_kwh=inp.it_mw*1000*inp.diesel_load_frac*inp.diesel_test_hours_yr
    diesel_l=diesel_kwh*0.27; diesel_co2_t=diesel_l*DIESEL_KG_PER_L/1000
    # Carbon: location-based grid factor; market-based applies renewable share (assumed PPA)
    grid_co2_t=tot_total*1000*inp.grid_g_kwh/1e6
    market_co2_t=grid_co2_t*(1-inp.renewable_share)+diesel_co2_t
    water_m3=tot_it*1000*sc.wue_l_per_kwh_it/1000
    heat_share=0.35 if key=="liquid_heat_reuse" else inp.heat_reuse_share
    heat_mwh=tot_it*heat_share; heat_rev=heat_mwh*inp.heat_price_eur_mwh
    energy_cost=tot_total*inp.electricity_eur_mwh
    carbon_cost=market_co2_t*inp.carbon_price_eur_t
    opex=energy_cost+carbon_cost-batt_value-heat_rev
    capex=sc.capex_eur_per_mw_it*inp.it_mw + inp.battery_mwh*350_000  # battery €350k/MWh assumed
    # NPV of opex+capex (cost NPV, lower better), no revenue except heat/battery above
    ann=sum(1/(1+inp.discount_rate)**y for y in range(1,inp.life_years+1))
    npv_cost=capex+opex*ann
    # CRU 80% additional renewables check (policy context, calculated gap)
    cru_gap_mwh=max(0,0.80*tot_total-inp.renewable_share*tot_total)
    return dict(scenario=sc.name,key=key,it_mwh=tot_it,total_mwh=tot_total,cooling_mwh=tot_cool,
        pue=pue,wue=sc.wue_l_per_kwh_it,water_m3=water_m3,peak_mw=peak_mw,shaved_peak_mw=shaved_peak,
        grid_co2_t=grid_co2_t,market_co2_t=market_co2_t,diesel_l=diesel_l,diesel_co2_t=diesel_co2_t,
        energy_cost_eur=energy_cost,carbon_cost_eur=carbon_cost,battery_discharge_mwh=batt_dis,
        battery_value_eur=batt_value,heat_reuse_mwh=heat_mwh,heat_revenue_eur=heat_rev,
        opex_eur=opex,capex_eur=capex,npv_cost_eur=npv_cost,cru80_gap_mwh=cru_gap_mwh,monthly=rows)

def compare(inp:Inputs=None):
    inp=inp or Inputs(); return [simulate(inp,k) for k in SCENARIOS]

def sensitivity(inp=None,key="liquid"):
    inp=inp or Inputs(); base=simulate(inp,key); out=[]
    for label,kw in [("Electricity +30%",dict(electricity_eur_mwh=inp.electricity_eur_mwh*1.3)),
        ("Electricity -30%",dict(electricity_eur_mwh=inp.electricity_eur_mwh*0.7)),
        ("Utilisation 90%",dict(utilisation=0.9)),("Utilisation 50%",dict(utilisation=0.5)),
        ("Grid carbon 150g",dict(grid_g_kwh=150)),("Grid carbon 350g",dict(grid_g_kwh=350)),
        ("Renewables 80%",dict(renewable_share=0.8))]:
        import copy; i2=copy.deepcopy(inp)
        for k,v in kw.items(): setattr(i2,k,v)
        r=simulate(i2,key); out.append(dict(case=label,pue=r["pue"],opex_eur=r["opex_eur"],
            delta_opex_eur=r["opex_eur"]-base["opex_eur"],market_co2_t=r["market_co2_t"]))
    return out

def monte_carlo(inp=None,key="liquid",n=500,seed=42):
    inp=inp or Inputs(); rng=random.Random(seed); pue=[];opex=[];co2=[]
    import copy
    for _ in range(n):
        i2=copy.deepcopy(inp)
        i2.electricity_eur_mwh*=rng.lognormvariate(0,0.25)
        i2.utilisation=min(0.98,max(0.3,rng.gauss(inp.utilisation,0.08)))
        i2.grid_g_kwh=max(50,rng.gauss(inp.grid_g_kwh,40))
        r=simulate(i2,key); pue.append(r["pue"]);opex.append(r["opex_eur"]);co2.append(r["market_co2_t"])
    def pct(a,p): a=sorted(a); return a[min(len(a)-1,int(p*len(a)))]
    return {k:dict(p10=pct(v,.1),p50=pct(v,.5),p90=pct(v,.9)) for k,v in
            dict(pue=pue,opex_eur=opex,market_co2_t=co2).items()}
