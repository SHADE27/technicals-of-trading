---
title: "Turnover Is Not Exposure: The Bug in My Benchmark"
description: "My backtest said it was 153% invested while most of the money sat in cash. Here's the mistake, the fix, and what it does to the result."
pubDate: "Jan 1 2027"
---

*I ran this backtest in April 2026 and found the bug in July 2026.*

My oil model returned 10.40%. Buying crude and holding it returned 23.23%. On that comparison, the model lost by 12.83 percentage points.

But the model kept most of its money in cash, so comparing it with a fully invested portfolio isn't fair. I added a line to the backtest that adjusts for this. It printed:

```
Exposure-adjusted B&H:  +23.23%  (scaled to 153% avg exposure)
Alpha vs adj B&H:       -12.83%
```

The adjusted number is identical to the unadjusted one. An adjustment that changes nothing is either unnecessary or broken. This one was broken.

## What the line should do

If a strategy is 40% invested on average, a fair passive comparison is a portfolio holding 40% crude and 60% cash. So you scale the benchmark:

**Adjusted benchmark = average exposure × buy and hold return**

At 40% exposure, that is 0.40 × 23.23%, or about 9.3%. The whole calculation depends on getting average exposure right.

## Mistake one: I measured turnover

My code added up every position the model opened and divided by starting capital. That came to $152,729 on $100,000, or 153%.

That is **turnover**: how much I traded. **Exposure** is how much I held, and for how long.

Here's the difference. Put $10,000 into a trade for one day, close it, and do the same the next day, for ten days. You have traded $100,000, so turnover on a $100,000 account is 100%. But you never had more than $10,000 in the market. Your exposure was 10%.

## Mistake two: I hid the first one

An average exposure of 153% should have looked absurd for an account with no leverage. I didn't notice, because the code capped the figure at 100% before using it.

So every run with turnover above 100% was compared with a fully invested benchmark, which is the comparison I was trying to get away from. The cap made an impossible number look reasonable.

## The fix

Exposure needs time in it. For each position, multiply its size by the hours it was held. Add those up, then divide by the total available:

**Average exposure = sum of (position size × hours held) ÷ (capital × total hours)**

I also removed the cap. If that number ever comes out above 100% again, I want to see it.

## What it does to the result

I haven't published a final figure from the corrected code yet. But the original output gives enough to work out the range it has to fall in.

- The model held 35% in crude for the whole test, so average exposure is at least about **35%**.
- It put $117,729 through short-term trades, each with a 48-hour limit. The test lasted 603 hours. If every trade ran to its limit, that adds about 9 points, for a maximum of about **44%**.

| | Lowest exposure | Highest exposure |
| --- | ---: | ---: |
| Average exposure | 35% | 44% |
| Adjusted benchmark | +8.1% | +10.3% |
| Model return | +10.4% | +10.4% |
| Difference | +2.3 points | +0.1 points |

Against a fair benchmark, the model goes from losing by almost 13 points to finishing roughly level or slightly ahead.

This is an estimate. It uses each position's size when it opened, and assumes every trade closed on time.

## Why this isn't a victory

It would be easy to stop at "my strategy beat its benchmark". I don't think the evidence supports that.

The gap could be as small as 0.1 points, over less than a month, in a market that was rising almost throughout. Adjusting for average exposure also says nothing about when the model was invested, and the signals behind those trades [weren't statistically significant](/blog/first-post/).

The fair conclusion is narrower. The old number said the model was clearly worse than holding oil, and that number was wrong. The corrected range says I can't tell them apart.

## What I check now

- **Does the adjustment change anything?** If the before and after match exactly, something is wrong.
- **Is the number possible?** An account with no leverage can't average 153% invested.
- **Is a cap hiding an error?** Limits belong on trades. On a measurement, they only hide the problem.

*This post is for education only and isn't financial advice. All results are from a backtest, not live trading.*
