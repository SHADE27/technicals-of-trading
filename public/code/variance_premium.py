"""Implied versus realised volatility for the S&P 500, 1990 to 2026.

Needs market_data.py in the same folder, plus: pip install pandas
"""
import numpy as np, pandas as pd
from market_data import load

def table():
    spx, vix = load("^GSPC").close, load("^VIX").close
    r = np.log(spx).diff()
    real = np.sqrt((r ** 2).rolling(21).sum().shift(-21) * 252 / 21) * 100      # next 21 trading days
    return pd.DataFrame({"implied": vix, "realised": real, "spx": spx}).dropna(subset=["implied", "spx"])

if __name__ == "__main__":
    d = table(); m = d.dropna()
    print(f"{m.index[0].date()} to {m.index[-1].date()}: implied {m.implied.mean():.1f}, realised {m.realised.mean():.1f}, median gap {(m.implied-m.realised).median():.1f}, implied higher {(m.implied>m.realised).mean():.1%}")
    k = m.iloc[::21].copy(); k["pnl"] = (k.implied**2 - k.realised**2) / (2*k.implied)      # variance swap, vega units
    print(f"monthly, non-overlapping: n {len(k)}, higher {(k.implied>k.realised).mean():.1%}, avg short pnl {k.pnl.mean():.2f} vol pts, median {k.pnl.median():.2f}, worst {k.pnl.min():.1f} {k.pnl.idxmin().date()}, best {k.pnl.max():.1f}, skew {k.pnl.skew():.1f}, t {k.pnl.mean()/k.pnl.std()*len(k)**.5:.1f}")
    print(f"  months of average profit wiped by worst month: {-k.pnl.min()/k.pnl.mean():.0f}; by average winning month {-k.pnl.min()/k.pnl[k.pnl>0].mean():.0f}")
    print(k.nsmallest(6, "pnl")[["implied","realised","pnl"]].round(1).to_string())
    q = pd.qcut(k.implied, 4, labels=["low","2","3","high"]); print(k.groupby(q, observed=True).agg(imp=("implied","mean"), real=("realised","mean"), pnl=("pnl","mean"), win=("pnl", lambda s:(s>0).mean())).round(2).to_string())
    starts = []
    for o in range(21):                                                            # same rule, different starting day
        c = m.iloc[o::21]; p = (c.implied**2 - c.realised**2) / (2*c.implied); starts.append((p.mean(), p.min()))
    starts = np.array(starts); print("21 possible start days: average", starts[:,0].min().round(2), "to", starts[:,0].max().round(2), "| worst month", starts[:,1].max().round(0), "to", starts[:,1].min().round(0))
    for a, b in (("1990","1999"),("2000","2009"),("2010","2019"),("2020","2026")): print(" ", a, b, k[a:b][["implied","realised","pnl"]].mean().round(1).to_dict())
    # Cboe PutWrite index against the S&P 500 with dividends. Month-end values only: the daily file has a bad print on 13 March 2020.
    p = pd.DataFrame({"put": load("^PUT").close, "spx": load("^SP500TR").close}).dropna().resample("ME").last()
    bills = (load("^IRX").close / 100).resample("ME").last().shift() / 12
    w = p.pct_change().dropna(); ex = w.sub(bills.reindex(w.index).fillna(0), axis=0)
    for c in p:
        print(f"{c}: {p.index[0].date()} on, {(p[c].iloc[-1]/p[c].iloc[0])**(12/len(w))-1:.1%} a year, vol {w[c].std()*12**.5:.1%}, Sharpe {ex[c].mean()/ex[c].std()*12**.5:.2f}, worst month {w[c].min():.1%}, drawdown {(p[c]/p[c].cummax()-1).min():.0%}, up months {(w[c]>0).mean():.0%}, skew {w[c].skew():.1f}")
    for n, mask in (("S&P up 5%+", w.spx > .05), ("S&P down 5%+", w.spx < -.05)): print(f"  {n}: put {w.put[mask].mean():.1%}, spx {w.spx[mask].mean():.1%}, n {mask.sum()}")
    for a, b in (("1996","2010"),("2011","2026")): v = p[a:b]; print(" ", a, b, {c: f"{(v[c].iloc[-1]/v[c].iloc[0])**(12/(len(v)-1))-1:.1%}" for c in p})
