---
title: "Does the Opening Range Breakout Actually Work on NQ?"
description: "The most quoted ORB paper reports 676%. It isn't quite a breakout, and when someone charged it realistic costs on NQ, the edge came out at zero."
pubDate: "Jan 1 2027"
---

The opening range breakout is probably the best known intraday strategy. Mark the high and low of the first few minutes, then trade the break.

It also has a research paper behind it with a spectacular number. That makes it a good case study in how to read one.

## The headline

Zarattini and Aziz (2023) tested a five-minute version on QQQ, the Nasdaq ETF, from January 2016 to February 2023. It returned **676%**, against 169% for buying and holding.

Look at how it got there:

| | |
| --- | ---: |
| Win rate | 24% |
| Average trade | +0.13R |
| Maximum leverage | 4x |
| Slippage assumed | None |

**R** is the amount risked on a trade. So for every $100 at risk, the average trade made $13 before realistic costs. Three out of four trades lost.

## It isn't really a breakout

The paper's rule doesn't wait for a break. It looks at the direction of the first five-minute candle and enters at the open of the second. If the candle closed up, buy. If it closed down, sell.

That is a bet on **early momentum**, not on a level breaking. Plenty of people quote the paper to support a strategy it didn't test.

## What happens with costs

An independent replication ran the same rule on index CFDs from 2015 to 2026, across more than 2,800 sessions per market.

| Market | Before costs | After costs |
| --- | ---: | ---: |
| NQ | +0.131R | +0.002R |
| S&P 500 | +0.119R | -0.081R |
| Dow | +0.048R | -0.081R |
| DAX | +0.116R | -0.038R |
| FTSE | +0.050R | -0.079R |

The NQ figure before costs matches the paper almost exactly. So the result is real. It is also about the same size as the cost of trading it.

The stop explains why. A five-minute candle makes for a tight stop, so spread and slippage take a large share of the risk on every trade. The replication put that share at 6% to 12%. When your edge is 13% of risk, there isn't much left.

## The part that survives

The rule still beat entering in a random direction by roughly 0.10R to 0.13R on NQ, the DAX and the FTSE. The first few minutes do seem to carry information.

Academic work agrees, on a different horizon. Gao, Han, Li and Zhou (2018) found that the S&P 500's return in the first half hour, measured from the previous close, predicts its return in the **last** half hour. In an earlier draft the first half hour explained about 1.6% of the variation, and the link was stronger on volatile days.

An R² of 1.6% sounds like nothing. For a daily prediction in one of the most liquid markets in the world, it is a lot. It is also nowhere near enough to be right most of the time.

## What I take from it

1. **A predictable move isn't a profitable one.** The signal has to be bigger than the cost of acting on it.
2. **Check costs as a share of risk, not of price.** Two points on NQ is tiny against the index and large against a 20-point stop.
3. **Read the rule, not the title.** The entry here is different from what most people assume.
4. **Look for who repeated it.** The replication taught me more than the original.

If I were building on this, I wouldn't adjust the entry. I'd look for days when the expected move is large relative to the spread, because that is the ratio that decides the outcome.

## Sources

- Zarattini and Aziz (2023), [Can Day Trading Really Be Profitable?](https://papers.ssrn.com/abstract=4416622)
- [Replication on five indices](https://www.mql5.com/en/blogs/post/776235), MQL5
- [Opening Range Breakout Strategy](https://www.quantinsti.com/articles/opening-range-breakout-strategy/), QuantInsti
- Gao, Han, Li and Zhou (2018), [Market Intraday Momentum](https://profiles.wustl.edu/en/publications/market-intraday-momentum/)

*This post is for education only and isn't financial advice.*
