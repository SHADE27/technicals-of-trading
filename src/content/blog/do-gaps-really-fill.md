---
title: "Do Gaps Really Fill? 26 Years of the S&P and Nasdaq"
description: "63% of S&P gaps fill the same day, which sounds like an edge. Then I measured how often price goes the same distance the other way."
pubDate: "Jan 1 2027 21:13 GMT"
---

"Gaps always fill" might be the most repeated line in futures trading. The market opens away from yesterday's close, and price is supposed to be pulled back to it.

I tested every gap since 2000. The claim is mostly true, and mostly useless. The reason is a question nobody asks: **compared with what?**

## The test

ES and NQ trade almost all night, so a free daily futures file doesn't contain the gap traders mean. I used SPY and QQQ instead. They track the same two indices, and they open at 9:30 with a real gap.

- A **gap** is an open at least 0.05% away from yesterday's close. That gives 6,093 on SPY and 6,282 on QQQ.
- It **fills** if price touches yesterday's close during that day's session.

## The claim looks good

| Filled within | SPY | QQQ |
| --- | ---: | ---: |
| The same day | 63% | 65% |
| 5 days | 84% | 83% |
| 20 days | 92% | 91% |
| A year | 97% | 97% |

If you stopped here, you'd fade every gap you saw.

## Compared with what?

Say SPY closes at 500 and opens at 501. A fill needs a $1 fall. But SPY moves more than $1 on most days anyway, in both directions.

So I ran a **placebo**. For every gap I also checked whether price went the same distance the *other* way. In this example, did it reach 502? Nobody has a theory about why it should. There is no old close sitting there.

