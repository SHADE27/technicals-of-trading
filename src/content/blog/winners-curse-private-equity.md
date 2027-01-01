---
title: "The Winner's Curse: Why Private Equity Auctions Punish the Winner"
description: "When several firms bid for the same company, the one that wins is usually the one that got the valuation most wrong. I simulated it."
pubDate: "Jan 1 2027"
---

Five private equity firms bid for the same company. Each does its homework, each is right on average, and the highest bid wins.

The winner has probably just overpaid. Not because it was careless, but because of how it won.

## Oil got here first

In 1971, three petroleum engineers, Capen, Clapp and Campbell, tried to explain why oil companies had earned poor returns on offshore drilling leases they had won at auction.

Their answer was simple. Nobody knew how much oil was under the seabed, so every company estimated. Some guessed too low, some too high. The auction then handed the lease to whoever had guessed highest.

This is the **winner's curse**. Winning is information, and the information is bad: everyone else thought it was worth less.

## Common value and private value

Game theory separates two kinds of auction.

In a **private value** auction, the item is worth something different to each bidder, and each knows their own number. You know what a painting is worth to you.

In a **common value** auction, it is worth roughly the same to everyone, but nobody knows how much. That is an oil lease, and it is where the curse lives.

A company sale has both. A trade buyer may have genuine synergies, which are private. But rival private equity firms often plan similar things: similar debt, similar improvements, and a sale in about five years to the same pool of buyers. That makes the target closer to common value, so the curse should bite.

## The simulation

I gave a company a true value of 100. Each bidder gets an estimate that is right on average, with a typical error of 20%. Everyone bids what they honestly think it is worth. I ran 200,000 auctions for each row.

| Bidders | Average winning price | Winner overpays |
| ---: | ---: | ---: |
| 1 | 100 | 50% |
| 2 | 111 | 75% |
| 3 | 117 | 87% |
| 5 | 123 | 97% |
| 10 | 131 | Almost always |
| 20 | 137 | Almost always |

No bidder is biased. The average estimate is 100 in every row. The overpayment comes entirely from **selecting the highest one**.

It is the same mechanism that made [the best of 200 worthless strategies](/blog/best-of-200-worthless-strategies/) look brilliant. Take the maximum of several noisy numbers and you are mostly measuring noise.

## What it does to returns

Suppose the company grows in value by 10% a year for five years, and the deal carries 50 of debt. To keep it simple, the debt stays at 50 and its interest is paid from cash flow.

| Price paid | Equity in | Money multiple | Annual return |
| ---: | ---: | ---: | ---: |
| 100 | 50 | 2.2x | 17% |
| 111 | 61 | 1.8x | 13% |
| 123 | 73 | 1.5x | 9% |
| 131 | 81 | 1.4x | 6% |

It's the same company with the same growth. Paying the five-bidder price instead of the fair one cuts the annual return roughly in half. Leverage magnifies the mistake, because the whole overpayment comes out of equity.

## The equilibrium answer: shade your bid

A rational bidder should ask a different question. Not "what is this worth?" but "what is this worth, **given that I won**?"

To break even on average in my simulation, everyone would have to bid this share of their estimate:

| Bidders | Break-even bid |
| ---: | ---: |
| 2 | 90% |
| 5 | 81% |
| 10 | 76% |
| 20 | 73% |

This goes against instinct. More competition feels like a reason to bid **more**. In a common value auction, more rivals means that winning is worse news, so you should bid **less**.

A fixed safety margin doesn't solve it either. With a 15% margin, the winner overpaid 34% of the time against one rival, and 88% of the time in a field of ten.

## The uncomfortable part

Then I tried something else. Five bidders again, but only one is disciplined and bids 81% of its estimate. The other four bid in full.

The disciplined firm won just **3%** of auctions. And when it did win, it still lost about 10 on average.

It had the right formula for a world where everyone shades. Against four rivals who don't, the only way to win at 81% is for your estimate to be wildly wrong. Discipline cut the loss by half, but it couldn't make the auction worth winning.

That is what makes it a game and not just a statistics problem. The right bid depends on what the others are doing. If enough of them are reckless, the best move is to leave.

## Do real firms fall for it?

Experiments suggest inexperienced bidders do, repeatedly. Experienced ones do better, partly because they learn, and partly because the ones who don't go bankrupt.

Professionals also have defences. They hire advisers, compare notes on similar deals, and walk away often. Gorbenko and Malenko (2014) studied real takeover auctions and found that a typical target was worth more to trade buyers, but about 22% were worth more to financial bidders. Different targets suit different buyers, so these auctions aren't purely common value, and my model overstates the curse.

There is also pressure in the other direction. A fund has raised money that it is expected to spend. Losing every auction isn't free, and that is a reason to talk yourself into the higher number.

## Lessons for a trader

1. **Ask why you got filled.** A limit order that fills instantly may mean that someone knew more than you. Traders call it adverse selection, and it's the same idea.
2. **Count the other bidders.** The more people looking at the same obvious setup, the worse it is to be the one who pays most.
3. **Reduce the noise before you bid.** With an error of 10% instead of 20%, the overpayment in my model halves. Better research is worth more than bolder bidding.
4. **Avoid the auction.** It is no accident that buyers like deals with no competing bidders.

The winner's curse isn't about being wrong. Everyone in the auction is wrong by some amount. It is about a process that finds whoever is most wrong in the expensive direction, and congratulates them.

**Run it yourself:** [winners_curse.py](/code/winners_curse.py)

## Papers

- Capen, Clapp and Campbell (1971), Competitive Bidding in High-Risk Situations, *Journal of Petroleum Technology*
- Kagel and Levin, [Winner's Curse](https://www.asc.ohio-state.edu/kagel.4/Encyclopedia_SS.pdf)
- Gorbenko and Malenko (2014), [Strategic and Financial Bidders in Takeover Auctions](https://dspace.mit.edu/handle/1721.1/98906)

*This post is for education only and isn't financial advice.*
