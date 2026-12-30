# Polymarket suggestions

Updated: 2026-12-30 14:55 UTC

Paper only. No order was placed.

**1 pick below.** Each one lists the gates it had to pass and the reporting it rests on.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 71 multi-outcome sets.
- Markets: 2,087 open markets listed, 64 passed the hard filters (32 distinct events after collapsing 32 duplicate markets of the same event), 13 reached the full analysis.
- Companies: 10 watched companies, 10 stories, 10 new stories since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 59.3 minutes over the last 23 intervals, and the delay is priced at 60 minutes, the cron's interval (the floor skips any pass within 360 minutes of the last one). Across 11 markets it looked at, and 3,047 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 26 of 3,047 (0.9%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 40.9 hours of it here, 2 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 11

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 71 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-30 14:46 UTC
- Previous completed run: 2026-12-30 08:07 UTC (398 minutes before this one)
- Telegram: sent.
- Open markets listed: 2087
- Markets passing the hard filters: 64
- Market feed health: ok (2087 of 2087 markets well formed)
- Duplicate markets of the same event: 32
- Markets screened without a model call: 32
- Markets that reached the full analysis: 13
- Model calls spent: 59 (ceiling 560)
- Markets that reached the model: 13 (ceiling 110)
- Picks taken: 1
- Measurement funnel: 3 sides priced, 3 inside the 15-85 band, 3 at the 6-point gap, 3 at the 6-point edge, 3 recorded
- Distance from the price: the batch stage 27.3 points on average, the deep stage 39.0, over 5 markets that reached it
- Model provider: fallback-3 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 64/450, fallback-2 63/450, fallback-3 62/450, fallback-4 61/450, fallback-5 62/450

