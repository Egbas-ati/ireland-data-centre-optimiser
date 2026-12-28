import sys,pathlib,json
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/'src'))
from ireland_dc import compare
for r in compare(): print(r['scenario'],round(r['pue'],3),round(r['total_mwh']),round(r['market_co2_t']))
