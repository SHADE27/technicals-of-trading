"""The winner's curse in a sealed-bid auction for a company.
The company is worth 100 to every bidder, but nobody knows that.
Each bidder's estimate is right on average, with a typical error of 20%."""
import numpy as np

rng = np.random.default_rng(3)
VALUE, ERROR, AUCTIONS = 100, 0.20, 200_000

def estimates(n):
    return VALUE * (1 + ERROR * rng.standard_normal((AUCTIONS, n)))

print("Everyone bids their honest estimate")
for n in (1, 2, 3, 5, 10, 20):
    price = estimates(n).max(axis=1)
    print(f"  {n:2d} bidders: average price {price.mean():6.1f}, winner overpays {(price > VALUE).mean():.0%} of the time, break-even bid is {VALUE / price.mean():.0%} of estimate")

print("Everyone demands a 15% safety margin")
for n in (2, 3, 5, 10, 20):
    price = 0.85 * estimates(n).max(axis=1)
    print(f"  {n:2d} bidders: average price {price.mean():6.1f}, winner overpays {(price > VALUE).mean():.0%} of the time")

print("Five bidders: one cuts bids to 81% of estimate, four don't")
e = estimates(5)
bids = e.copy(); bids[:, 0] *= 0.81
won = bids.argmax(axis=1) == 0
print(f"  disciplined bidder wins {won.mean():.0%} of auctions, average profit when it wins {(VALUE - bids[won, 0]).mean():.1f}")
others = ~won
print(f"  the others win {others.mean():.0%} between them, average profit {(VALUE - bids.max(axis=1)[others]).mean():.1f}")

print("What overpaying does to the return (5 years, value grows 10% a year, 50 of debt)")
exit_equity = VALUE * 1.10 ** 5 - 50
for price in (100, 111, 117, 123, 131):
    equity = price - 50
    m = exit_equity / equity
    print(f"  price {price}: equity {equity}, multiple {m:.2f}x, annual return {m ** 0.2 - 1:.1%}")
