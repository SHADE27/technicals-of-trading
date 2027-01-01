---
title: "The Maths of a Prop Firm Challenge"
description: "A trader with no edge still passes about a quarter of the time. A trader with a real edge can fail more often than not. It comes down to position size."
pubDate: "Jan 1 2027"
---

A funded account challenge looks like a test of whether you can trade. Mathematically, it is a race between two barriers: hit the profit target before you hit the drawdown limit.

That problem was solved centuries ago. It's called the **gambler's ruin**.

## The setup

I used a generic challenge, not any particular firm's rules:

- Profit target: 6%
- Maximum drawdown: 4%
- No time limit
- Each trade wins or loses the same amount

## With no edge, you still pass sometimes

Start with a fixed drawdown, which stays at 4% below your starting balance. If every trade is a coin flip, the chance of reaching the target first is:

**Drawdown ÷ (drawdown + target) = 4 ÷ 10 = 40%**

Position size doesn't appear in the formula. With no edge, sizing changes how long it takes but not how often you pass. My simulation gave 40% at every size I tried.

Many challenges use a **trailing** drawdown instead, which follows your highest balance upwards. Now a good run also raises the floor. For a coin flipper taking small positions, the chance falls to:

**e^(-target ÷ drawdown) = e^(-1.5) = 22%**

One rule change cuts the pass rate almost in half. It is the most important line in the terms, and it reads like a detail.

So passing once doesn't prove you have an edge. Someone with none passes about one time in four.

## With an edge, size decides everything

Now give the trader a real edge: a 55% win rate, winning and losing the same amount. This is the trailing version over 40,000 simulated attempts:

| Risk per trade | No edge (50%) | Real edge (55%) | Typical trades, with edge |
| ---: | ---: | ---: | ---: |
| 2.00% | 30% | 39% | 4 |
| 1.00% | 26% | 44% | 14 |
| 0.50% | 25% | 59% | 51 |
| 0.25% | 23% | 83% | 172 |

Read the third column. It is the same trader, with the same skill, and the pass rate runs from 39% to 83% depending only on size.

At 2% risk, the trader with an edge still fails more often than not. Two straight losses are enough to end it, and two straight losses happen constantly at a 55% win rate.

## Why small size helps the skilled and hurts the unskilled

An edge is an average, and averages need repetition. Over four trades, luck dominates. Over 170, skill does.

So the two traders should want opposite things. With no edge, you want few trades and large size, because luck is your only route to the target. With an edge, you want many trades and small size, so that luck cancels out.

That has an uncomfortable implication. If big size feels like your best chance of passing, it is worth asking what that says about your edge.

## What the model leaves out

- **Costs.** Smaller size means more trades, and every trade pays. I've written about [what costs did to my own backtest](/blog/more-trades-worse-result/).
- **Time limits and daily loss limits.** Both punish slow, small trading.
- **Independence.** Real trades cluster. Losing streaks are longer than a coin suggests, which argues for even smaller size.
- **Trailing on open profit.** Some firms trail your highest unrealised balance, which is harsher than what I modelled.

## The takeaway

Before taking a challenge, work out two numbers: target ÷ drawdown, and drawdown ÷ risk per trade. The first tells you how hard the test is. The second tells you how many straight losses end it.

At 4% drawdown and 2% risk, the answer is two. I wouldn't call that a trading plan.

**Run it yourself:** [prop_challenge.py](/code/prop_challenge.py)

*This post is for education only and isn't financial advice.*
