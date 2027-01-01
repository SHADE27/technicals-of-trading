"""How often do two unrelated random walks look like a tradeable pair?"""
import numpy as np
from statsmodels.tsa.stattools import coint

rng = np.random.default_rng(7)
DAYS = 500
PAIRS = 2000

level_corr, return_corr, passed = [], [], 0
for _ in range(PAIRS):
    ra, rb = rng.standard_normal((2, DAYS)) * 0.01
    a, b = ra.cumsum(), rb.cumsum()
    level_corr.append(abs(np.corrcoef(a, b)[0, 1]))
    return_corr.append(abs(np.corrcoef(ra, rb)[0, 1]))
    passed += coint(a, b)[1] < 0.05
level_corr, return_corr = np.array(level_corr), np.array(return_corr)
print(f"Price correlation above 0.7 (either sign): {(level_corr > 0.7).mean():.1%}")
print(f"Price correlation above 0.5 (either sign): {(level_corr > 0.5).mean():.1%}")
print(f"Largest return correlation in {PAIRS} pairs: {return_corr.max():.2f}")
print(f"Pass the cointegration test at 5%: {passed / PAIRS:.1%}")
print(f"Possible pairs among 100 stocks: {100 * 99 // 2}")

# The reverse case: highly correlated returns, spread never comes back
common = rng.standard_normal((PAIRS, DAYS)) * 0.01
ea, eb = rng.standard_normal((2, PAIRS, DAYS)) * 0.0033
ra, rb = common + ea, common + eb
c = np.mean([np.corrcoef(x, y)[0, 1] for x, y in zip(ra, rb)])
spread = (ra - rb).cumsum(axis=1)
p = np.mean([coint(x.cumsum(), y.cumsum())[1] < 0.05 for x, y in zip(ra[:500], rb[:500])])
print(f"Correlated but not cointegrated: return correlation {c:.2f}, pass rate {p:.1%}")
print(f"Typical gap after {DAYS} days: {np.abs(spread[:, -1]).mean():.1%}")