<figure class="chart"><p class="chart-title">How often price covers the distance, by gap size</p><p class="keys"><span class="key a">Filled the gap</span><span class="key b">Went the same distance the other way</span></p><svg class="wide" viewBox="0 0 680 340" role="img" aria-label="Bar chart. Small gaps fill 82% of the time and travel the same distance the other way 76% of the time. Gaps over 2% fill 36% of the time against 17%."><line x1="46.0" y1="312.0" x2="672.0" y2="312.0" class="axis"/><text x="38.0" y="316.5" text-anchor="end">0%</text><line x1="46.0" y1="237.0" x2="672.0" y2="237.0" class="grid"/><text x="38.0" y="241.5" text-anchor="end">25%</text><line x1="46.0" y1="162.0" x2="672.0" y2="162.0" class="grid"/><text x="38.0" y="166.5" text-anchor="end">50%</text><line x1="46.0" y1="87.0" x2="672.0" y2="87.0" class="grid"/><text x="38.0" y="91.5" text-anchor="end">75%</text><line x1="46.0" y1="12.0" x2="672.0" y2="12.0" class="grid"/><text x="38.0" y="16.5" text-anchor="end">100%</text><path class="a" d="M83.6 312.0V71.0Q83.6 67.0 87.6 67.0H103.6Q107.6 67.0 107.6 71.0V312.0Z"><title>0.05-0.25%: filled 82%</title></path><path class="b" d="M109.6 312.0V88.9Q109.6 84.9 113.6 84.9H129.6Q133.6 84.9 133.6 88.9V312.0Z"><title>0.05-0.25%: same distance the other way 76%</title></path><text x="95.6" y="61.0" text-anchor="middle" class="val">82</text><text x="121.6" y="78.9" text-anchor="middle" class="val">76</text><text x="108.6" y="333.0" text-anchor="middle">0.05-0.25%</text><path class="a" d="M208.8 312.0V127.3Q208.8 123.3 212.8 123.3H228.8Q232.8 123.3 232.8 127.3V312.0Z"><title>0.25-0.5%: filled 63%</title></path><path class="b" d="M234.8 312.0V146.5Q234.8 142.5 238.8 142.5H254.8Q258.8 142.5 258.8 146.5V312.0Z"><title>0.25-0.5%: same distance the other way 56%</title></path><text x="220.8" y="117.3" text-anchor="middle" class="val">63</text><text x="246.8" y="136.5" text-anchor="middle" class="val">56</text><text x="233.8" y="333.0" text-anchor="middle">0.25-0.5%</text><path class="a" d="M334.0 312.0V176.5Q334.0 172.5 338.0 172.5H354.0Q358.0 172.5 358.0 176.5V312.0Z"><title>0.5-1%: filled 47%</title></path><path class="b" d="M360.0 312.0V195.4Q360.0 191.4 364.0 191.4H380.0Q384.0 191.4 384.0 195.4V312.0Z"><title>0.5-1%: same distance the other way 40%</title></path><text x="346.0" y="166.5" text-anchor="middle" class="val">47</text><text x="372.0" y="185.4" text-anchor="middle" class="val">40</text><text x="359.0" y="333.0" text-anchor="middle">0.5-1%</text><path class="a" d="M459.2 312.0V213.8Q459.2 209.8 463.2 209.8H479.2Q483.2 209.8 483.2 213.8V312.0Z"><title>1-2%: filled 34%</title></path><path class="b" d="M485.2 312.0V237.5Q485.2 233.5 489.2 233.5H505.2Q509.2 233.5 509.2 237.5V312.0Z"><title>1-2%: same distance the other way 26%</title></path><text x="471.2" y="203.8" text-anchor="middle" class="val">34</text><text x="497.2" y="227.5" text-anchor="middle" class="val">26</text><text x="484.2" y="333.0" text-anchor="middle">1-2%</text><path class="a" d="M584.4 312.0V207.1Q584.4 203.1 588.4 203.1H604.4Q608.4 203.1 608.4 207.1V312.0Z"><title>over 2%: filled 36%</title></path><path class="b" d="M610.4 312.0V264.9Q610.4 260.9 614.4 260.9H630.4Q634.4 260.9 634.4 264.9V312.0Z"><title>over 2%: same distance the other way 17%</title></path><text x="596.4" y="197.1" text-anchor="middle" class="val">36</text><text x="622.4" y="254.9" text-anchor="middle" class="val">17</text><text x="609.4" y="333.0" text-anchor="middle">over 2%</text></svg><svg class="narrow" viewBox="0 0 350 300" role="img" aria-label="Bar chart. Small gaps fill 82% of the time and travel the same distance the other way 76% of the time. Gaps over 2% fill 36% of the time against 17%."><line x1="46.0" y1="272.0" x2="342.0" y2="272.0" class="axis"/><text x="38.0" y="276.5" text-anchor="end">0%</text><line x1="46.0" y1="207.0" x2="342.0" y2="207.0" class="grid"/><text x="38.0" y="211.5" text-anchor="end">25%</text><line x1="46.0" y1="142.0" x2="342.0" y2="142.0" class="grid"/><text x="38.0" y="146.5" text-anchor="end">50%</text><line x1="46.0" y1="77.0" x2="342.0" y2="77.0" class="grid"/><text x="38.0" y="81.5" text-anchor="end">75%</text><line x1="46.0" y1="12.0" x2="342.0" y2="12.0" class="grid"/><text x="38.0" y="16.5" text-anchor="end">100%</text><path class="a" d="M53.3 272.0V63.7Q53.3 59.7 57.3 59.7H70.6Q74.6 59.7 74.6 63.7V272.0Z"><title>0.05-0.25%: filled 82%</title></path><path class="b" d="M76.6 272.0V79.1Q76.6 75.1 80.6 75.1H93.9Q97.9 75.1 97.9 79.1V272.0Z"><title>0.05-0.25%: same distance the other way 76%</title></path><text x="63.9" y="53.7" text-anchor="middle" class="val">82</text><text x="87.3" y="69.1" text-anchor="middle" class="val">76</text><text x="75.6" y="293.0" text-anchor="middle">&lt;0.25</text><path class="a" d="M112.5 272.0V112.5Q112.5 108.5 116.5 108.5H129.8Q133.8 108.5 133.8 112.5V272.0Z"><title>0.25-0.5%: filled 63%</title></path><path class="b" d="M135.8 272.0V129.1Q135.8 125.1 139.8 125.1H153.1Q157.1 125.1 157.1 129.1V272.0Z"><title>0.25-0.5%: same distance the other way 56%</title></path><text x="123.1" y="102.5" text-anchor="middle" class="val">63</text><text x="146.5" y="119.1" text-anchor="middle" class="val">56</text><text x="134.8" y="293.0" text-anchor="middle">0.25-0.5</text><path class="a" d="M171.7 272.0V155.1Q171.7 151.1 175.7 151.1H189.0Q193.0 151.1 193.0 155.1V272.0Z"><title>0.5-1%: filled 47%</title></path><path class="b" d="M195.0 272.0V171.5Q195.0 167.5 199.0 167.5H212.3Q216.3 167.5 216.3 171.5V272.0Z"><title>0.5-1%: same distance the other way 40%</title></path><text x="182.3" y="145.1" text-anchor="middle" class="val">47</text><text x="205.7" y="161.5" text-anchor="middle" class="val">40</text><text x="194.0" y="293.0" text-anchor="middle">0.5-1</text><path class="a" d="M230.9 272.0V187.5Q230.9 183.5 234.9 183.5H248.2Q252.2 183.5 252.2 187.5V272.0Z"><title>1-2%: filled 34%</title></path><path class="b" d="M254.2 272.0V207.9Q254.2 203.9 258.2 203.9H271.5Q275.5 203.9 275.5 207.9V272.0Z"><title>1-2%: same distance the other way 26%</title></path><text x="241.5" y="177.5" text-anchor="middle" class="val">34</text><text x="264.9" y="197.9" text-anchor="middle" class="val">26</text><text x="253.2" y="293.0" text-anchor="middle">1-2</text><path class="a" d="M290.1 272.0V181.6Q290.1 177.6 294.1 177.6H307.4Q311.4 177.6 311.4 181.6V272.0Z"><title>over 2%: filled 36%</title></path><path class="b" d="M313.4 272.0V231.7Q313.4 227.7 317.4 227.7H330.7Q334.7 227.7 334.7 231.7V272.0Z"><title>over 2%: same distance the other way 17%</title></path><text x="300.7" y="171.6" text-anchor="middle" class="val">36</text><text x="324.1" y="221.7" text-anchor="middle" class="val">17</text><text x="312.4" y="293.0" text-anchor="middle">>2</text></svg><figcaption>SPY, 6,093 gaps, 2000 to 2026. Gap size as a percentage of yesterday's close.</figcaption></figure>

