---
title: "Building Strait Signal: An Event-Driven Oil Model for the 2026 Iran Conflict"
description: "I tested 104 compiled strike events from the 2026 Iran conflict to see if they predict oil prices. Only those near Hormuz showed a possible edge, and buy and hold still won."
pubDate: "Apr 4 2026"
---

My model returned 10.40% in under a month. Buying crude and doing nothing returned 23.23%.

A return means very little until you know what produced it. This post takes my own backtest apart to find out how much was signal, how much was market, and how much was luck.

The model is called Strait Signal. It asks one question: when a strike lands near key energy infrastructure, does oil move enough afterwards to trade? I built it in spring 2026, using prices from 28 February to 25 March 2026. It has never traded live.

## The hypothesis

Oil prices reflect expected supply, not just current supply. A strike doesn't have to destroy a single barrel to move the market. It only has to change the probability that barrels stop flowing. That extra cost of uncertainty is the **geopolitical risk premium**.

This gives a testable prediction. The Strait of Hormuz is a chokepoint, so a threat there affects exports from several countries at once. Damage to one inland refinery is a local problem. If the market prices risk sensibly, location should matter.

There is a catch. Markets are fast, and if the news is fully priced in within minutes, there is nothing left for me to trade. So the real question isn't "do strikes move oil?" but "does oil keep moving after the strike is known?"

Strait Signal tests that by measuring the distance from each strike to refineries, export terminals and the strait, then tracking crude over the next 1 to 24 hours.

## The data, and its biggest weakness

Prices are hourly bars from Yahoo Finance for WTI (`CL=F`) and Brent (`BZ=F`).

The strikes are weaker. I couldn't get access to ACLED, the conflict database I wanted, so the model uses 104 events compiled with AI help from public reporting. It is a representative sample, not a full record. Locations are approximate, and I haven't verified each timestamp.

For an event study, that is a serious limitation. If an event is logged three hours late, the "reaction" I measure may be something else entirely. Read the results as a test of the method, not as evidence about how oil responds to strikes.

## Version 1 was a lesson in fake profit

The first version made $8,507 on $100,000. It also used daily prices, charged no transaction costs, and traded 17 tickers without checking whether any of them responded to strikes.

Then I made it more realistic:

| Version | Return |
| --- | ---: |
| v1: daily prices, no costs | +8.51% |
| v2: hourly prices, costs, confirmation | -1.04% |
| v2 with looser confirmation | -1.32% |
| v2 trading only what the research supported | +3.70% |
| v2.2: Hormuz focus plus a 35% crude holding | +10.40% |
| Buy and hold WTI | +23.23% |

The first profit didn't survive realistic assumptions. So I reversed the process: measure the edge first, then build trading rules around it.

## Does location matter?

This is the average WTI return after each type of event, for events with usable price data:

| Condition | 6h | 12h | 24h | Events |
| --- | ---: | ---: | ---: | ---: |
| Near Hormuz | +2.03% | +3.40% | +4.97% | 17 |
| Near a refinery | -0.20% | +0.82% | +2.06% | 36 |
| Other strikes | +0.08% | +0.16% | +1.97% | 29 |
| No strike (baseline) | +0.71% | +1.42% | +2.83% | 311 hours |

The bottom row is the important one. A 4.97% gain sounds huge, but oil was rising anyway. What matters is the **excess return**, the part above the baseline: 4.97% minus 2.83%, or about 2.1 percentage points.

Refinery strikes make the point even better. Oil rose 2.06% in the 24 hours after them, which looks bullish until you see that it rose more when nothing happened.

Hormuz was the only group above the baseline, which is what the hypothesis predicted. It would be easy to stop here.

## Signal or noise?

An average can look impressive because of a few lucky observations. A t-statistic checks for that by dividing the size of an effect by the uncertainty around it. As a rule of thumb, you want about 2 or more.

On 4-hour WTI returns, Hormuz scored 0.93. The effect was smaller than its own margin of uncertainty, so I can't rule out chance.

That doesn't prove there is no effect. It means 17 events can't tell us. Uncertainty shrinks with the square root of the sample size, so if the effect were real and stayed the same size, I would need roughly 80 Hormuz events to reach a t-statistic of 2.

There was one trap left. Of the 12 combinations I tested, one did pass at the 5% level: RTX, a defence stock, after refinery strikes. It's tempting to call that a discovery. But at a 5% threshold, 12 independent tests would throw up at least one false positive about 46% of the time. This is the **multiple testing problem**: search enough combinations and something will look significant. I had no strong reason to expect that result, so I didn't trade it.

## Where the profit came from

Version 2.2 made $10,344. Returns can be split into **beta**, what you earn from being exposed to the market, and **alpha**, what your decisions add on top.

- $7,944 came from holding 35% of the portfolio in crude throughout. That is pure beta.
- $2,400 came from the signals, across 15 trades, after $625 in costs.

So about 77% of the profit came from owning oil while oil went up. Even the $2,400 isn't pure alpha, because nearly all of those trades were long in a rising market.

The win rate has the same problem. The signals won 9 trades out of 15, or 60%. The average win was 1.18 times the average loss, so the break-even win rate was about 46%. That looks like a comfortable margin, but a strategy with no edge at all would still win 9 or more out of 15 about 20% of the time.

Comparing the model with 100% buy and hold is also slightly unfair, because it was mostly in cash. A proper comparison adjusts for average exposure over time. My first attempt measured turnover instead, meaning how much I traded rather than how much I held and for how long. I'm leaving that figure out until I've rerun it.

## What would change my mind

These are the problems I'd attack first if this were someone else's backtest:

1. **It's in-sample.** I found the rules and tested them on the same month, so the result is flattered.
2. **The events overlap.** Several Hormuz strikes happened within hours of each other, so their 24-hour returns share the same price moves. The true sample is smaller than 17.
3. **It's one regime.** One conflict, one month, one strong uptrend. Almost any long signal would have looked good.
4. **The baseline is rough.** It scales average hourly drift up to 24 hours. Matched 24-hour windows would be a fairer comparison.
5. **The event times are unverified.** Everything else depends on them.

The next version needs verified timestamps and a period the model has never seen. If the Hormuz effect survives both, it becomes interesting. If it doesn't, I'll post that too.

## The takeaway

Strait Signal made money, and I still can't say it works. Those are different claims, and the gap between them is where most bad strategies hide.

So when you see a backtest, including mine, ask three questions:

- What would I have made by just holding the asset?
- How many trades or events is this based on?
- Was it tested on data it hadn't already seen?

If the answers are missing, the return is just a number.

*This post is for education only and isn't financial advice. All results are from a backtest, not live trading.*
