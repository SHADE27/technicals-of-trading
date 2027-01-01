"""How diversifiers moved with US stocks, calm versus crisis, 2000 to 2026.

Needs market_data.py in the same folder, plus: pip install pandas
"""
import numpy as np, pandas as pd
from market_data import load

CRISES = {"Dot-com crash": ("2000-09-21","2002-10-09"), "Financial crisis": ("2007-10-09","2009-03-09"), "Euro and US downgrade": ("2011-04-29","2011-10-03"), "Late 2018": ("2018-09-20","2018-12-24"), "Covid": ("2020-02-19","2020-03-23"), "Inflation bear market": ("2022-01-03","2022-10-12"), "Tariff shock": ("2025-02-19","2025-04-08")}

def prices(): return pd.DataFrame({"Stocks": load("^GSPC").close, "Gold": load("GC=F").close, "Oil": load("CL=F").close, "Treasuries": load("ZN=F").close}).dropna()

if __name__ == "__main__":
    p = prices(); w = p.resample("W-FRI").last(); w.loc[w.Oil<=0,"Oil"]=np.nan; r = w.pct_change(fill_method=None).dropna()
    print(f"{r.index[0].date()} to {r.index[-1].date()}, {len(r)} weeks"); print("all weeks:", r.corr().Stocks.round(2).to_dict())
    for n, m in (("worst 5% weeks", r.Stocks<=r.Stocks.quantile(.05)), ("worst 10%", r.Stocks<=r.Stocks.quantile(.10)), ("other 90%", r.Stocks>r.Stocks.quantile(.10))):
        v=r[m]; print(f"{n}: n {len(v)} mean", (v.mean()*100).round(1).to_dict(), "share up", (v>0).mean().round(2).to_dict())
    vix = load("^VIX").close.resample("W-FRI").last().shift().reindex(r.index)
    for n,m in (("VIX<=15",vix<=15),("15-25",(vix>15)&(vix<=25)),("VIX>30",vix>30)): print(n, int(m.sum()), r[m].corr().Stocks.round(2).to_dict())
    for c in ("Gold","Oil","Treasuries"): x=r.Stocks.rolling(104).corr(r[c]).dropna(); print(c,"2y rolling: min",round(x.min(),2),x.idxmin().date(),"max",round(x.max(),2),x.idxmax().date(),"last",round(x.iloc[-1],2)); 
    for a,b in (("2000","2007"),("2008","2012"),("2013","2019"),("2020","2021"),("2022","2026")): print(a,b,r[a:b].corr().Stocks.round(2).to_dict())
    for n,(a,b) in CRISES.items():
        v=p[a:b]; print(f"{n}: {v.index[0].date()}-{v.index[-1].date()}", ((v.iloc[-1]/v.iloc[0]-1)*100).round(0).astype(int).to_dict(), "gold worst point", f"{(v.Gold/v.Gold.iloc[0]-1).min():.0%}")

    # Equity funds: is the crash correlation higher than a normal distribution allows?
    f = pd.DataFrame({n: load(t).close for n, t in {"US": "SPY", "Developed": "EFA", "Emerging": "EEM", "Property": "IYR", "Gold": "GLD", "Long bonds": "TLT"}.items()}).dropna()
    w = f.resample("W-FRI").last().pct_change().dropna(); rng = np.random.default_rng(1)
    bad, good = w.US <= w.US.quantile(.1), w.US >= w.US.quantile(.9)
    print(f"\nfunds from {f.index[0].date()}, {len(w)} weeks, {bad.sum()} in the worst tenth; average return in those weeks", (w[bad].mean() * 100).round(1).to_dict())
    for c in w.columns[1:]:
        rho = w.US.corr(w[c]); sims = []
        for _ in range(2000):
            z = rng.multivariate_normal([0, 0], [[1, rho], [rho, 1]], len(w)); t = z[z[:, 0] <= np.quantile(z[:, 0], .1)]
            sims.append(np.corrcoef(t.T)[0, 1])
        lo, mid, hi = np.percentile(sims, [2.5, 50, 97.5])
        print(f"  {c}: all weeks {rho:.2f}, worst tenth {w.US[bad].corr(w[c][bad]):.2f}, best tenth {w.US[good].corr(w[c][good]):.2f}, normal theory {mid:.2f} ({lo:.2f} to {hi:.2f})")