Overall, SPY filled 63% of its gaps. It reached the meaningless level on the other side **57%** of the time. On QQQ it was 65% against 59%.

Most of the famous fill rate has nothing to do with gaps. It says that markets move around, and that yesterday's close is usually close by. The actual pull of the gap is worth six or seven percentage points.

Size matters for the same reason. An SPY gap under 0.25% fills 82% of the time because the target is tiny. Once the gap passes 1%, about two thirds stay open that day.

## Can you trade what's left?

The simple version: fade the gap at the open, take profit at yesterday's close, and get out at today's close if it never fills.

| | SPY | QQQ |
| --- | ---: | ---: |
| Winning trades | 71% | 71% |
| Average win | 0.37% | 0.47% |
| Average loss | -0.73% | -1.05% |
| Average trade | 0.051% | 0.027% |
| After 0.02% costs | 0.031% | 0.007% |
| $1 becomes | $5.61 | $1.13 |
| Worst drawdown | -16% | -72% |

The win rate is identical. The results aren't even close.

I expected this to fail on both, and on SPY it didn't. The average trade survives a 0.02% round trip, and it was positive in all three nine-year blocks I checked. The t-statistic is 5.5, which is hard to put down to luck.

On QQQ the same rule made 13% in 26 years and lost 72% on the way. Since 2018 the average trade has been negative before any costs.

Before anyone trades the SPY version, two warnings. It assumes you get filled at the exact opening price, which is when spreads are at their widest. And the whole edge is 0.051% a trade, so an extra 0.03% of slippage on top of my cost takes nearly all of it.

Academic work fits this. [Berkman and co-authors (2012)](https://doi.org/10.1017/S0022109012000270) found that US stocks tend to rise overnight and then reverse during the day, because the opening price is pushed too high. The effect was concentrated in stocks that had just grabbed retail attention. Gaps do lean back. They don't lean far.

## The gaps that never filled

By the end of 2026, 94 SPY gaps were still open, and 95% of them were gaps **up**. The oldest is 10 March 2009, the day after the market bottomed.

Anyone who shorted that open and waited for the fill would still be waiting, almost 18 years later. That's the problem with "always". Most gaps come back. A few are the first day of a trend, and those are the ones that hurt.

## What I take from it

1. **A hit rate means nothing without a baseline.** 63% sounds like an edge until random movement scores 57%.
2. **Win rate isn't expectancy.** Both markets won 71% of the time. One made money, and the other lost 72% of its value along the way.
3. **Test the second market.** SPY alone would have made a much more exciting post.
4. **"It always fills" isn't a stop-loss.** It's what people say instead of having one.

**Run it yourself:** [gaps.py](/code/gaps.py), which also needs [market_data.py](/code/market_data.py) in the same folder

## Papers

- Berkman, Koch, Tuttle and Zhang (2012), [Paying Attention: Overnight Returns and the Hidden Cost of Buying at the Open](https://doi.org/10.1017/S0022109012000270), Journal of Financial and Quantitative Analysis

Prices are daily data from Yahoo Finance, 3 January 2000 to 31 December 2026. Dividends are ignored, which slightly inflates the number of small gaps down.

*This post is for education only and isn't financial advice.*
