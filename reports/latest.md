# Polymarket suggestions

Updated: 2027-01-01 21:52 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 14 two-sided pairs and 76 multi-outcome sets.
- Markets: 2,064 open markets listed, 228 passed the hard filters (112 distinct events after collapsing 116 duplicate markets of the same event), 14 reached the full analysis.
- Companies: 10 watched companies, 21 stories, unchanged since the last check.
- Closest call: Miguel Díaz\-Canel out as leader of Cuba by March 31, 2027? (stopped because the edge was too small after fees).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 58.5 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 60 minutes. Across 12 markets it looked at, and 3,063 hour-long windows in their price paths, the YES price moved a median of 0.5 points in an hour, and moved at least the 6 points it needs as a minimum edge in 101 of 3,063 (3.3%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 16.6 to 77.7 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12
- Price paths with a hole in them: 1 of 12 (largest 18.3h) - a stop could have fired inside one

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 14 two-sided pairs and 76 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 21:29 UTC
- Previous completed run: 2027-01-01 20:50 UTC (39 minutes before this one)
- Telegram: sent.
- Open markets listed: 2064
- Markets passing the hard filters: 228
- Market feed health: 2063 of 2064 markets well formed, and nothing recorded a problem: the count is what the record shows.
- Duplicate markets of the same event: 116
- Markets selected for the deep analysis: 34
- Markets that reached the deep analysis: 14
- Resolution windows: 12 markets within 48 hours of resolution; 4 of them reached the deep analysis (12 were added to the pool to get there)
- Model calls spent: 42 (ceiling 890)
- Markets the deep stage analysed: 12 (ceiling 110)
- Dated news against a dated reason: 12 deep rows had dated news, 2 of them named a dated event; 0 had none, 0 of them named one anyway.
- Picks taken: 0
- Measurement funnel: 4 sides priced, 4 inside the 15-85 band, 2 at the 6-point gap, 2 at the 6-point edge, 2 recorded
- Distance from the price: the batch stage 17.0 points on average over 4 markets, the deep stage 8.4 over 4 markets of the 12 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 100 markets, 13.9 points on average; Other 66 markets, 19.3 points on average; Geopolitics 29 markets, 21.1 points on average; Crypto 20 markets, 31.8 points on average; Politics & Elections 13 markets, 18.2 points on average; Companies & Earnings 11 markets, 16.7 points on average; Economy & Fed 5 markets, 26.7 points on average
- Estimate stability since the last pass: batch 145 markets, median 5.2 points (worst 77.6); deep 1 market, median 13.3 points (worst 13.3)
- Deep stage distance from the price: 7.0 points median over 4 markets with the price in the prompt; after the evidence audit 8.4 points, and 0% of them more than 25 points away. Measured on fallback-5, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 1329 rows, mean distance 21.0 points before the correction and 17.7 after, 79% clearing the 6-point bar before and 83% after; the fitted correction is estimate = 0.155 + 0.482 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 324 rows, mean distance 11.6 points before the correction and 11.0 after, 54% clearing the 6-point bar before and 62% after; the fitted correction is estimate = 0.073 + 0.770 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 1336 rows over 214 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: a0c2d5bd76f6
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 454/450, fallback-2 454/450, fallback-3 454/450, fallback-4 451/450, fallback-5 475/450

Markets passing the filters, by category: Other 40, Geopolitics 29, Politics & Elections 14, Sports 13, Companies & Earnings 8, Crypto 6, Economy & Fed 2 (Other 40 of 112, 36%)
Whole feed, by category: Other 732, Sports 570, Geopolitics 222, Politics & Elections 197, Crypto 165, Companies & Earnings 122, Economy & Fed 56 (Other 732 of 2064, 35%)

Where the others went:
- Rules could not settle the question: 2
- No usable news: 3
- News search failed: 0
- News already priced in: 12
- Spread too wide: 3
- No order book: 0
- Order book could not be read: 0
- No article could be read: 2
- Model had no view: 7
- Model answer unusable: 0
- Model confidence too low: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- No dated news to judge it on: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- The three samples spread past the bar, so the pick was dropped: 2
- Two estimates disagreed: 0
- The two framings disagreed on the side: 1
- The second framing agreed but came in under the bar: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 2
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

Not gates: model provider could not answer 1. Those markets were not judged, so they are not filters.

116 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 3 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary refused every call, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2027\-01\-01 13:51 UTC \(8 hours old\); no call made this run\.
- Batch estimates: 157 of 225 markets came back with a number in 9 batches \(largest 25, 702s of model time, 50 unanswered, 0 ids not asked for, 18 no view\)\. Batches that failed: 2 \(the answer was cut off before the array closed\)\.
- This pass ran 39 minutes after the last one, inside the 720\-minute floor, because 12 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 10 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.

## Closest call this run

Miguel Díaz\-Canel out as leader of Cuba by March 31, 2027? (Geopolitics) stopped here: edge too small after fees.

## Markets that reached the high tier

1 market reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Ethereum dip to $1,500 December 28\-January 3?](https://polymarket.com/market/will-ethereum-dip-to-1500-december-28-january-3-2027) | NO | 64% | 66% | +2 | +1.9 | +56% | Edge too small after fees |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-01 20:50 UTC, 62 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2027-01-01 20:50 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla Shares Edge Higher as Investors Assess Sector Outlook for 2027 \- 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTE5qakJscDQwWFBqM1R6T2dtak05NjdsOHlWbjZsQVN2cDZaTDkzMno1bHZQYkU2bV9XWEZLNXZsd1Bnckc1a05zYzlBZE1IYWVPUnZ3SV93SEpwU3RwTjVqRjdR?oc=5) - 재경일보 (2027\-01\-01); headline only
- **NEW** [Tesla may post first annual delivery growth since 2023, estimates show \- PrimeXBT](https://news.google.com/rss/articles/CBMimwFBVV95cUxPSmo0WFdtYkxoSHpraUNQMk5weF9KazdKOEJpVHQxcXB3NmJYTzFOVWY1a2ZSRFlMZUZUWUNGZXFEMGdsRzBhY085bmVQQWF6MGMyRG1wbFZKcWx5X1VrOVNDdVBOSnFJTmRpV3ZMaDZoMjNoLVo4ak41cm41LWdQcVdIVmY5VDhBS25UZXNNMW5wVllUY2p0WUV6dw?oc=5) - PrimeXBT (2027\-01\-01); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [Siltronic AG \(WAF\) JPMorgan Reports 5\.05% Total Position \- TradingView](https://news.google.com/rss/articles/CBMitgFBVV95cUxQRUVVbUdyWWRRUmxVN21zUTk5VFdER2xrVnQ4TXVGRWZ4czIyYnc5ZWQzTVotOS1xUlR2cEl3X0VwWjA0MnZuS0l2LXVaekNKMnY0cWR3T29QN0FLSi1zY0VoclpPcEFveDNvcXJ2bF80MmVJQUw3cVpfR1ZPUzdocktUMlBjWk1CUld3LUR0UmJCNlVyN1kzWmhfYXNKV05yRHpuT19id1RJby1BY0hWQ1ZzQW1uZw?oc=5) - TradingView (2027\-01\-01); headline only
- [ETFs Are Net Sellers of JPMorgan Chase \(JPM\) on Dec\. 30 \- GuruFocus](https://news.google.com/rss/articles/CBMilgFBVV95cUxONE55QkxlWnBDaVVrSE5SYkhGcEZKdUhqaXhtTldTbTVrdHlNeFRRZDRJTEYwc0lFXzl1UTRreURidGxKNDY1Z09VcHFXYnNBYnFXUFVHcWVnUHRWTlBfZ003Ry12VGRNdWZRN2VhTFpFc3lpa3pYTmF2emFpVmFmVDZqY3loTEhONGxiVjYxVVh3dWpCb1E?oc=5) - GuruFocus (2027\-01\-01); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple Shares Close Lower Following Market Activity in New York \- 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTE42dXB6TDJPY2c0RjVfdmU4QWJEN2N0UksxVjRwQmg4VDhLYzBsTThxbHZrV0ZRb0JTMHRlUE5OZ2ZyaUpBWmxWa3NZTDhzVXBmZVJLZDItV3YxZm1seFNoNklR?oc=5) - 재경일보 (2027\-01\-01); headline only
- **NEW** [Everyone Is Chasing Flashy AI While Apple Collects a Toll on Two Billion Devices—I’m Still Buying \- The Globe and Mail](https://news.google.com/rss/articles/CBMijAJBVV95cUxQMnlickd0cnRWTWZ3SDU3VGZtZEtqVUxZY1dxN0VKWUhfZlpUYnlrbTc2dDhZTDBZeFlyeTI3QTM2c01OVWlnVVVULWQ4ZmlxaWFDY1FSTk02QkZueER2TkJkYkhmd1lmZjVBc0pYaEVlb0czWVdzMlBabHR2RTZZVUN0RzItX1JfSGdsa0JEQjFCem5qQld5d1N6Tkt6dzN6RVJjX04xOF85MjZJdjVVN1pXMXU4SWdTT003bENNVGdvYVhqMUtwekFDUlVwRE0ySTc0djBKYmZwQ2JVNGxUaEF4TjRYM2lINnppZFNyVEN6Uk1mTFAxamlSMGotUHNZRHZhaU4tTDI5WTIx?oc=5) - The Globe and Mail (2027\-01\-01); headline only

### Energy

**XOM** Exxon Mobil
- **NEW** [The Dow Kicked Out Exxon in 2020 and Verizon in 2026\. Both Beat Their Replacements \- AOL\.com](https://www.aol.com/articles/dow-kicked-exxon-2020-verizon-203213000.html) - AOL\.com (2027\-01\-01); article read

### Healthcare

**LLY** Eli Lilly
- **NEW** [Eli Lilly offers new self\-paying Zepbound patie\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOWW1odThvWDBtWTF3YVNFR3NJYUtOWUtvY19MZWpaR3ZudHFFVjhXblVVa1locERoazNuR0hUcFotSUk4M1lsaFVVb0RNd2FUdF8tQTZ0OWpEbnpPMFFNRHlWM3JqYkdXbUlBTzVvaERxVVdoNDdQUU1HcEdHRzk3LXdkMmF0dm5HdS1Z?oc=5) - Pluang (2027\-01\-01); headline only
- **NEW** [Eli Lilly Closes Lower on Wall Street amid Mild Pullback \- 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTFAxNFBSOUFDbXZHWEI4NXRHS0ZBVHRoNDV1YzRjZ2d6NDFHODhVdGl2WVl1R0RlOFlLdWtseXNxanh0SndwTjRTSDJpb2YtTmZFT2phQ1Z4RWRuYWV1SV9OM2xB?oc=5) - 재경일보 (2027\-01\-01); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Oracle vs\. Alphabet: Which Is the Better AI Cloud Stock to Own for the Next 3 Years? \- The Globe and Mail](https://news.google.com/rss/articles/CBMi-wFBVV95cUxOeXdhcHJrS0tIUDBsTEZkVGh3MjhHN09rcGxkLWNoZ1g5a0paTkl3Z0FEdklxNEZOZFNRWEJBVDB4R09pYWtDRE1uNU91V2t0SzFERF9ka1pJdU9KUlVFU2h2QUF5cTdoSUtzNHM3WC02YnptRTc5VzJvSjR1RjRQWUEwTTk2ZWw3aXlkTmFsc0pkdHdMbXJZck1qWXgyWmxzeGdqQUF1YjduamVoRVlPaVpveGt6NFVsSEh1RHp1QVRJdlNTeUhyZHB6blQzOXhoTXpuNGJFaDJIQTk2czY4ZkxmbGVpeU9zYnNfZEpvcUd0bjN5NWdleGJIQQ?oc=5) - The Globe and Mail (2027\-01\-01); headline only

**META** Meta
- **NEW** [What Could Meta Platforms \(META\) Discovery In California Scam Ad Lawsuit Reveal? \- Yahoo Finance](https://news.google.com/rss/articles/CBMiogFBVV95cUxPS3c0QzRGMUlFMFpPbnBtbHA1TmRxQThwMkdtLU9mUGRFTGlJelI2ZGw3UV9JMmk2alJJQVc1anV1SGl3R2FQZVBrck5SZ1cwQTZrN2JtR01FVkppV0FpU1JQbVg5LUJNOEpXQjZrV2RZZGgxV05VcG1MQjhnTnRGYzQtU1JpUjI2WUY0S29sSlZvaW1tam9sSENvdzUzZ0dySEE?oc=5) - Yahoo Finance (2027\-01\-01); headline only
- **NEW** [Alexandr Wang apologises to Meta staff over his leaked AI remarks \- The Next Web](https://news.google.com/rss/articles/CBMifEFVX3lxTE1UbXliWnF6Y2lEbFl5NjBsMFpPTXNJXzlPMFZtc0I0c0piRmx6WG5MYzRXbUZrRkJMY0JnN21kVzdNS01HR0lIOWtJMzh3LTA0bUxHWlRqbUlBRWRjSmhBRGJobVc0aFdXTmVjNVhjMllaY0tDLWtkRWVUdms?oc=5) - The Next Web (2027\-01\-01); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon says its shopping AI reached over 400 mi\.\.\. \- Pluang](https://pluang.com/en/news-feed/saham-amazon-agen-ai-pendorong-pertumbuhan-belanja) - Pluang (2027\-01\-01); headline only
- **NEW** [Amazon’s $180M Junglee Deal: The Shares Would Be $51 Billion \- FourWeekMBA](https://fourweekmba.com/amazon-amzn-paid-4-7-million-shares-for-junglee-1998-now/) - FourWeekMBA (2027\-01\-01); article read, partial

### Semiconductors

**NVDA** Nvidia
- **NEW** [Nvidia \(NVDA\) vs AMD: $10,000 of 2021 Is $45,850 vs $32,409 \- FourWeekMBA](https://fourweekmba.com/nvidia-vs-amd-10000-dollars-2021-vs-now/) - FourWeekMBA (2027\-01\-01); article read, partial
- **NEW** [Where did Jensen Huang's $126 million Nvidia stock donation go? His foundation and a donor\-advised fund \- Nacionale](https://news.google.com/rss/articles/CBMixgFBVV95cUxPVkFCdk5NbGhvSlZSVWJZVkhyZmJEdm9yTTVlUHFNNE1kcVNVS3M3SkNPTUt3cm55VWN5X0t5em5YSkFOQ09ISlA1TVJoZ01yY1dEMUxQa01FR242R0M2UlozR1loQWh3bEgtR3VPVGR2VW5iQk9DMWRqMXQ3cjlJU2Jtc2pzU0J2QmlYZUdPRGE4QmZpWlRxTVpFZ0pJeThVb2QxM2ZYYzFhX0VRdUJoVHNmYmt1RVFJQ0pVLTVUVmhSN0NPalE?oc=5) - Nacionale (2027\-01\-01); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft Launches MAI Cyber 2 Flash for Security \- JournalArta](https://news.google.com/rss/articles/CBMilgFBVV95cUxOREFpWFFNT0hCcklXUlJOVTN4blNBVXBZM0FwYjJhRUVuVE12dlp2SmVHTHFKcVNRWGdSai1zTzllUUoxdVlFSHFWZVctZFEyc20zb2c5OEJoU2FsalJ0eUR6cGVYUk1RZ2UtY3JfSUliNHBoM2h2M0xMT2k3T2JMQnE3bFhxTnJwTmVaVm9PMTRXczJMR1E?oc=5) - JournalArta (2027\-01\-01); headline only
- **NEW** [Microsoft Shares Decline Amid Sector Caution and Capital Expenditure Concerns \- 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTE5hSWZacGstQW8wX1ZhXzVoVFhfeXlQWTVKZHB4VDY3RGFnSjNTZjFzZDFXSFNxc04yclp6V0ZoMGdHN1E1Y2FKMm9BRW1vUXpCZ2MxMlBEY2lGWXh4RXp6OU1n?oc=5) - 재경일보 (2027\-01\-01); headline only

Company watch: 10 companies, 21 stories, cached from the last check, 0 model calls.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 3 | 66.7% | 0.2441 | -1.9% | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 3792 model calls and 27983 seconds over 150 runs for 3 findings - 1264.0 calls and 9327.7 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 120. Resolved since: 3.

Over 3 resolved drops that had a market price to compare against: model Brier 0.2377, market Brier 0.2441. The model was closer than the price in 1 of them.

The dropped candidates were, on average, better forecast than the market price. That is a reason to look at which gate is being too strict, not a reason to remove a gate on its own.

- No reason given for the market being wrong: 2 resolved drops, model closer than the price in 1 of 2.
- Edge too small after fees: 1 resolved drop, model closer than the price in 0 of 1.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

75 entries: 72 open, 3 settled. Right 1 of 3 (33%), Brier 0.5397 against the price's 0.4209, average return -100.0% a side.
- 11 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 1/2 = 50% (-100.0% a side), HIGH 0/1 = 0% (-100.0% a side)

By category: Crypto 0/2 = 0% (-100.0% a side), Geopolitics 1/1 = 100%

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 631
- Model had no view: 412
- Edge too small after fees: 151
- The news search failed (rate limit or network): 99
- Spread too wide: 85
- The two framings disagreed on the side: 49
- No reason given for the market being wrong: 45
- No news found: 43
- Blind estimate with no dated reason: 43
- Rules too vague to settle the question: 37
- No article could be read: 31
- The three samples spread more than 10 points: 24
- Adversary defeated the thesis: 22
- Too far from the market to recommend: 15
- Question date contradicts the resolution date: 11
- Book could not fill the stake: 10
- The second framing agreed but came in under the bar: 10
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 46. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 21:52 UTC

Picks made: 2
Resolved: 0
Still open: 2
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

No suggestion has resolved yet, so there is no score. The measurement record above has scored 3 markets; suggestions are what this section scores.
That is not evidence either way. Come back after a few weeks.

### The bot's own record: still running

0 resolved suggestions so far, which is too few to judge the record on. It is read from 8.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.

### The baseline

The price on the same kind of market: 0.1226 Brier over 9 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
