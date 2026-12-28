import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
import streamlit as st, plotly.express as px, pandas as pd
from ireland_dc import Inputs,compare,sensitivity,monte_carlo
st.set_page_config(page_title="Ireland Data Centre Optimiser",layout="wide")
st.title("🇮🇪 Ireland Data Centre Cooling, Power & Carbon Optimiser")
st.caption("Dublin screening model — not design/compliance. Published climate/grid data; assumed equipment/prices; calculated outputs.")
c=st.sidebar
inp=Inputs(it_mw=c.slider("IT load MW",1,100,20),utilisation=c.slider("Utilisation",.3,.95,.75),
 electricity_eur_mwh=c.slider("Electricity €/MWh",50,350,160),renewable_share=c.slider("Renewable share",0.,1.,.4),
 battery_mw=c.slider("Battery MW",0.,20.,5.),battery_mwh=c.slider("Battery MWh",0.,40.,10.))
res=compare(inp); df=pd.DataFrame([{k:v for k,v in r.items() if k!="monthly"} for r in res])
st.dataframe(df[["scenario","pue","total_mwh","market_co2_t","water_m3","opex_eur","capex_eur","npv_cost_eur"]])
st.plotly_chart(px.bar(df,x="scenario",y="pue",title="Annual PUE by cooling scenario"))
st.plotly_chart(px.bar(df,x="scenario",y="market_co2_t",title="Market-based CO2e t/yr"))
m=pd.DataFrame(res[2]["monthly"]); st.plotly_chart(px.line(m,x="month",y=["it_mwh","cooling_mwh","total_mwh"],title="Liquid cooling monthly energy (Dublin climate)"))
st.subheader("Sensitivity (liquid)"); st.dataframe(pd.DataFrame(sensitivity(inp)))
st.subheader("Monte Carlo (liquid, 500)"); st.json(monte_carlo(inp))
