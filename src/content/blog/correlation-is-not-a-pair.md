---
title: "Correlation Is Not a Pair: The Trap in Pairs Trading"
description: "Two assets can be 90% correlated and still drift apart forever. Two unrelated ones can look like a perfect pair. I simulated both."
pubDate: "Jan 1 2027"
---

Pairs trading sounds simple. Find two assets that move together, wait for a gap, and bet that it closes.

The hard part is the phrase "move together". It has two meanings, and only one of them makes money.

## Two different questions

**Correlation** asks: when one goes up today, does the other tend to go up today?

**Cointegration** asks: if the two drift apart, does something pull them back?

A pairs trade is a bet on the second. Most people check the first.

The classic picture is a drunk walking a dog. Each wanders unpredictably, but the lead limits the distance between them. That is cointegration. Two strangers leaving the same pub may head in the same direction for a while, but there is no lead.

## Trap one: highly correlated, never comes back

I simulated pairs whose daily returns had a correlation of **0.90**. That looks like an excellent pair. Both assets shared a common driver, and each had a small independent part of its own.

After 500 trading days, the typical gap between them was 8.5%, and nothing in the model ever pulled it back. The small daily differences simply added up.

If you short the gap at 4%, it can go to 8%. And it looks like a better trade the more it moves against you.

## Trap two: unrelated, looks perfect

Then I generated 2,000 pairs of completely independent random walks. They shared nothing.

- **17%** had price correlations stronger than 0.7, positive or negative.
- **40%** were stronger than 0.5.
- On daily **returns**, the strongest correlation in all 2,000 pairs was 0.17.

This is **spurious correlation**, and it is a known property of series that wander. Two trending lines on a chart look related whether or not they are. Correlation has to be measured on returns, never on price levels.

## Trap three: the right test, used too often

The Engle-Granger test checks for cointegration properly. On my unrelated pairs, it raised a false alarm 5.1% of the time, almost exactly what a 5% threshold promises.

That sounds fine until you scan for pairs. One hundred stocks make **4,950** possible pairs. At a 5% error rate, you would expect roughly 250 to pass even if no real relationships existed.

Rank those by how good they look, and you are choosing the best of the false positives. It is the same problem as [testing 200 worthless strategies](/blog/best-of-200-worthless-strategies/).

## How I'd choose a pair

1. **Start with a reason.** Two share classes of one company, or gold and a gold miner. Name the lead before looking for the dog.
2. **Test a short list.** Ten pairs with a reason beat 4,950 without one.
3. **Measure the half-life.** How long does a gap take to halve? If it takes 200 days and you plan to hold for 10, the relationship may be real and still useless to you.
4. **Decide what proves you wrong.** The biggest losses come from pairs that were real and then stopped, because of a takeover, a new regulation or a change in business. A time stop matters as much as a price stop.

Even done well, this is a crowded trade. Gatev, Goetzmann and Rouwenhorst found returns of up to 11% a year in older data, and Do and Faff later confirmed that the profits had been shrinking.

The chart shows you two lines that moved together. It can't show you whether there was ever a lead.

**Run it yourself:** [false_pairs.py](/code/false_pairs.py)

## Papers

- Engle and Granger (1987), Co-integration and Error Correction, *Econometrica*
- Gatev, Goetzmann and Rouwenhorst (2006), [Pairs Trading](https://nber.org/papers/w7032)
- Do and Faff (2010), [Does Simple Pairs Trading Still Work?](https://econpapers.repec.org/RePEc:taf:ufajxx:v:66:y:2010:i:4:p:83-95)

*This post is for education only and isn't financial advice.*
