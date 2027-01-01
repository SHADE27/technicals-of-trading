"""Pass rate of a generic funded account challenge.
Target +6%, trailing drawdown 4% from the highest closed balance, no time limit.
Each trade risks a fixed % of starting balance and wins 1R or loses 1R."""
import numpy as np

rng = np.random.default_rng(1)
TARGET, DRAWDOWN, RUNS = 6.0, 4.0, 40000

def pass_rate(win, risk, trailing=True):
    bal = np.zeros(RUNS); peak = np.zeros(RUNS)
    alive = np.ones(RUNS, bool); passed = np.zeros(RUNS, bool); n = np.zeros(RUNS)
    while alive.any():
        k = alive.sum()
        bal[alive] += np.where(rng.random(k) < win, risk, -risk)
        n[alive] += 1
        if trailing:
            peak = np.maximum(peak, bal)
        hit = alive & (bal >= TARGET - 1e-9)
        bust = alive & (bal <= peak - DRAWDOWN + 1e-9)
        passed |= hit
        alive &= ~(hit | bust)
    return passed.mean(), np.median(n)

print("Trailing drawdown")
for win in (0.50, 0.55):
    for risk in (2.0, 1.0, 0.5, 0.25):
        p, n = pass_rate(win, risk)
        print(f"  win rate {win:.0%}, risk {risk:.2f}%: pass {p:5.1%}, median trades {n:.0f}")
print("Fixed drawdown")
for win in (0.50, 0.55):
    for risk in (2.0, 1.0, 0.5, 0.25):
        p, n = pass_rate(win, risk, trailing=False)
        print(f"  win rate {win:.0%}, risk {risk:.2f}%: pass {p:5.1%}, median trades {n:.0f}")
