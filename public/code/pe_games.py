"""Three games in private equity: clubs, fund managers' pay, and reputation."""
import numpy as np

rng = np.random.default_rng(11)
VALUE, ERROR, RUNS = 100, 0.20, 400_000

print("1. Club deals: six firms, company truly worth 100")
def price(bidders, members):
    """Each bidder is a club that averages its members' estimates."""
    e = VALUE * (1 + ERROR * rng.standard_normal((RUNS, bidders, members))).mean(axis=2)
    return e.max(axis=1).mean()
print(f"  six firms bidding alone:          {price(6, 1):.1f}")
print(f"  only two firms bidding, alone:    {price(2, 1):.1f}")
print(f"  two clubs of three, pooling work: {price(2, 3):.1f}")

print("2. Fund manager pay: 100 invested for five years, 20% of profit above an 8% a year hurdle")
HURDLE = 100 * 1.08 ** 5
def fund(mean, spread):
    final = np.maximum(mean + spread * rng.standard_normal(RUNS), 0)
    carry = 0.20 * np.maximum(final - HURDLE, 0)
    return final.mean(), carry.mean(), (final - carry).mean(), (final < 100).mean()
for name, mean, spread in (("steady", 160, 25), ("risky, same average", 160, 75), ("risky, worse average", 145, 75)):
    f, c, i, loss = fund(mean, spread)
    print(f"  {name:22s} fund {f:5.1f}, manager {c:4.1f}, investors {i:5.1f}, chance of losing money {loss:.0%}")

print("3. Reputation: 1 per honest deal. Cheat for 3 once, then 0.2 per deal on worse terms")
def career(first, later, p):
    extra = rng.geometric(1 - p, RUNS) - 1      # number of further deals
    return first + later * extra.mean()
for p in (0.5, 0.6, 0.7, 0.8, 0.9):
    print(f"  chance of another deal {p:.0%}: honest {career(1, 1, p):5.2f}, cheat {career(3, 0.2, p):5.2f}")
print(f"  break-even chance of another deal: {2 / 2.8:.0%}")
