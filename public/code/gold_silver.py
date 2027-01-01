"""Does the gold-silver ratio revert? Daily futures closes, 2000 to 2026.

Needs market_data.py in the same folder, plus: pip install pandas statsmodels
"""
import warnings
import numpy as np, pandas as pd
from statsmodels.tsa.stattools import adfuller, coint
from market_data import load

warnings.filterwarnings("ignore")

def half_life(v):
    b = np.polyfit(v[:-1], np.diff(v), 1)[0]
    return np.log(.5) / np.log(1 + b) if b < 0 else np.inf

def ratio():
    d = pd.DataFrame({"gold": load("GC=F").close, "silver": load("SI=F").close}).dropna()
    d["ratio"] = d.gold / d.silver
    return d

if __name__ == "__main__":
    d = ratio(); r = d.ratio; x = np.log(r)
    print(f"{d.index[0].date()} to {d.index[-1].date()}: mean {r.mean():.1f}, median {r.median():.1f}, min {r.min():.1f} {r.idxmin().date()}, max {r.max():.1f} {r.idxmax().date()}, latest {r.iloc[-1]:.1f}")
    print("yearly mean", r.groupby(r.index.year).mean().round(0).astype(int).to_dict())
    print(f"return correlation {np.log(d.gold).diff().corr(np.log(d.silver).diff()):.2f}; daily vol gold {np.log(d.gold).diff().std()*252**.5:.0%} silver {np.log(d.silver).diff().std()*252**.5:.0%}")
    print(f"ADF p (log ratio) {adfuller(x)[1]:.3f}; Engle-Granger p {coint(np.log(d.gold), np.log(d.silver))[1]:.3f}")
    rng = np.random.default_rng(1)
    walk = np.array([half_life(np.cumsum(rng.normal(0, x.diff().std(), len(x)))) for _ in range(3000)])
    print(f"half-life {half_life(x.values):.0f} trading days; pure random walks look this fast {(walk <= half_life(x.values)).mean():.1%} of the time")
    print("share of days above 80:", {f"{a}-{b}": f"{(r[a:b] > 80).mean():.1%}" for a, b in (("2000", "2014"), ("2015", "2025"), ("2000", "2026"))})
    g, s = np.log(d.gold).resample("ME").last().diff().dropna(), np.log(d.silver).resample("ME").last().diff().dropna()
    print(f"monthly: silver moves {np.polyfit(g, s, 1)[0]:.2f}% per 1% in gold; silver-minus-gold correlation with gold {(s - g).corr(g):.2f}")
    print("Buy silver, short gold (equal money) when the ratio first crosses above 80:")
    for level, target in ((80, 65), (80, 60), (90, 70)):
        i, out = 0, []
        v = r.values; idx = r.index
        while i < len(v):
            if v[i] >= level:
                j = i
                while j < len(v) - 1 and v[j] > target: j += 1
                leg = (d.silver.values[i:j+1] / d.silver.values[i]) - (d.gold.values[i:j+1] / d.gold.values[i])
                out.append((str(idx[i].date()), str(idx[j].date()), (idx[j]-idx[i]).days, round(leg[-1]*100), round(leg.min()*100), v[i:j+1].max().round(0), v[j] <= target))
                i = j + 1
                continue
            i += 1
        print(f"  enter {level} exit {target}:"); [print("   ", o) for o in out]
    # expanding-window rule, no hindsight
    z = (x - x.rolling(756).mean()) / x.rolling(756).std()
    for h in (21, 63, 252):
        f = np.log(d.silver).shift(-h) - np.log(d.silver) - (np.log(d.gold).shift(-h) - np.log(d.gold))
        hi, lo = f[z > 1.5].dropna(), f[z < -1.5].dropna(); al = f[z.notna()].dropna()
        print(f"  next {h} days silver minus gold: ratio stretched high {hi.mean():.1%} (win {(hi>0).mean():.0%}, n {len(hi)}), stretched low {lo.mean():.1%} (n {len(lo)}), always {al.mean():.1%}")
    ep = (z > 1.5) & ~(z.shift() > 1.5); last=None; c=0
    for t in z.index[ep]:
        if last is None or (t-last).days > 180: c+=1; last=t
    print("  separate high episodes (180 days apart):", c)
