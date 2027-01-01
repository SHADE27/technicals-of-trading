---
title: "I Loosened My Entry Filter and Costs Ate the Improvement"
description: "Nearly twice the trades, smaller losses before costs, and a worse final return. What three runs of one backtest taught me about trading costs."
pubDate: "Jan 1 2027"
---

*The backtests in this post were run in April 2026.*

My backtest was rejecting 76% of its own signals. That felt like too many, so I loosened the filter.

The trades got better before costs. The final return got worse.

## The setup

This is from [Strait Signal](/blog/first-post/), my oil model built around the 2026 Iran conflict. When an event fired a signal, the model didn't trade straight away. It looked for confirmation from the market in three forms:

- a price breakout
- unusually high volume
- a wider trading range than normal

At first, a trade needed two of the three. I lowered that to one, and let signals near the Strait of Hormuz through without any. Everything was charged 15 basis points plus $2.50 a trade.

## The result

| | Strict filter | Loose filter |
| --- | ---: | ---: |
| Trades | 19 | 35 |
| Signals rejected | 76% | 55% |
| Result before costs | -$379 | -$58 |
| Costs | $658 | $1,259 |
| Result after costs | -$1,038 | -$1,317 |

Before costs, loosening the filter helped. The loss shrank by $321, almost to zero. If I had only looked at that row, I would have called it progress.

But costs rose by $600. The change gained me $321 and cost me $600.

## The hurdle every trade has to clear

Divide total costs by the number of trades and both versions come out at about **$35 a trade**. The average position was around $5,600, so each trade had to make roughly 0.6% just to break even.

Now compare that with what the trades earned before costs:

| | Before costs, per trade | Cost per trade |
| --- | ---: | ---: |
| Strict filter | -$20 | $35 |
| Loose filter | -$2 | $36 |

Neither version was anywhere near the hurdle. Changing the filter was never going to fix that, because the filter only decides how many trades you take. It can't create an edge that isn't there.

Small positions make this worse. Some of my trades were only 0.4% of the portfolio, about $400. A flat fee barely matters on a large position, but it takes a real bite out of a $400 one.

## What changed the numbers

The next version started from a different question. Instead of asking how many signals to accept, I measured which ones had been followed by a move at all. Then I traded only those, in crude only, and held them for longer.

| | Loose filter | Research first |
| --- | ---: | ---: |
| Trades | 35 | 23 |
| Before costs, per trade | -$2 | +$193 |
| Cost per trade | $36 | $32 |
| Result after costs | -$1,317 | +$3,697 |

Cost per trade hardly moved. What changed was the size of the move each trade was trying to catch.

## Before you believe that last column

It has a serious flaw. I picked the rules using the same month of data I then tested them on, so the result is flattered. Oil was also rising strongly, and most of those trades were long. Buying crude and holding it made 23.23% over the same period, against 3.70% for this version.

So I wouldn't use it as proof of an edge. What I trust is the comparison in the first table, because it doesn't need the strategy to be good. It shows how a change can improve your signals and still lose you more money.

## What I do differently

1. **Work out the hurdle first.** Cost per trade divided by average position size is the move you need to break even. If your signal doesn't usually move that far, stop there.
2. **Look at results before and after costs, side by side.** Before costs tells you about the signal. After costs tells you about the strategy.
3. **Be suspicious of adding trades.** More trades only help if each one clears the hurdle by itself.

*This post is for education only and isn't financial advice. All results are from a backtest, not live trading.*
