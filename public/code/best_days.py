"""Missing the best and worst days. S&P 500 with dividends, 1988 to 2026.

Needs market_data.py in the same folder, plus: pip install pandas
"""
import numpy as np, pandas as pd
from market_data import load

def returns(): return load("^SP500TR").close.pct_change().dropna()

def grow(r, drop=()):
    k = r.drop(list(drop)); yrs = (r.index[-1]-r.index[0]).days/365.25
    w = (1+k).prod(); return w*10000, w**(1/yrs)-1

if __name__ == "__main__":
    r = returns(); print(f"{r.index[0].date()} to {r.index[-1].date()}, {len(r)} days")
    for name, drop in (("all", []), ("miss best 10", r.nlargest(10).index), ("miss worst 10", r.nsmallest(10).index), ("miss both 10", r.nlargest(10).index.union(r.nsmallest(10).index)), ("best 20", r.nlargest(20).index), ("worst 20", r.nsmallest(20).index), ("both 20", r.nlargest(20).index.union(r.nsmallest(20).index)), ("best 30", r.nlargest(30).index), ("worst 30", r.nsmallest(30).index)):
        w, a = grow(r, drop); print(f"  {name:14s} ${w:,.0f}  {a:.1%}")
    best, worst = r.nlargest(20), r.nsmallest(20)
    near = [min(abs((b-w).days) for w in worst.index) for b in best.index]
    print("best 20 within 14 calendar days of a worst-20 day:", sum(n<=14 for n in near), "within 30:", sum(n<=30 for n in near)); print("best10:", [(str(i.date()), f"{v:.1%}") for i,v in best.head(10).items()]); print("worst10:", [(str(i.date()), f"{v:.1%}") for i,v in worst.head(10).items()])
    near10=[min(abs((b-w).days) for w in worst.index[:10]) for b in best.index[:10]]; print("top10 vs worst10 gap days", near10)
    px = load("^SP500TR").close; below = (px < px.rolling(200).mean()).shift().reindex(r.index)
    ok = below.notna() & (px.rolling(200).mean().shift().reindex(r.index).notna()); rr = r[ok]; b = below[ok].astype(bool)
    print(f"below 200d average {b.mean():.0%} of days; best 20 below: {b.reindex(best.index).dropna().sum()} of {b.reindex(best.index).notna().sum()}; worst 20 below {b.reindex(worst.index).dropna().sum()}; vol below {rr[b].std()*252**.5:.0%} above {rr[~b].std()*252**.5:.0%}")
    bills = ((load("^IRX").close / 100).reindex(rr.index).ffill().shift().fillna(0)) / 252
    yrs = (rr.index[-1] - rr.index[0]).days / 365.25; switch = b.astype(int).diff().abs().fillna(0)
    print(f"  from {rr.index[0].date()}, {switch.sum() / yrs:.1f} switches a year")
    for n, v in (("hold", rr), ("200-day rule, bills when out, 0.05% a switch", rr.where(~b, bills) - switch * .0005)):
        c = (1 + v).cumprod(); print(f"  {n}: {c.iloc[-1]**(1/yrs)-1:.1%} a year, drawdown {(c/c.cummax()-1).min():.0%}, vol {v.std()*252**.5:.0%}")
    rng=np.random.default_rng(5); a=r.values; g=np.array([np.prod(1+np.delete(a, rng.choice(len(a),10,replace=False))) for _ in range(5000)]); print(f"  miss 10 random days: average ${g.mean()*1e4:,.0f}, range {np.percentile(g,5)*1e4:,.0f}-{np.percentile(g,95)*1e4:,.0f}")
