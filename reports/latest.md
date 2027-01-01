# Polymarket suggestions

Updated: 2027-01-01 00:54 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 55 multi-outcome sets.
- Markets: 2,093 open markets listed, 68 passed the hard filters (30 distinct events after collapsing 38 duplicate markets of the same event), 13 reached the full analysis.
- Companies: 10 watched companies, 22 stories, unchanged since the last check.
- Closest call: Israel x Iran ceasefire continues through January 2, 2027? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 57.4 minutes over the last 23 intervals, but the floor skips any pass within 720 minutes of the last one, so the delay is priced at 720 minutes. Across 12 markets it looked at, and 1,740 720-minute windows in their price paths, the YES price moved a median of 1.0 points in 720 minutes, and moved at least the 6 points it needs as a minimum edge in 136 of 1,740 (7.8%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 74.9 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 55 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 00:46 UTC
- Previous completed run: 2026-12-31 23:35 UTC (71 minutes before this one)
- Telegram: sent.
- Open markets listed: 2093
- Markets passing the hard filters: 68
- Market feed health: ok (2092 of 2093 markets well formed)
- Duplicate markets of the same event: 38
- Markets screened without a model call: 30
- Markets that reached the full analysis: 13
- Resolution windows: 1 market within 48 hours of resolution; 1 of them reached the deep analysis
- Model calls spent: 57 (ceiling 890)
- Markets that reached the model: 13 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 9 sides priced, 9 inside the 15-85 band, 6 at the 6-point gap, 6 at the 6-point edge, 1 recorded
- Distance from the price: the batch stage 19.2 points on average, the deep stage 16.9, over 9 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 19 markets, 17.4 points on average; Geopolitics 13 markets, 30.5 points on average; Other 7 markets, 20.6 points on average; Crypto 4 markets, 24.2 points on average; Companies & Earnings 2 markets, 14.0 points on average
- Estimate stability since the last pass: batch 586 markets, median 5.0 points (worst 65.0); deep 4 markets, median 1.0 points (worst 4.0)
- Deep stage distance from the price: blind median 11.5 points over 9 markets; after the evidence audit 11.5 points. Measured on fallback-3, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered, plus the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 248 rows over 41 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 1 market, 1 row.
- Too few to read: 1 market scored, 30 needed before a score means anything.
- Deep prompt fingerprint: aa09e24bf9f3
- Model provider: fallback-3 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 12/450, fallback-2 11/450, fallback-3 12/450, fallback-4 11/450, fallback-5 11/450

Markets passing the filters, by category: Geopolitics 12, Sports 9, Other 4, Crypto 4, Companies & Earnings 1 (Other 4 of 30, 13%)
Whole feed, by category: Other 701, Sports 651, Geopolitics 259, Crypto 191, Companies & Earnings 144, Politics & Elections 94, Economy & Fed 53 (Other 701 of 2093, 33%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 16
- Spread too wide: 1
- No order book: 0
- Order book could not be read: 0
- No article could be read: 0
- Model had no view: 2
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 2
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved 25 points or more since the last pass: 0
- Two estimates disagreed: 0
- The two framings did not both clear the bar on the same side: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 1
- Edge too small after fees: 0
- Book could not fill the stake: 0
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 5
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 3

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-31 12:45 UTC \(12 hours old\); no call made this run\.
- Batch estimates: 661 of 661 markets came back with a number in 27 batches \(largest 25, 254s of model time, 0 unanswered, 0 ids not asked for\)\.
- The estimate prompts carried no price this run: the model was asked blind, and the price was compared to the answer in code afterwards\.
- 1 market where both readers agreed at least 15 points from the price\. Two readers who agree that far from the price are one model with one bias until the record says otherwise, not two confirmations\.

## Closest call this run

Israel x Iran ceasefire continues through January 2, 2027? (Geopolitics) stopped here: adversary defeated the thesis. That is the furthest any market got this run.

## Markets that reached the high tier

4 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Hull City AFC win on 2027-01-02?](https://polymarket.com/market/epl-sun-hul-2027-01-02-hul) | YES | 23% | 32% | +8 | +7.6 | $0.50 | Edge too thin to size a stake |
| [Will Chicago Bears win the 2026 NFC North?](https://polymarket.com/market/will-chicago-bears-win-the-2026-nfc-north) | NO | 31% | 52% | +22 | +20.4 | $1.50 | Stake below the market's minimum order |
| [Will SS Lazio win on 2027-01-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-laz) | NO | 51% | 62% | +11 | +9.8 | $1.02 | Stake below the market's minimum order |
| [U.S. anti-cartel operation in Mexico by January 31, 2027?](https://polymarket.com/market/uptspt-anti-cartel-operation-in-mexico-by-january-31-2027) | YES | 23% | 35% | +12 | +12.0 | $0.78 | Edge too thin to size a stake |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2026-12-31 23:34 UTC, 79 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-31 23:34 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: nothing material (no story cited)
- **NEW** [SpaceXSI opens Grok 5 beta, claiming top results on SpaceX and Tesla engineering tests \- SiliconANGLE](https://news.google.com/rss/articles/CBMivwFBVV95cUxNOFo2V2Y1OGRmMGlNcXVBalMzOGxxNUJGWnJzcmdSbmZPY0xUX3Exekh3U2JKd2E3Mk9BaElSWFAyWjZWVHJZN2llR0l1Ql9LeFVYb1Y3NTNJVVZtWnNMX0paR1l4dDRQRkFKSk9HbU12eVRMdDlfR0NZUHRsNEIzRW5TMG1TQUgxNy1yT19NeXhCWjJNNlp6cnVVRXAxdUNBRU42M2RvS3JmMzNOMjlkRmRlMUJBQXg3RS15U2JoQQ?oc=5) - SiliconANGLE (2026\-12\-31); headline only
- **NEW** [Cathie Wood's ARK sells 8,682 Tesla shares in second sale this week \- PrimeXBT](https://news.google.com/rss/articles/CBMilgFBVV95cUxQWUVzdGhhRFB2a0lwOEpydEtxZG94U0dueFpGdE5vWmFsdUhBM2RZUHJFRHBmZS1mMkV2cDRJdnlPNGdoUTlHTDhqbG9nMXFJZHMtcjg0THM2Mk9VdV9rQlAtUklHZU9RbTdjTUg2a0xXenlFa1RURDFkRjNGaGZ6cU1fV2U0ZG40M1hfeV9uX00tS1ItOHc?oc=5) - PrimeXBT (2026\-12\-31); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: The bank filed regulatory paperwork offering structured notes linked to major market indexes\. (from story 1, story 2, story 3)
- **NEW** [JP Morgan Chase & \(JPM\): Structured note tied to S&P 500 with 75% barrier, due 2032 \- Quantisnow](https://news.google.com/rss/articles/CBMihgFBVV95cUxOTXlab2g1SEdZdEpXa2RsQkRsMko2aGlJRmdGZC1GRnJBQkF5b214VWdBZnVFNVBpR2dQYU9ibl9HclFfcFozMHVkSWZ4SmlOUW5MMGZaR3NtMGx5eXFlN3hSbUxfU1Bnanp2QjJtckZtZ0hxLU5xNjJfZ05kOUtkdEE5RV81UQ?oc=5) - Quantisnow (2026\-12\-31); headline only
- **NEW** [JPM: SEC Form FWP filed by JP Morgan Chase & Co\. \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxONnp1YVBHUmhjMmlscmpiR283RjNSWmk5cW84MjNpVnF5dHF0Y2dycjF4b3poM01aVVVVQVcwVWxJaVh6ODBnYXVGd0dzX1FJb1NFNGF3d1JTeU5Yam1uV21RTFVka19jQW1wOXItcWxpaTFjQjFUOEJ2cTl4Tm1QUnFCeEhBbnpqcG1J?oc=5) - Quantisnow (2026\-12\-31); headline only

### Consumer hardware

**AAPL** Apple
- What it means: The stock closed the year up 24%, marking a four\-year positive annual streak\. (from story 1, story 2)
- **NEW** [Apple stock closes 2026 up 24%, beats Magnificent Seven peers \- news\.lavx\.hu](https://news.lavx.hu/article/apple-stock-closes-2026-up-24-beats-magnificent-seven-peers) - news\.lavx\.hu (2026\-12\-31); article read
- **NEW** [Apple stock closes 2026 up 24%, continues longest positive streak since 2014 \- 9to5Mac](https://news.google.com/rss/articles/CBMiqgFBVV95cUxQazRacE02VU02XzRPekx5U2V4SWpUV2wxZGR0Ukh5RFpzTDdnNHdhaFBrVTVQaFZ0ZDZqZGRibFBqN1VOOWE1TG5YdmZ2bXd3c1paU1NLbFJ2aWcxMWJnb0FXU3V3NGJHZjloc0pQM3BJeXh3LUNNNmJVRk42Wk90VUV2WkZEemEzV1pReXUwYjB0cHQtQWk3YUxPZmROVmJnZHJfaG5wUVlrQQ?oc=5) - 9to5Mac (2026\-12\-31); headline only

### Energy

**XOM** Exxon Mobil
- What it means: The company planned a move of its incorporation to Texas, while regional conflict weighed on profits\. (from story 2, story 3)
- **NEW** [Why the Market Dipped But Exxon Mobil Holdings \(XOM\) Gained Today \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxNaDVUelFiZnMxRXFsN3NwVWZkWlVnSEdLeDN2bEQ5dEswZzFpNWZPRGNVcW1QR2xvLUR5YkZldkhrRTR2dVZNWGN2bEpuVmM5VlRQeDZqMThndWNDMC1ZMWFnZFNneEk1X1lBR19HRjlROWpVMjR6LWZ1VW5QaUliOFE0ZDJoRkZrdERlZzJkZFhGdmtnM3VVQVlB?oc=5) - Yahoo Finance (2026\-12\-31); headline only
- [Exxon Looks to Ditch New Jersey Incorporation for Texas Homecoming \- EnergyNow\.com](https://news.google.com/rss/articles/CBMingFBVV95cUxPeEhYRE5hV0NUcG94WE5zaWZoU011OUpqNEI5TWFlM2gyVWpBSzdKMzdUOXBhcnFUbXFiR1Z0aVg1dTI2U0tuRy1TaGJqSENTdDJyd2NRMUQzeXVkMGxsSXdQdlpTTG5oVUUtZlVYSnJuZDJIZDRTTXN6YXRldk9fbGZWMWFpalhneUJHWnRQTWhWdW5wYk9fSm1mcjhUUQ?oc=5) - EnergyNow\.com (2026\-12\-31); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: The company offered discounts on Zepbound and raised its quarterly dividend by 15%\. (from story 1, story 2)
- **NEW** [Healthcare Stocks Slip As Eli Lilly Offers Zepbound Discount \- Finimize](https://news.google.com/rss/articles/CBMikwFBVV95cUxPdWhvWmN5OXlhM29XWjJuc2NldC1YcGJRM2RwdEo0NmRPNlg5ZnNuX2x4bDF4ZUotRmVrbGNIQjB4NFVLcTlhNzlQeEFyNlp4RURZNnpkcFlpVXJIQkU0Wm5IdW8wNzhMTW5LWVp6MWVYOGJOZ0pIdDBuRmVTWmN6Si1tc0VTSUxxM0dvcUJYUmNVYUU?oc=5) - Finimize (2026\-12\-31); headline only
- [Eli Lilly and Abbott raise quarterly dividends by 15% and just over 6%, respectively\. \- Pluang](https://news.google.com/rss/articles/CBMieEFVX3lxTE1nYUM1ZHBsT3ZRTTJjVG9rT2VDMmZmWDJVQ212QUZuSVczRFE5MzRoS3pMTTl3Y0V2elN2cTJQc1R1NEVKdm80aks4N3FwWXhLTEZrbWl4N3Q4dGhJU3FuR3N4dDBmT2IzWkUzYzE5cmtKb2ZMQk9WMg?oc=5) - Pluang (2026\-12\-31); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: nothing material (no story cited)
- **NEW** [An article says Amazon, Alphabet and Nvidia sha\.\.\. \- Pluang](https://pluang.com/en/news-feed/tiga-raksasa-teknologi-untuk-dibeli-dan-disimpan-20-tahun) - Pluang (2026\-12\-31); headline only
- **NEW** [Alphabet Director Frances Arnold Proposes Selling 82 Shares \| GOOG SEC Filing \- Form 144 \- StockTitan](https://news.google.com/rss/articles/CBMikwFBVV95cUxPb1RrYVJfWVI2RjAxSW5SbXVkNGd1WkdZUzhaMzM4ZFNpVjNqemlwU1dFYWZUeEVWdXY0T29pNElPX1FfMkIwWlVwMXcyb2ZERlB4RFNSUDFGWC1GTlpSN2JqSkpBQzZscEEzaC1qdGxxYTg0NURBN3MybWVDNVc1YkhhbHdDYkRqcHJmWVlDdWNHaWs?oc=5) - StockTitan (2026\-12\-31); headline only

**META** Meta
- What it means: Meta resolved a long\-running legal dispute with Texas for $150 million and advanced its AI tools\. (from story 1, story 3)
- [Meta Pushes Muse Out Front as Promise of AI’s Next Big Thing \- Bloomberg](https://news.google.com/rss/articles/CBMipgFBVV95cUxNcWFaclh5emdWa3A0eFZxcVBqQU1KM2JOeHYzWFhsaThETjVXS2JPZHNHOXp0YkEya1hRcW1PZzFLS2tzcVZndGxQMUlBZUo1c0xSLXlwUlkzeE13MlhMV0xYRFBpa0RPVTBBZmh1dV93emZGV0R0eUZTUVVkbHpkbS1ka0x4NHgxNTVLTU1xSnFURnNJdVMyNGtCRW1pS3MtWE1ZR2ZB?oc=5) - Bloomberg (2026\-12\-31); headline only
- **NEW** [Dow Jones Futures: Stock Market Breaks Key Levels; Meta, SpaceX, Amazon, Tesla Near Buy Points To Start 2027 \- Investor's Business Daily](https://news.google.com/rss/articles/CBMiuAFBVV95cUxOZHdnRHEta1lkU1J3NWZRcTRiT1lpSGphcGtxQ3VrNkFKYm12WGhGbHFzQWVoVkU2Q0lFeS01TThES1VrdXJlVlgyeTd0Y01CZTJia3lFaUI5ZzNYVTdZLTd5anBwTHBRaVNWNEtfaWF2RFlOTF9jSkVEMlM4b0QzZXhlY1pIOE5qaE5MY0tzeG1lVkFuc0xWeFMtQzhpd1lEVE0tczdVUWFmTl9ueHRmYU1DazFnc21P?oc=5) - Investor's Business Daily (2026\-12\-31); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: nothing material (no story cited)
- **NEW** [Billionaire Chase Coleman's Fund Cut Its Stake in One Amazon Rival by 43% and Increased Another by Nearly 60% \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMi5AFBVV95cUxPd212QUtoa0dQemRFUXVQYmRKVjRVM3ZodV95N2hYZ0NZLURROFlEeThqUUJvbFB2WXhDUHFxdmxQci1oMDd2ejhHUXNwMnFyYzM3Rm9ROFUtWXVMTU9WREZVeFVMbndMMHBRR1JUWmNUNmhhQUE5eUNFZU5WbklPdjF6R3JyZTRCaXJXazBlaUpYQkNXLWZSdDRJbHZFLVpDMnBWWDR4N1d6bXpjZTFzWkJJdkxxNDMyLXU2bUNRT3ltY0xackx5X2lVZmRZYTRkRjhNQjZXdEZxVE9TaWJRQkVvYy0?oc=5) - 24/7 Wall St\. (2026\-12\-31); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: Regulatory chip probe fallout weighed on the shares as the year closed\. (from story 1)
- **NEW** [Nvidia shares close 2026 lower as chip probe fallout and Fed minutes weigh \- PrimeXBT](https://primexbt.com/news/nvidia-shares-close-2026-lower-as-chip-probe-fallout-and-fed-minutes-weigh) - PrimeXBT (2026\-12\-31); article read
- **NEW** [Prediction: Nvidia Stock Will Trade at This Price by the End of 2027 \- Nasdaq](https://www.nasdaq.com/articles/prediction-nvidia-stock-will-trade-price-end-2027) - Nasdaq (2026\-12\-31); headline only

### Software

**MSFT** Microsoft
- What it means: nothing material (no story cited)
- **NEW** [Microsoft \(MSFT\) Declines More Than Market: Some Information for Investors \- Yahoo Finance](https://news.google.com/rss/articles/CBMirwFBVV95cUxQU3RYWWVNWUN1cFoxMk85dm9qSG9jdVBZbUp5dm9HaTlqdzE1Ml9kaEw1ekZ3UzJtUTRnMlkyYnMzOS1yR19mOUJfR0ZvQ01MeGl3MTRUVktaSm45dkVRd2Vad0ZpeU42MU9zSEJNVnFiYTN0WjlZUE1PR3RZdHAxa3ZXaUNBdDJJSUFTR3NmTmhKbmlXWXRkTTJjaHY5RjVYVWlQSzdvcTZqTl8xc2Vz?oc=5) - Yahoo Finance (2026\-12\-31); headline only

Company watch: 10 companies, 22 stories, cached from the last check, 0 model calls.

## Experiments

No suggestion and no dropped candidate has resolved yet, so no variant can be scored. The measurement record has scored 1 market, reported under its own heading below; this ledger replays suggestions and dropped candidates, not that record. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 1546 model calls and 12067 seconds over 130 runs for 3 findings - 515.3 calls and 4022.3 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 53. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded at $5 a market whether or not his bankroll could size it. This is how the edge gets measured before anything can be placed, and none of it is a suggestion: his message and the page read the picks only.

21 entries: 20 open, 1 settled. Right 1 of 1 (100%), Brier 0.0225 against the price's 0.0992, paper P&L $+2.35 at $5 a market.
- 2 markets where the bot changed sides since it was recorded. Each is still one measurement, and the entry keeps the side and probability it held before.
Of those entries, 3 could have been placed at the $20 bankroll (3 still open); the rest are measurement only.

By tier: medium 1/1 ($+2.35)

By category: Geopolitics 1/1 ($+2.35)

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 280
- Model had no view: 111
- Edge too thin to size a stake: 67
- The news search failed (rate limit or network): 58
- No reason given for the market being wrong: 25
- Stake below the market's minimum order: 25
- Adversary defeated the thesis: 12
- Book could not fill the stake: 10
- No article could be read: 9
- Blind estimate with no dated reason: 9
- Too far from the market to recommend: 9
- Question date contradicts the resolution date: 8
- Edge too small after fees: 6
- Spread too wide: 4
- No news found: 1
- Picks made: 3

Not gates: the model provider could not answer 15. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; The two framings did not both clear the bar on the same side; The three samples spread more than 10 points; Model confidence too low; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 00:54 UTC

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

The price on the same kind of market: 0.2157 Brier over 4 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-29  YES Next Russia-Ukraine senior diplomatic meeting by December 31
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15,
