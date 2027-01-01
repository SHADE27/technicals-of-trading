---
title: "The Winner's Curse, and Three Other Games Private Equity Plays"
description: "Why the winning bidder overpays, why rivals team up, why fund managers like risk, and why honesty can be the selfish choice. Game theory, with simulations."
pubDate: "Jan 1 2027"
---

Five private equity firms bid for the same company. Each does its homework, each is right on average, and the highest bid wins.

The winner has probably just overpaid. Not because it was careless, but because of how it won.

That is the first of four games in this post. Each one is simple enough to simulate, and together they explain a lot of how private equity behaves.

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

The auction is only the first game. Three more decide how a deal gets done.

## Game two: team up or compete?

If rivals push the price up, one answer is to stop being rivals. In a **club deal**, several private equity firms buy a company together.

There is an innocent reason to do it. Each firm has its own noisy estimate, and averaging them cancels some of the noise. There is a less innocent one too: fewer bidders means a lower price.

I separated the two, using the same company worth 100 and six interested firms.

| Auction | Average price |
| --- | ---: |
| Six firms bidding alone | 125 |
| Only two of them bid | 111 |
| Two clubs of three, sharing their work | 107 |

Going from six bidders to two clubs takes about 19 off the price. Roughly 14 of that comes from having fewer bidders, and only about 5 from better information. In this model, most of the benefit is paid for by the seller.

The evidence on real deals is split. Officer, Ozbas and Sensoy (2010) found that shareholders received about 10% less of the company's pre-bid value in club deals. Boone and Mulherin (2011) found no harm to competition or to returns. Separately, seven firms paid $590.5 million to settle a US class action over claims that they had held prices down in deals of this kind. The case ended before a trial, so the claims were never tested in court.

An agreement not to compete is also fragile. It's a **prisoner's dilemma**. All the firms do better if everyone holds back, but each one does better still by quietly outbidding the others on a deal it really wants. In a single auction, such a pact should collapse. It can only last if the same firms expect to meet again, which brings in the fourth game. First, there is a conflict inside the fund itself.

## Game three: the manager and the investors

Private equity firms mostly invest other people's money. Investors put in nearly all the capital, and the manager typically takes around 20% of the profits, known as **carried interest**.

That looks like it aligns everyone. It doesn't quite, because the manager shares the gains and not the losses. Carried interest behaves like a **call option** on the fund, and options are worth more when the outcome is more uncertain.

I simulated three funds. Each invests 100 for five years, and the manager gets 20% of anything above an 8% annual hurdle. The figures are averages, and the last column is how often the fund loses money.

| Fund | Value | Manager | Investors | Loses |
| --- | ---: | ---: | ---: | ---: |
| Steady | 160 | 3.6 | 156.5 | 1% |
| Risky, same average | 160 | 7.4 | 153.0 | 21% |
| Risky, worse average | 146 | 5.8 | 140.0 | 27% |

Look at the first and last rows. The risky fund is worse on average and far more likely to lose money. The manager still earns about 60% more from it.

This is a **principal-agent problem**. The investors can't see every decision, so the contract has to do the work, and a contract that only rewards success also rewards gambling.

It is softened in practice. Managers usually invest their own money alongside, and investors can negotiate terms. Metrick and Yasuda (2010) also found that about two-thirds of expected manager revenue came from fixed fees that don't depend on performance. That reduces the urge to gamble, but it creates a different one: to raise the largest fund possible.

## Game four: reputation

So what stops a firm from squeezing its lenders, or a manager from gambling with a fund? Mostly, the next deal.

Take a simple version. Treating a lender fairly earns a firm 1 per deal. Exploiting them earns 3, once. After that, lenders charge more, and every later deal earns only 0.2.

| Chance of another deal | Always honest | Cheat now |
| ---: | ---: | ---: |
| 50% | 2.0 | 3.2 |
| 60% | 2.5 | 3.3 |
| 70% | 3.3 | 3.5 |
| 80% | 5.0 | 3.8 |
| 90% | 10.0 | 4.8 |

Cheating pays until the chance of another deal passes about **71%**. Above that, honesty is the selfish choice.

This is the **repeated game**, and it explains behaviour that looks like good manners. Nobody has to be trustworthy. They only have to expect to need each other again.

Real loans fit the pattern. Demiroglu and James (2010) found that more reputable private equity groups pay narrower loan spreads and get longer maturities. Ivashina and Kovner (2011) found that stronger relationships with banks come with cheaper loans. A good reputation is worth real money.

It also shows where to worry. The logic fails when the future disappears. A manager who can't raise another fund is playing their last round, and has the least reason to behave and the most reason to gamble. Games three and four meet at exactly the wrong moment.

## Lessons for a trader

1. **Ask why you got filled.** A limit order that fills instantly may mean that someone knew more than you. Traders call it adverse selection, and it's the same idea.
2. **Count the other bidders.** The more people looking at the same obvious setup, the worse it is to be the one who pays most.
3. **Reduce the noise before you bid.** With an error of 10% instead of 20%, the overpayment in my model halves. Better research is worth more than bolder bidding.
4. **Avoid the auction.** It is no accident that buyers like deals with no competing bidders.
5. **Ask how someone is paid.** Anyone who shares your gains but not your losses will like risk more than you do. That includes whoever is selling you a signal.

None of these games needs anyone to be foolish or dishonest. Sensible people, each doing what is best for them, still overpay, collude, gamble and behave well, depending on the rules. So before judging the players, look at the game.

**Run it yourself:** [winners_curse.py](/code/winners_curse.py) for the auction, [pe_games.py](/code/pe_games.py) for the other three

## Papers

- Capen, Clapp and Campbell (1971), Competitive Bidding in High-Risk Situations, *Journal of Petroleum Technology*
- Kagel and Levin, [Winner's Curse](https://www.asc.ohio-state.edu/kagel.4/Encyclopedia_SS.pdf)
- Gorbenko and Malenko (2014), [Strategic and Financial Bidders in Takeover Auctions](https://dspace.mit.edu/handle/1721.1/98906)
- Officer, Ozbas and Sensoy (2010), [Club Deals in Leveraged Buyouts](https://econpapers.repec.org/RePEc:eee:jfinec:v:98:y:2010:i:2:p:214-240)
- Boone and Mulherin (2011), [Do Private Equity Consortiums Facilitate Collusion in Takeover Bidding?](https://ideas.repec.org/a/eee/corfin/v17y2011i5p1475-1495.html)
- [Dahl v. Bain Capital Partners](https://www.rgrdlaw.com/cases-private-equity-antitrust-class-action.html), case summary from the plaintiffs' lawyers
- Metrick and Yasuda (2010), [The Economics of Private Equity Funds](https://econpapers.repec.org/RePEc:oup:rfinst:v:23:y:2010:i:6:p:2303-2341)
- Demiroglu and James (2010), [The Role of Private Equity Group Reputation in LBO Financing](https://econpapers.repec.org/RePEc:eee:jfinec:v:96:y:2010:i:2:p:306-330)
- Ivashina and Kovner (2011), [The Private Equity Advantage](https://econpapers.repec.org/RePEc:oup:rfinst:v:24:y:2011:i:7:p:2462-2498)

*This post is for education only and isn't financial advice.*
