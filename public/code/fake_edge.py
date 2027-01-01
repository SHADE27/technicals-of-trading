"""How good does the best of N worthless strategies look?
Every strategy here is pure noise: daily returns with a true mean of zero."""
import numpy as np

rng = np.random.default_rng(42)
DAYS = 252
REPEATS = 2000

for n in (1, 5, 12, 50, 200, 1000):
    best = np.empty(REPEATS)
    for i in range(REPEATS):
        r = rng.standard_normal((n, DAYS)) * 0.01
        sharpe = r.mean(axis=1) / r.std(axis=1, ddof=1) * np.sqrt(252)
        best[i] = sharpe.max()
    print(f"{n:5d} tested: average best Sharpe {best.mean():5.2f}, share above 2: {(best > 2).mean():.0%}")

# What happens to the winner next year?
next_year = []
for i in range(REPEATS):
    r = rng.standard_normal((200, 2 * DAYS)) * 0.01
    first, second = r[:, :DAYS], r[:, DAYS:]
    w = (first.mean(1) / first.std(1, ddof=1)).argmax()
    next_year.append(second[w].mean() / second[w].std(ddof=1) * np.sqrt(252))
print(f"Best of 200, following year: average Sharpe {np.mean(next_year):.2f}")
