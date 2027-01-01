---
title: "The Five Quant Strategies With the Best Evidence Behind Them"
description: "Trend, momentum, value, carry and pairs trading: what the original papers found, why each one might work, and how each one breaks."
pubDate: "Jan 1 2027"
---

Most lists of top strategies rank them by return. That is the easiest number to fake. I ranked by evidence instead: a published paper, a long sample, results in more than one market, and a reason for the edge to exist at all.

Five strategies clear that bar. Each one also has a documented way of losing money.

## 1. Time series momentum

**The rule:** if an asset has gone up over the past year, hold it. If it has gone down, short it. Each market is judged only against its own past.

**The evidence:** Moskowitz, Ooi and Pedersen (2012) tested 58 futures across equity indices, currencies, commodities and bonds. The 12-month version was profitable in every one of them. Returns persisted for up to a year, then partly reversed.

**Why it might work:** investors under-react to news at first, then pile in late. The authors also found that speculators profited at the expense of hedgers, who are paying for insurance and don't mind losing on it.

**How it breaks:** sideways markets. A trend follower buys high and sells low every time a move fails, and pays costs on each attempt.

This is the most relevant of the five to NQ, ES and gold, because it was tested on futures.

## 2. Cross-sectional momentum

**The rule:** rank stocks by past return. Buy the winners, short the losers. What matters is performance relative to other stocks, so you can be long something that has fallen.

**The evidence:** Jegadeesh and Titman (1993) found that buying six-month winners and selling six-month losers earned about 12% a year between 1965 and 1989.

**How it breaks:** violently. Daniel and Moskowitz studied its crashes. Between March and May 2009, the past losers rose 163% while the past winners rose 8%. Anyone short the losers was destroyed by the recovery, not by the crash.

That is **negative skew**: many small gains and an occasional disaster. A Sharpe ratio barely shows it.

## 3. Value

**The rule:** buy what is cheap relative to a fundamental anchor, such as book value, and short what is expensive.

**The evidence:** Fama and French (1992) made the case in US stocks. Asness, Moskowitz and Pedersen (2013) then found value and momentum premia across eight markets and asset classes.

**Why it might work:** there are two explanations. Either cheap stocks are riskier and you are paid to hold them, or investors extrapolate bad news too far. The data fits both, which is why the argument has lasted for decades.

**How it breaks:** slowly. Cheap things can get cheaper for years. The useful finding is that value and momentum tend to be negatively correlated, so a portfolio of both is steadier than either alone.

## 4. Carry

**The rule:** hold assets that pay you if prices don't move, and short the ones that cost you. In currencies, that means borrowing at low interest rates and lending at high ones. In futures, it comes from the shape of the curve.

**The evidence:** Koijen, Moskowitz, Pedersen and Vrugt (2018) extended carry well beyond currencies. In their 2013 working paper, carry within a single asset class had an average Sharpe ratio of about 0.7, and a portfolio diversified across asset classes reached 1.1.

**How it breaks:** all at once. Carry strategies in different markets are usually uncorrelated, but they do badly together in global recessions. The diversification fades when you need it most.

## 5. Pairs trading

**The rule:** find two assets that move together. When the gap between them widens, short the expensive one, buy the cheap one, and wait for the gap to close.

**The evidence:** Gatev, Goetzmann and Rouwenhorst (2006) tested this on US stocks from 1962 to 2002 and found excess returns of up to 11% a year.

**How it breaks:** everyone learns it. Do and Faff (2010) confirmed that profits had been declining, although the strategy still did well in turbulent periods such as the financial crisis. I've written separately about [the statistical trap in choosing pairs](/blog/correlation-is-not-a-pair/).

## The number that applies to all five

McLean and Pontiff (2016) took 97 published predictors of stock returns and checked what happened afterwards. Returns were 26% lower outside the original sample, and **58% lower after publication**.

The first drop is an upper limit on data mining: some of the original result was luck. The rest looks like traders reading the paper.

So take any published return and more than halve it before you start. Then take off your own costs.

## What they have in common

| Strategy | You get paid for | It fails when |
| --- | --- | --- |
| Time series momentum | Following slow reactions | Markets go sideways |
| Cross-sectional momentum | Backing relative winners | Losers rebound sharply |
| Value | Holding what others avoid | Cheap stays cheap |
| Carry | Bearing crash risk | Recession hits |
| Pairs | Supplying liquidity | The relationship breaks |

None of these is free money. Each pays you for doing something uncomfortable, and the discomfort is probably why the return survives. If you can't say who is on the other side of your trade and why they accept losing, you may not have found an edge. You may have found a pattern.

## Papers

- Moskowitz, Ooi and Pedersen (2012), [Time Series Momentum](https://papers.ssrn.com/abstract=2089463)
- Jegadeesh and Titman (1993), Returns to Buying Winners and Selling Losers, *Journal of Finance*
- Daniel and Moskowitz (2014), [Momentum Crashes](https://www.nber.org/system/files/working_papers/w20439/w20439.pdf)
- Fama and French (1992), The Cross-Section of Expected Stock Returns, *Journal of Finance*
- Asness, Moskowitz and Pedersen (2013), [Value and Momentum Everywhere](https://pages.stern.nyu.edu/~lpederse/papers/ValMomEverywhere.pdf)
- Koijen, Moskowitz, Pedersen and Vrugt (2018), [Carry](https://www.nber.org/papers/w19325)
- Gatev, Goetzmann and Rouwenhorst (2006), [Pairs Trading](https://nber.org/papers/w7032)
- Do and Faff (2010), [Does Simple Pairs Trading Still Work?](https://econpapers.repec.org/RePEc:taf:ufajxx:v:66:y:2010:i:4:p:83-95)
- McLean and Pontiff (2016), [Does Academic Research Destroy Stock Return Predictability?](https://www.gwern.net/doc/economics/2016-mclean.pdf)

*This post is for education only and isn't financial advice.*
