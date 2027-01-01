---
title: "Loss Aversion on the Trading Floor"
description: "Professional futures traders take more risk after a losing morning, and the rest of the market profits from it. What behavioural finance says about the worst trade of the day."
pubDate: "Jan 1 2027"
---

Loss aversion is usually taught with small bets in a psychology lab. Students turn down a coin flip that pays £15 if they win and costs £10 if they lose, although it is clearly in their favour.

A fair objection is that professionals with real money would grow out of it. Somebody checked.

## The theory in one paragraph

Kahneman and Tversky's **prospect theory** makes two claims that matter here. People judge outcomes against a **reference point**, not by total wealth. And around that point, losses hurt more than equal gains please. A consequence is that people become **risk-seeking** when they are losing, because a gamble offers a way back to zero.

For a day trader, the reference point is obvious: today's starting balance.

## The professionals

Coval and Shumway (2005) studied 426 traders in Treasury bond futures at the Chicago Board of Trade. These were full-time professionals trading their own accounts.

They split each day in half. In a working version of the paper, traders who had lost money in the morning were about **15% more likely** to take above-average risk in the afternoon than those who had made money. They placed more trades, and larger ones.

Nothing about the market justified it. The only thing that had changed was their own profit and loss.

## Somebody was on the other side

Those traders bought at higher prices and sold at lower prices than the ones just before, in effect paying to get back to even. And those prices **reversed**, more quickly than prices set by other traders.

So the market worked out that there was no information in those trades. Being desperate looked different from being informed, and someone was paid for noticing.

It is one of the clearest links I know between a psychological bias and a price.

## The slower version

The same bias works over months. Odean (1998) analysed 10,000 accounts at a discount broker and found that investors sold their winners far more readily than their losers, known as the **disposition effect**. The winners they sold went on to beat the losers they kept.

Selling a loser makes the loss real. Keeping it leaves the reference point open. The account pays for that comfort.

It may even feed into strategy. If holders sell winners too early, prices rise more slowly than they should after good news. That is one proposed explanation for [momentum](/blog/top-5-quant-strategies/), the tendency of winners to keep winning.

## Is the bias that simple?

Not entirely. Ben-David and Hirshleifer looked again and found that the chance of selling is V-shaped: over short holding periods, people are more likely to sell big losers than small ones. They argue that changing beliefs explain the pattern better than a simple dislike of realising losses.

I think that is a fair challenge to the explanation, but less so to the behaviour. For a trader, the practical problem is the same either way.

## Designing around it

Knowing about a bias doesn't remove it. The Chicago traders weren't ignorant, they were in a losing position. So the fix has to be made before the loss.

1. **Set a daily loss limit before the open.** It removes the afternoon decision from the person least able to make it.
2. **Fix position size in advance.** The evidence is about size rising after losses, so make that impossible.
3. **Move the reference point.** Today's balance is an arbitrary line. Judging yourself over 50 trades makes one morning matter less.
4. **Ask the entry question.** "If I had no position, would I open this one now?" If not, you are holding it for the reference point.

Prop firms enforce the first rule with a daily loss limit. Traders tend to see it as the firm protecting itself. It is also protecting them from the version of themselves that exists at 2 p.m. on a bad day.

## Papers

- Kahneman and Tversky (1979), Prospect Theory: An Analysis of Decision under Risk, *Econometrica*
- Coval and Shumway (2005), [Do Behavioral Biases Affect Prices?](https://deepblue.lib.umich.edu/handle/2027.42/115930)
- Odean (1998), [Are Investors Reluctant to Realize Their Losses?](https://faculty.haas.berkeley.edu/odean/papers/disposition/disposition.html)
- Ben-David and Hirshleifer (2011), [Are Investors Really Reluctant to Realize Their Losses?](https://en-coller.tau.ac.il/sites/nihul_en.tau.ac.il/files/media_server/Recanati/management/seminars/account/Ben-David_Hirshleifer_2011_12_13_v1.pdf)

*This post is for education only and isn't financial advice.*
