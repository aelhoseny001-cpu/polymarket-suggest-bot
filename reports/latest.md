# Polymarket suggestions

Updated: 2026-12-31 12:56 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 77 multi-outcome sets.
- Markets: 2,088 open markets listed, 77 passed the hard filters (29 distinct events after collapsing 48 duplicate markets of the same event), 19 reached the full analysis.
- Companies: 10 watched companies, 21 stories, 20 new stories since the last check.
- Closest call: Houthis capture Taiz city by January 31, 2027? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 84 minutes over the last 23 intervals (the floor skips any pass within 360 minutes of the last one). Across 12 markets it looked at, and 3,264 84-minute windows in their price paths, the YES price moved a median of 0.0 points in 84 minutes, and moved at least the 6 points it needs as a minimum edge in 0 of 3,264 (0.0%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 62.8 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 77 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-31 12:45 UTC
- Previous completed run: 2026-12-31 06:24 UTC (380 minutes before this one)
- Telegram: sent.
- Open markets listed: 2088
- Markets passing the hard filters: 77
- Market feed health: ok (2084 of 2088 markets well formed)
- Duplicate markets of the same event: 48
- Markets screened without a model call: 29
- Markets that reached the full analysis: 19
- Model calls spent: 72 (ceiling 560)
- Markets that reached the model: 19 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 9 sides priced, 9 inside the 15-85 band, 3 at the 6-point gap, 3 at the 6-point edge, 3 recorded
- Distance from the price: the batch stage 14.4 points on average, the deep stage 8.8, over 10 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 14 markets, 13.2 points on average; Geopolitics 8 markets, 25.3 points on average; Other 4 markets, 21.1 points on average; Companies & Earnings 2 markets, 14.0 points on average; Crypto 2 markets, 13.8 points on average
- Estimate stability since the last pass: batch 508 markets, median 5.0 points (worst 90.0); deep 3 markets, median 1.0 points (worst 8.5)
- Files attached: markets-en.csv, markets-ar.csv
- Deep prompt fingerprint: d32db5c920e7
- Model provider: fallback-3 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 62/450, fallback-2 63/450, fallback-3 61/450, fallback-4 61/450, fallback-5 60/450

Markets passing the filters, by category: Sports 13, Geopolitics 8, Crypto 4, Other 3, Companies & Earnings 1 (Other 3 of 29, 10%)
Whole feed, by category: Other 718, Sports 501, Geopolitics 299, Crypto 232, Politics & Elections 137, Companies & Earnings 117, Economy & Fed 84 (Other 718 of 2088, 34%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 10
- No article could be read: 0
- Model had no view: 7
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 2
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved 25 points or more since the last pass: 0
- The seven repeats did not support the pick: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 1
- Adversary defeated the thesis: 1
- Edge too small after fees: 0
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 6
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 2

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: refreshed bitcoin, ethereum, solana, xrp at 2026\-12\-31 12:45 UTC \(call 1 of 2 today\)\.
- Batch estimates: 695 of 695 markets came back with a number in 28 batches \(largest 25, 290s of model time, 0 unanswered, 0 ids not asked for\)\.
- The estimate prompts carried no price this run: the model was asked blind, and the price was compared to the answer in code afterwards\.
- 2 markets where both readers agreed at least 15 points from the price\. Two readers who agree that far from the price are one model with one bias until the record says otherwise, not two confirmations\.

## Closest call this run

Houthis capture Taiz city by January 31, 2027? (Geopolitics) stopped here: adversary defeated the thesis. That is the furthest any market got this run.

## Markets that reached the high tier

5 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will ACF Fiorentina win on 2027-01-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-fio) | YES | 27% | 30% | +3 | +2.0 | $0.14 | Edge too thin to size a stake |
| [Will Norwich City FC win on 2027-01-01?](https://polymarket.com/market/elc-nor-lin-2027-01-01-nor) | NO | 42% | 42% | +0 | -1.2 | $0.00 | Edge too thin to size a stake |
| [Will Notre Dame Fighting Irish win the 2027 CFP National Championship?](https://polymarket.com/market/will-notre-dame-fighting-irish-win-the-2027-cfp-national-championship) | YES | 22% | 22% | +0 | -0.9 | $0.00 | Edge too thin to size a stake |
| [Houthis capture Taiz city by January 31, 2027?](https://polymarket.com/market/houthis-capture-taiz-city-by-january-31-2027) | NO | 45% | 76% | +32 | +31.5 | $2.86 | Adversary defeated the thesis |
| [Will the price of Bitcoin be between $48,000 and $50,000 on January 1?](https://polymarket.com/market/will-the-price-of-bitcoin-be-between-48000-50000-on-january-1-2027) | NO | 79% | 94% | +14 | +14.3 | $3.44 | Stake below the market's minimum order |

## Result

Nothing worth taking today.

## Companies and sectors

Checked 2026-12-31 12:56 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: nothing material (no story cited)
- **NEW** [Tesla 2027 Outlook: 98\.3% of Deliveries, 2 Models \- shattered\.io](https://shattered.io/tesla-2027-outlook-98-3-percent-deliveries-model-3-y-seeking-alpha-dec-29/) - shattered\.io (2026\-12\-31); article read
- **NEW** [ETFs Bought $171\.3M of Tesla \(TSLA\) on Dec\. 29 \- GuruFocus](https://news.google.com/rss/articles/CBMihwFBVV95cUxNUXRwOUl2QzhhOEVIYXdfakp1cEhIbUw5NlFWeXdsOVhZVXRpcXFLeDY1VThLYXJuRTVnX1Q2ZkEybGlDeFFscHJzN2NmMkJDcTI5dHMtQ3dfQjNKSTl5Qktzd2FiUGc2QmFFSy1DX2dDR2lKdVE0OUJIbF9KM1dXVW5GaE9HWE0?oc=5) - GuruFocus (2026\-12\-31); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- **NEW** [JPM: SEC Form FWP filed by JP Morgan Chase & Co\. \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxObUVvVEVDX1RFTkdWem1Iek9fRFRiclQxcUNRX1dRdzRIdUFhY0FUTjFkSXNkN0VITUVfcEp0eHFvRlZKOHl1RTRFYUFKMFl2VUJCbGxUcnNKTXp1WGRCcFpDb0ktdGZkNW4wNTU0TTJlQU01cjd5SS1kQVBiTWI5Mk5sVFRPNTZqN1BZ?oc=5) - Quantisnow (2026\-12\-31); headline only

### Consumer hardware

**AAPL** Apple
- What it means: nothing material (no story cited)
- **NEW** [59 ETFs Add to Apple \(AAPL\) on Dec\. 29 \- GuruFocus](https://news.google.com/rss/articles/CBMif0FVX3lxTE9wbFk5dXFwQjhaRlgyUEw4S1NNUTVIcF81UmtSWkZ3eWM1WkR5ck1rWXlnVUlvd3pBb3J5TFBVdUtON2kwdUJINWJuTkF0a3dWWnpaVk9wREtFbkd1LVNiby1MMXNnYVlPcVhKVm9LX1g1UTJsUEN4LVBZaTVOVEU?oc=5) - GuruFocus (2026\-12\-31); headline only
- **NEW** [Dan Ives Sees AI Adding $75 a Share to Apple's Valuation, Says Microsoft and Amazon Are 'Way Underestimated' \- International Business Times UK](https://news.google.com/rss/articles/CBMidkFVX3lxTE1xdFV0VXRCU3lVNDE1eVFXdG5qdHl6aHA1WUYyNWtGMDcwekt4UGV1TTBUZHZtNVZ2bXRwNkpSTmgwNUl4cmM0cmtaQ2kzLVFpN0tjX1V3cmZURkp2RXBDN2dlY0RIbUNQdjUtR0pORDJ6OWNjNEE?oc=5) - International Business Times UK (2026\-12\-31); headline only

### Energy

**XOM** Exxon Mobil
- What it means: nothing material (no story cited)
- **NEW** [Exxon Mobil Corporation Stocks \- Oninvest](https://news.google.com/rss/articles/CBMiYkFVX3lxTE9EQ3dvWk9MUTdvZElEZnl2TC03R1FDUjFiYjJSTzBSTk9YNVFnTWEyUEc3WTZrcFphUkRqZmtnXzlkWmN5MDM1bWZ4RlZPQXh0anBrdlFaUnBreFRGRUYweFpR?oc=5) - Oninvest (2026\-12\-31); headline only
- **NEW** [Exxon Mobil hisseleri 9 günlük yükselişe ara verdi \- Borsatek](https://news.google.com/rss/articles/CBMidEFVX3lxTE9FYkV0X0FLeUVwYWtSLTZGb3JhZzk4LWk2OWlTYnFPSzlQMnRMbm80c2FxOVN1QkFMSjRVU2Z4SmtFaXU4Z1I4OTN2YzdCSmd5S2luX0RCZGRiMkRhaWVGLVBQWVhNSHlQVEVBdTZ2V0R6UWs4?oc=5) - Borsatek (2026\-12\-31); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: Eli Lilly introduced a $100 discount on Zepbound for self\-pay patients, affecting pricing strategy for its medication\. (from story 1, story 2)
- **NEW** [Eli Lilly Lilly Offers $100 Discount on Zepbound for Self\-Pay Patients Starting January \- marketscreener\.com](https://news.google.com/rss/articles/CBMi1gFBVV95cUxNSGdJemZFSFNhWHlUaVJyNlJMNm4wc2x5NXdqRVdUU0NBdENlV3h0U3VndHhsbjlXdGdDZk5LLTJPR3o5Um44M19jU0E1a0xBemw4WnJpR2hEdmtJR0dPRVdpX25aLXVrTXpsbXppMHhtVm5Sejh2NnFGd1d1Q2EtREtQdkZ2WGFuaHNUczc5X0gtRW9nbU5BTTExUlh1MnM3N2V6SUlSNzYzQlIwWk9GMVFnOFdWeGtHUm9LNkstOHpYc1BPcko3TFg5MVRJaVhmaGxoZVRB?oc=5) - marketscreener\.com (2026\-12\-31); headline only
- **NEW** [Eli Lilly introduces $100 Zepbound discount for 2027 \- grafa\.com](https://news.google.com/rss/articles/CBMi7wFBVV95cUxPelNFQno1RWdoYUpoRFVmMXBhMUw2dlEtLUh1ZVVFeXJLdVlwVkVfQXZKLUNpb3E4OS1Bb2xNV0kyWGtBYnVjM1VUa0JaQlhOa2xZOGVaSFVSSmJzbVRnQW9yT0x4Z0h1Nk1YMG1hNEh3Q08zbFRPTHFWaTJKSnduMzBrM3FBcXA1Q0FKa080S2FJOEhLY09lOHQxcTc2ZzI4R2tuWDZPRlpUQWpRU19yWmx6MmVWRzAzdjRwbVlrZ05FSGJCZE9RZ245cUx6bmlnNFRJUTh1dGFNRFN1NDZWLXlEUHQyb3hMdW41X3RjZw?oc=5) - grafa\.com (2026\-12\-31); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: nothing material (no story cited)
- **NEW** [44 ETFs Add to Alphabet \(GOOGL\) on Dec\. 29 \- GuruFocus](https://news.google.com/rss/articles/CBMihAFBVV95cUxPRkRIend6c2pyWDlmT3ZxdW4wTDQ5ZEZnUmh6Qlc0eFBGSnRqWG02YWo3eWlBQXpzV0JXQ2pxMGJxaWZsREVKVVZsckFvTWhvWEtQelRMcGZpbWxXcU1uZ2ZvVl90NFJWUzVQaTRTUWluRU5VUGJqV3JiQUhoQXJOZ0dYQ1I?oc=5) - GuruFocus (2026\-12\-31); headline only

**META** Meta
- What it means: Meta faces new regulatory hurdles following a court ruling against its bid to block California's minors' social media law\. (from story 1)
- **NEW** [Google, Meta and TikTok lose bid to block California's social media law for kids under 16 \- Quartz](https://news.google.com/rss/articles/CBMid0FVX3lxTE9YVURoaWUtam1rZXRZLUdtYkRhM19DQ2Ywb202VVdsdXBMLXZTdGJlWi1mNHp3UVJjazZtR2Q5Zm1vdk9LQVpJanl0YksyQ19haHY0cnlmQXJzZElnR1JwNUZPTTMzZGlKc2tjWkRsN09EUFlQcTVR?oc=5) - Quartz (2026\-12\-31); headline only
- **NEW** [Meta drops appeal against €25 million fine over election related data processing in Italy \- Digital Watch Observatory](https://news.google.com/rss/articles/CBMidkFVX3lxTFBvNE1YWWpWUU1Lbmg0cTBwSzVkTXRHSkVLb1pSejBXeXkyS3c5LVk3YktlM0UyWFI0NnRRdzRTQ0k5ZC0zbnRWQi1MUmgxbmVWR1Y3MG5tRHFhZnIyR0FTcU9jdjdfd0dmRjgtX3hNRmxaR1dGUHc?oc=5) - Digital Watch Observatory (2026\-12\-31); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: nothing material (no story cited)
- **NEW** [Amazon \(AMZN\) Can Buy Into 17 Suppliers: $2\.1B on Paper \- FourWeekMBA](https://news.google.com/rss/articles/CBMiiAFBVV95cUxOWTBFYTVMeUJZbnF5UHZ1Mi1MclAwNGZEZks1c0ZVSFlERE1ObHA0Rm1nSmNUdzMybEs4cWVROFJ0RXQ0YXJhT3FHWklTcVRlM09YTkdDQkN5eGRMWjdpMjB4X3dsRnV1andTeTF3d0dOSTAyWVpKbWxBLTIycF9nRkxpdS1aQ3Ni?oc=5) - FourWeekMBA (2026\-12\-31); headline only
- **NEW** [Amazon’s Anthropic stake is valued at about $29\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMihwFBVV95cUxQbmU0eHZtVzBDTGdzYnlFYkI0NDlha0Jkc25iUWhaXzRDWFVqa0RaVk1ka095S1p0cWNrWDdyZDRiSF9YdThUYy04RngtNEhpQnA4Qk5CVXV6R3NmN0hpaGJmX29GWnFIeDU3ZGRLb0d0RjNqSUUyS21KTzZiU0N3a2NCc3Vaemc?oc=5) - Pluang (2026\-12\-31); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: nothing material (no story cited)
- **NEW** [Nvidia Stock at $400 or $150? Here’s the Bull and Bear Case \- 24/7 Wall St\.](https://247wallst.com/investing/2026/12/31/nvidia-stock-at-400-or-150-heres-the-bull-and-bear-case/) - 24/7 Wall St\. (2026\-12\-31); article read
- **NEW** [Nvidia \(NVDA\): $4\.77 a Share Is Stakes in Other Companies \- FourWeekMBA](https://news.google.com/rss/articles/CBMilwFBVV95cUxPSDdKd3ZrR3dRSWM0Y2k2T21Sb3F3cWtyc0hCeEh0ZF9yTkVjQUNHUmZja05abVB3YWVJSXZzYVFPYlluZ09zSnRDUDVmMTAwZkFIX2dWaF9SdzZFZzJldXFNd1cwUk92Q0Z4aHhvOEU0UmlZVXJVRHMzVjJwWXNfSkRzTHhTUXJFRmpJVHY5alVKV1lNczRB?oc=5) - FourWeekMBA (2026\-12\-31); headline only

### Software

**MSFT** Microsoft
- What it means: Cloud computing businesses continue to demonstrate strong demand\. (from story 1)
- **NEW** [Amazon, Alphabet and Microsoft cloud businesses show strong demand, but the article favors Amazon for 2027\. \- Pluang](https://pluang.com/en/news-feed/prospek-alphabet-amazon-microsoft-untuk-2027) - Pluang (2026\-12\-31); headline only
- **NEW** [Why Rates Are The Wrong Guide To Microsoft Stock \- Trefis](https://news.google.com/rss/articles/CBMirgFBVV95cUxPcmxTZjBSWW5UVG5vQ2E1VERyTWhiVTNnYWU0Q2hlOFJHMVRRM3VFREpibUEzeENNY3VEamY2cExNR3lVUnNIZzVqS2tYcWRwOEhUUHhWRW5YOFNrSTFNLXpLWWU4blh2SWpwLWNOMlVCVHdiYzFuXzFMQUxNUFJGaTF0VEZOWWg2ZmVNMm9Ka1hBVFlyMWVjZzh4THpXazRTNi1sclhsRVhPc3ZlcUE?oc=5) - Trefis (2026\-12\-31); headline only

Company watch: 10 companies, 21 stories, 20 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 1068 model calls and 8494 seconds over 121 runs for 3 findings - 356.0 calls and 2831.5 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 41. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded at $5 a market whether or not his bankroll could size it. This is how the edge gets measured before anything can be placed, and none of it is a suggestion: his message and the page read the picks only.

10 entries: 10 open, 0 settled.
- 2 markets where the bot changed sides since it was recorded. Each is still one measurement, and the entry keeps the side and probability it held before.
Of those entries, 1 could have been placed at the $20 bankroll (1 still open); the rest are measurement only.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 214
- Model had no view: 88
- Edge too thin to size a stake: 45
- No reason given for the market being wrong: 17
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 8
- Adversary defeated the thesis: 8
- Stake below the market's minimum order: 7
- Edge too small after fees: 6
- Blind estimate with no dated reason: 3
- No article could be read: 1
- No news found: 1
- Spread too wide: 1
- Too far from the market to recommend: 1
- Picks made: 3

Not gates: the model provider could not answer 12. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; The news search failed (rate limit or network); and 10 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-31 12:56 UTC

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