Markets passing the filters, by category: Geopolitics 11, Other 6, Crypto 5, Sports 5, Companies & Earnings 3, Politics & Elections 2 (Other 6 of 32, 19%)
Whole feed, by category: Other 776, Sports 555, Geopolitics 266, Crypto 183, Companies & Earnings 118, Politics & Elections 116, Economy & Fed 73 (Other 776 of 2087, 37%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 19
- No article could be read: 0
- Model had no view: 8
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 1
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 2
- Adversary defeated the thesis: 0
- Edge too small after fees: 0
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 0
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 1

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-30 07:59 UTC \(7 hours old\); no call made this run\.
- Batch estimates: 727 of 727 markets came back with a number in 30 batches \(largest 25, 298s of model time, 0 unanswered, 0 ids not asked for\)\.
- The estimate prompts carried no price this run: the model was asked blind, and the price was compared to the answer in code afterwards\.
- 4 markets where both readers agreed at least 15 points from the price\. Two readers who agree that far from the price are one model with one bias until the record says otherwise, not two confirmations\.

## Markets that reached the high tier

3 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [US x Cuba effective ceasefire continues through January 15, 2027?](https://polymarket.com/event/us-cuba-effective-ceasefire-continues-through) | NO | 31% | 96% | +64 | +64.5 | $4.67 | Reached the report |
| [Will Bitcoin reach $52,000 December 28-January 3?](https://polymarket.com/event/what-price-will-bitcoin-hit-december-28-january-3-2027) | NO | 78% | 85% | +7 | +6.8 | $1.56 | Stake below the market's minimum order |
| [Congress passes Cuba War Powers Resolution by January 31, 2027?](https://polymarket.com/event/congress-passes-cuba-war-powers-resolution-by) | NO | 33% | 85% | +52 | +51.8 | $3.88 | Blind estimate with no dated reason |

## Picks

Settled so far: 0 - this edge has never been settled, so it is unmeasured, not a track record. 2 picks still open. The measurement record: 3 sides at $5 each, 0 settled; 1 of them fitted the $20 bankroll.

Recommended: $4.67 of the $20 bankroll, in the order below. The amounts are shares of one bankroll, so they are not to be added to each other twice.

### Geopolitics

#### US x Cuba effective ceasefire continues through January 15, 2027?

- **Side:** NO at 0.310
- **Bot P(YES):** 0.04
- **Edge after fees:** +0.645 (+64.5 points)
- **Confidence:** high
- **Paper stake:** $4.67 of the $20 bankroll
- **Resolves:** 2027\-01\-16
- **Settles by:** no source is named in the market; the model read the rules as clear \(Decided by whether the US takes qualifying military action \(air or missile strike\), which occurred on Dec\. 28\.\)
- **Why:** Traders are misinterpreting or mis\-trading a market that has already resolved — the US already launched qualifying airstrikes on Dec 28\.
- **Positioning:** largest YES holder 18,309 shares (snappylobster3603); largest NO holder 29,869 shares (0xB886580698eDE4b18DE3E446b2D8Da8bCEdd81); largest trade in the last day: BUY Yes 18,309 shares at 0.679 ($12,441.19). Context only, not a signal.

**Sources used:**
- [A trader just placed a $11K bet on US\-Cuba effective ceasefire continuing through January 15, 2027 \- Quiver Quantitative](https://www.quiverquant.com/news/A+trader+just+placed+a+%2411K+bet+on+US-Cuba+effective+ceasefire+continuing+through+January+15%2C+2027) - Quiver Quantitative (2026\-12\-29); article read, partial
- [Polymarket Odds Today: Cuba Invasion, Hegseth, Giants\-Lions \- RG\.org](https://rg.org/news/prediction-markets/polymarket-daily-cuba-invasion-odds-havana-strike-hegseth-giants-lions-december-28-2026) - RG\.org (2026\-12\-28); article read

**Gates it passed:**
- Articles: 3 of 4 read (1 only partly: the page was over the size cap), 0 duplicate stories dropped
- Recency: newer than the market's last 0\.04 move \(2026\-12\-29 21:00 UTC\), and the price has moved only \+0\.010 since the story
- How it settles: no source is named in the market; the model read the rules as clear \(Decided by whether the US takes qualifying military action \(air or missile strike\), which occurred on Dec\. 28\.\)
- Two independent estimates: 0.04 and 0.05, spread 0.010 (limit 0.05)
- Base rate: Historically, peaceful relations between the U\.S\. and Cuba rarely see direct airstrikes, so a ceasefire normally persists\.
- Why the market is wrong: Traders are misinterpreting or mis\-trading a market that has already resolved — the US already launched qualifying airstrikes on Dec 28\.
- Adversarial pass: bull and bear cases with a risk view, one call (the same budget as a single objection)
  - For the thesis: The Associated Press reported that the United States launched airstrikes on Cuba's naval shipyard and a military facility in Havana on December 28, meeting the rule for an air strike that directly impacts Cuba\. (sources: 2)
  - Against it: The market in question asks about a ceasefire through January 15, 2027, and while an event occurred on December 28, the specific market rules and resolution mechanics may not have triggered an automatic No resolution for this specific contract\. (sources: 2)
- Risk view: survived. Confirmed airstrikes directly matching the criteria strongly support a No resolution\.

[Market page](https://polymarket.com/event/us-cuba-effective-ceasefire-continues-through)


## Companies and sectors

Checked 2026-12-30 14:55 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: Tesla restricted robotaxi owners from unauthorized resales and retained a buyback right, tightening control over its autonomous vehicle fleet\. (from story 1)
- **NEW** [Tesla bars robotaxi owners from reselling without its permission and can buy the cars back \- Quartz](https://news.google.com/rss/articles/CBMibkFVX3lxTFBqdXZRSlZYUWRjU2lHT1FTY01wN3F5Ti16MndoRGwxaXc1cmpoa0txMGUwWG50MS1DMXR0M29NOUYwRzdUV2xLd3NHbzJ0dUZKdXpOc2JKX3VnN2RFN25XaGQyenk1SDFNOFgzN19R?oc=5) - Quartz (2026\-12\-30); headline only

### Consumer hardware

**AAPL** Apple
- What it means: nothing material (no story cited)
- **NEW** [Apple shares technical analysis: Price holds above $341\.19 support with subdued volatility \- Traders Union](https://news.google.com/rss/articles/CBMikgFBVV95cUxQQjR3bGlVZlZLWEt0RnktYnVTSThhRGN4LTd0bzI5SVk3bEE0RTVBWmdYeUF1YlhVMERNYkdDWGRsVktwSUtiMklRT1Z1Nzk2aXZnNGdYRlV1cHdCdm1zYmV2b2JCeDVmY0lZZHlIU1k3OTdzSzNlUXE1dWtrb0NiZnlrQTZHbmdUcmxwd1FRcnZMUQ?oc=5) - Traders Union (2026\-12\-30); headline only

### Energy

**XOM** Exxon Mobil
- What it means: nothing material (no story cited)
- **NEW** [Exxon Mobil shares struggle below key resistance as upside momentum stalls: weekly analysis \- Traders Union](https://news.google.com/rss/articles/CBMijgFBVV95cUxNVmJhbHVFOVhqbV9sOU1nUXNmQURtMi1CUENJMnllX1pFLTRzejhrYlJnYzFaX1g2YUNqRHNOTDV2V0R2VnA3alkxa0J2S0J5SUtMS3dNQ3BQWXpwejZTbXpvVURoOUxGOWlCRmJfVnl1MEZEcmJvUkZUYXd2NjRteVNqRXBHc3ctc3dFajJn?oc=5) - Traders Union (2026\-12\-30); headline only
- **NEW** [Chevron Stayed in Venezuela When Exxon Walked Away\. History Shows How That Strategy Plays Out\. \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxOM2NWYUFZa05IQXB5MGN0M3djX0xtZm1lRy1wRnFHSEI1NHBwczRHMExnRkE5NG9fQ29xVHpseTlBcTRNTVdDVDhxY19xdGNQalNGMm1ab05sRUI3Q2tlbE55T1lKSDIwSTJGS2NaOTlEZWJTaG1sLUpGdjhIeVFySW9EYXZRelVYS2dXdmRQODl5Z3h4cTd4a0lR?oc=5) - Yahoo Finance (2026\-12\-30); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: The FBI is investigating a code theft incident involving the Gemini 4 AI model, presenting potential security and intellectual property risks\. (from story 1)
- **NEW** [Alphabet \(GOOGL\): FBI on Gemini 4 Code Theft; Stock $285\.55 \- FourWeekMBA](https://fourweekmba.com/alphabet-googl-fbi-gemini-4-code-theft-what-sec-rule-demands-next/) - FourWeekMBA (2026\-12\-30); headline only

**META** Meta
- What it means: Meta's AI chief apologized for derogatory remarks in a leaked recording, posing reputational challenges for the company's leadership\. (from story 1, story 2, story 3)
- **NEW** [Meta AI Chief Apologizes For Comments In Leaked Recording \- iHeart](https://www.iheart.com/content/2026-12-30-meta-ai-chief-apologizes-for-comments-in-leaked-recording/) - iHeart (2026\-12\-30); article read
- **NEW** [Could AI make human entrepreneurs obsolete? Meta AI chief seems to think so \- Baltimore Sun](https://www.baltimoresun.com/2026/12/30/could-ai-make-human-entrepreneurs-obsolete-meta-ai-chief-seems-to-think-so/) - Baltimore Sun (2026\-12\-30); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: nothing material (no story cited)
- **NEW** [Amazon is the only hyperscaler beating the Nasdaq\-100 in 2026 \- TradingView](https://news.google.com/rss/articles/CBMiwgFBVV95cUxNZ2dKLWFNQllkZDFhUE5NdDVMeHVWbmlkUS11a2tEcmlNM0FRaWN2ck5NT0dNRk9rRGc1NG5oR3dfYXlXSFRVRno0ZDRUR3JHY18xZE95Z2FCLVh3R1ZWYTVfRXI5MG1lVkFyV2tnMWdhb3haX3pTYXJBQVR6Z0QySDlCaktFZV9SeWxnTWhONFBCZlNqdmlsS1RXbzV5NXVMOXhuSjN5MWN5RTZ3Mi1tbG1FVHFWQVk2bTNXS3E4Smg1Zw?oc=5) - TradingView (2026\-12\-30); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: Google expects its custom AI chip production to match Nvidia's by 2027, intensifying future competition in the semiconductor market\. (from story 1)
- **NEW** [Google Now Expects to Build as Many AI Chips as Nvidia in 2027 \- 24/7 Wall St\.](https://247wallst.com/investing/2026/12/30/google-now-expects-to-build-as-many-ai-chips-as-nvidia-in-2027/) - 24/7 Wall St\. (2026\-12\-30); article read

Company watch: 10 companies, 10 stories, 10 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 709 model calls and 5871 seconds over 115 runs for 3 findings - 236.3 calls and 1957.1 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 24. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded at $5 a market whether or not his bankroll could size it. This is how the edge gets measured before anything can be placed, and none of it is a suggestion: his message and the page read the picks only.

3 entries: 3 open, 0 settled.
Of those entries, 1 could have been placed at the $20 bankroll (1 still open); the rest are measurement only.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 142
- Model had no view: 49
- Edge too thin to size a stake: 29
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 8
- Edge too small after fees: 6
- No reason given for the market being wrong: 5
- Adversary defeated the thesis: 3
- No article could be read: 1
- No news found: 1
- Spread too wide: 1
- Stake below the market's minimum order: 1
- Blind estimate with no dated reason: 1
- Picks made: 3

Not gates: the model provider could not answer 12. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The news search failed (rate limit or network); No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-30 14:55 UTC

Picks made: 3
Resolved: 0
Still open: 3
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

Nothing has resolved yet, so there is no score. That is not
evidence either way. Come back after a few weeks.

### Paper stake: base size

0 resolved suggestions so far, which is too few to size the paper stake on. It stays at the base until 8 have resolved.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.

### The baseline

The price on the same kind of market: 0.8501 Brier over 1 resolved market the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-29  YES Next Russia-Ukraine senior diplomatic meeting by December 31
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15,
