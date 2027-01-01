---
title: "I Tested 200 Worthless Strategies. The Best One Looked Brilliant"
description: "A simulation of what happens when you keep testing until something works, and why a Sharpe ratio means nothing without the number of attempts."
pubDate: "Jan 1 2027"
---

Here is a strategy with a Sharpe ratio of 2.8 over a full year of daily data. Many funds would be pleased with half that.

It has no edge at all. I know, because it was generated from random numbers.

## The experiment

I simulated strategies whose daily returns were pure noise, with a true average of exactly zero. Then I did what most people do with backtests: try several, keep the best, and ignore the rest.

I repeated that 2,000 times for each number of attempts.

| Strategies tested | Average Sharpe of the best | Chance the best is above 2 |
| ---: | ---: | ---: |
| 1 | 0.0 | 3% |
| 5 | 1.2 | 12% |
| 12 | 1.6 | 25% |
| 50 | 2.3 | 70% |
| 200 | 2.8 | 99% |
| 1,000 | 3.3 | 100% |

With one attempt, a Sharpe above 2 is rare. With 200, it's almost guaranteed. Nothing about the strategies changed. Only the number of tries did.

## The following year

I then took the best of each 200 and ran it for another year. Its average Sharpe ratio was **-0.01**.

The winner wasn't a good strategy that got worse. It was never good. It was the luckiest of 200, and luck doesn't carry over.

## You run more tests than you think

Two hundred sounds like a lot. It isn't.

Take a moving average crossover. Try 10 fast lengths, 10 slow lengths and 2 stop sizes, and you have run 200 tests before changing market or timeframe. An optimiser does it in seconds and shows you only the winner.

Neighbouring settings give similar results, so those 200 aren't fully independent and the real inflation is smaller. But it's still there, and it's invisible in the final chart.

The worst part is the tests you don't count: the idea you dropped after one bad chart, the month you excluded because it was unusual, the strategy someone else tried and never posted.

## What to do about it

**Raise the bar.** The usual threshold for significance is a t-statistic of about 2. Harvey, Liu and Zhu argue that after decades of researchers mining the same data, a new factor should have to clear 3.

**Know the link between Sharpe and t.** For an annual Sharpe ratio, t is the Sharpe multiplied by the square root of the number of years. A Sharpe of 1 needs four years of data to reach a t-statistic of 2, and nine to reach 3. That is why one great year proves so little.

**Write down every test.** Bailey and López de Prado's **deflated Sharpe ratio** corrects a result for the number of trials behind it. It only works if you know the number.

**Keep data you never touch.** One untouched period, used once. If you look, adjust and look again, it has become part of the training data.

## Applying this to myself

My own [Strait Signal](/blog/first-post/) research tested 12 combinations, and one passed at the 5% level. The table says what 12 tries on noise can do: a quarter of the time, the best of them shows a Sharpe above 2. So I didn't trade it.

When someone shows you a backtest, the most useful question isn't about the return. It's "how many did you try?"

**Run it yourself:** [fake_edge.py](/code/fake_edge.py)

## Papers

- Harvey, Liu and Zhu (2016), [... and the Cross-Section of Expected Returns](https://nber.org/papers/w20592)
- Harvey and Liu (2015), [Backtesting](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Bailey and López de Prado (2021), [How Backtest Overfitting in Finance Leads to False Discoveries](https://academic.oup.com/jrssig/article/18/6/22/7038278)

*This post is for education only and isn't financial advice.*
