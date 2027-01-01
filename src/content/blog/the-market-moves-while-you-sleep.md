---
title: "The Stock Market Makes Its Money While You Sleep"
description: "Over decades, most of the S&P 500's gains came overnight and the trading day added little. Here's the evidence, the explanations, and why it's hard to trade."
pubDate: "Jan 1 2027"
---

Split the S&P 500's return into two parts: what it earns while the US market is open, and what it earns while it is closed.

You would expect the day to matter more. That is when the volume is, when companies are traded, and when most people are watching. The data says the opposite.

## The evidence

Cooper, Cliff and Gulen (2008) looked at 1993 to 2003 and found that the entire equity premium was earned overnight. A 2025 paper by Glasserman, Krstovski, Laliberte and Mamaysky reports that the pattern has held for about 30 years: nearly all the gains came overnight, while the average return during the day was flat or negative.

Futures let you look closer, because ES trades almost around the clock. Researchers at the New York Fed and Copenhagen Business School broke it down by hour from 1998 to 2019. The market's total return was about 4.3% a year, and the overnight session made up 2.6 points of it.

Much of it came from a single hour. Between **2 a.m. and 3 a.m. New York time**, the market drifted upwards at an annualised 3.6%. That is when Europe opens.

## Why would this happen?

**Inventory.** This is the New York Fed explanation. When investors sell heavily into the US close, market makers have to buy, and end the day holding more risk than they want. They need compensation for carrying it. As European traders arrive, they can pass it on, and the price recovers. The return is a fee for holding risk when few others will.

**News.** Companies report outside trading hours, so overnight is when information arrives. Holding through it is risky, and risk should be paid.

**Different crowds.** The people who trade at the open aren't the people who trade at the close. Steady buying pressure from one group at one time of day pushes returns into one part of the clock.

These aren't exclusive. But the first makes a testable prediction, that the drift should be larger after heavy selling. That is what the authors report.

## So buy the close and sell the open?

It is the obvious trade: hold overnight, sit in cash all day. The problem is arithmetic.

You would trade about 252 round trips a year. One ES tick is 0.25 points. With the index at 6,000, giving up a single tick per round trip costs:

**0.25 ÷ 6,000 × 252 ≈ 1% a year**

Add commission and it climbs further. Set that against the 2.6% a year in the Fed study, and a large part is gone before you've had a bad night. Retail spreads, financing and taxes do more damage.

You also keep the worst risk. Overnight is when markets gap, and a stop-loss can't help you at a price that never traded.

## What it is useful for

I think the effect matters more as context than as a strategy.

- **Day traders** work the part of the clock that has historically had almost no upward drift. A long-only day trading strategy gets no help from the market, so its edge has to come entirely from the trader.
- **Backtests** on ES should separate the sessions. A strategy that holds overnight may only be collecting the drift, in the same way that [my oil model was mostly collecting a rally](/blog/first-post/).
- **Buy and hold** looks better than it feels. You collect the overnight return and pay the spread once.

It is also a reminder that "the market went up" hides a question. When?

## Papers

- Boyarchenko, Larsen and Whelan (2020), [The Overnight Drift](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf), and their [summary for the New York Fed](https://libertystreeteconomics.newyorkfed.org/2021/05/the-overnight-drift-in-us-equity-returns)
- Glasserman, Krstovski, Laliberte and Mamaysky (2025), [Does Overnight News Explain Overnight Returns?](https://arxiv.org/abs/2507.04481)
- Cooper, Cliff and Gulen (2008), Return Differences Between Trading and Non-Trading Hours

*This post is for education only and isn't financial advice.*
