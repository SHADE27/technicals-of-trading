"""Do overnight gaps fill? SPY and QQQ cash sessions, 2000 to 2026.

Needs market_data.py in the same folder, plus: pip install pandas
"""
import numpy as np, pandas as pd
from market_data import load

COST = 0.0002          # 2 basis points per round trip
BUCKETS = [0.0005, 0.0025, 0.005, 0.01, 0.02, 1]
NAMES = ["0.05-0.25%", "0.25-0.5%", "0.5-1%", "1-2%", "over 2%"]

def study(symbol):
    d = load(symbol)["1999-12-31":].copy()
    d["prev"] = d.close.shift()
    d["gap"] = d.open / d.prev - 1
    d = d.dropna()
    d["up"] = d.gap > 0
    d["filled"] = np.where(d.up, d.low <= d.prev, d.high >= d.prev)
    # placebo: does price travel the same distance AWAY from yesterday's close?
    mirror = 2 * d.open - d.prev
    d["mirror"] = np.where(d.up, d.high >= mirror, d.low <= mirror)
    # fade: bet on the fill at the open, take profit at yesterday's close, otherwise exit at today's close
    exit_ = np.where(d.filled, d.prev, d.close)
    d["fade"] = np.where(d.up, 1 - exit_ / d.open, exit_ / d.open - 1)
    d["size"] = pd.cut(d.gap.abs(), BUCKETS, labels=NAMES)
    g = d.dropna(subset=["size"])
    # days until filled
    hi, lo, pv, up = (g[c].values for c in ("high", "low", "prev", "up"))
    pos = d.index.get_indexer(g.index); H, L = d.high.values, d.low.values
    wait = np.full(len(g), np.inf)
    for i, p in enumerate(pos):
        hit = (L[p:] <= pv[i]) if up[i] else (H[p:] >= pv[i])
        if hit.any(): wait[i] = hit.argmax()
    g = g.assign(wait=wait)
    return g

def t(x): return x.mean() / x.std() * np.sqrt(len(x))

if __name__ == "__main__":
    for s in ("SPY", "QQQ"):
        g = study(s)
        print(f"\n{s}: {len(g)} gaps, {g.up.mean():.0%} up")
        print(f"  filled same day {g.filled.mean():.1%}, within 5 days {(g.wait < 5).mean():.1%}, 20 days {(g.wait < 20).mean():.1%}, a year {(g.wait < 252).mean():.1%}, still open {np.isinf(g.wait).mean():.1%}")
        r = g.groupby("size", observed=True).agg(n=("gap", "size"), filled=("filled", "mean"), mirror=("mirror", "mean"), fade=("fade", "mean"))
        r["t"] = g.groupby("size", observed=True).fade.apply(t); r["fade_bp"] = r.fade * 1e4
        print(r[["n", "filled", "mirror", "fade_bp", "t"]].round(3).to_string())
        w, l = g.fade[g.fade > 0], g.fade[g.fade <= 0]
        print(f"  fade all: win {len(w)/len(g):.1%}, avg win {w.mean():.3%}, avg loss {l.mean():.3%}, avg {g.fade.mean()*1e4:.2f}bp t={t(g.fade):.2f}, after cost {(g.fade.mean()-COST)*1e4:.2f}bp; filled win avg {g.fade[g.filled].mean():.3%} unfilled avg {g.fade[~g.filled].mean():.3%}")
        net = (1 + g.fade - COST).cumprod(); print(f"  same distance the other way {g.mirror.mean():.1%}; $1 becomes ${net.iloc[-1]:.2f} after costs, worst drawdown {(net / net.cummax() - 1).min():.0%}")
        for k, v in g.groupby("up"): print(f"  {'up' if k else 'down'} gaps: n {len(v)} fill {v.filled.mean():.1%}, fade {v.fade.mean()*1e4:.2f}bp t={t(v.fade):.2f}, still open {np.isinf(v.wait).mean():.1%}")
        for a, b in (("2000", "2008"), ("2009", "2017"), ("2018", "2026")):
            v = g[a:b]; print(f"  {a}-{b}: fill {v.filled.mean():.1%}, fade {v.fade.mean()*1e4:.2f}bp t={t(v.fade):.2f}")
        never = g[np.isinf(g.wait)]; print("  oldest still open:", [(str(i.date()), f"{x.gap:.2%}") for i, x in never.head(3).iterrows()], "up share", f"{never.up.mean():.0%}")
