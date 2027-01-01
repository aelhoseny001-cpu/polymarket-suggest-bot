# Polymarket suggestions

Updated: 2027-01-01 20:00 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 62 two-sided pairs and 83 multi-outcome sets.
- Markets: 2,078 open markets listed, 239 passed the hard filters (123 distinct events after collapsing 116 duplicate markets of the same event), 62 reached the full analysis.
- Companies: 10 watched companies, 17 stories, unchanged since the last check.
- Closest call: Will the New England Patriots make the 2027 NFL Playoffs? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 58.4 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 60 minutes. Across 12 markets it looked at, and 3,324 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 12 of 3,324 (0.4%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 75.8 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12
- Price paths with a hole in them: 1 of 12 (largest 18.3h) - a stop could have fired inside one

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 62 two-sided pairs and 83 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 19:39 UTC
- Previous completed run: 2027-01-01 18:57 UTC (42 minutes before this one)
- Telegram: sent.
- Open markets listed: 2078
- Markets passing the hard filters: 239
- Market feed health: 2077 of 2078 markets well formed, and nothing recorded a problem: the count is what the record shows.
- Duplicate markets of the same event: 116
- Markets selected for the deep analysis: 121
- Markets that reached the deep analysis: 62
- Resolution windows: 15 markets within 48 hours of resolution; 9 of them reached the deep analysis (11 were added to the pool to get there)
- Model calls spent: 176 (ceiling 890)
- Markets the deep stage analysed: 60 (ceiling 110)
- Dated news against a dated reason: 60 deep rows had dated news, 9 of them named a dated event; 0 had none, 0 of them named one anyway.
- Picks taken: 0
- Measurement funnel: 24 sides priced, 24 inside the 15-85 band, 12 at the 6-point gap, 10 at the 6-point edge, 6 recorded
- Distance from the price: the batch stage 20.6 points on average over 26 markets, the deep stage 7.9 over 26 markets of the 60 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 100 markets, 13.8 points on average; Other 60 markets, 19.0 points on average; Geopolitics 28 markets, 20.8 points on average; Crypto 16 markets, 34.0 points on average; Politics & Elections 12 markets, 17.8 points on average; Companies & Earnings 11 markets, 18.7 points on average; Economy & Fed 5 markets, 25.5 points on average
- Estimate stability since the last pass: batch 728 markets, median 4.6 points (worst 84.3); deep 14 markets, median 6.4 points (worst 26.8)
- Deep stage distance from the price: 9.0 points median over 26 markets with the price in the prompt; after the evidence audit 7.0 points, and 4% of them more than 25 points away. Measured on fallback, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 1188 rows, mean distance 20.5 points before the correction and 17.5 after, 79% clearing the 6-point bar before and 83% after; the fitted correction is estimate = 0.142 + 0.518 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 301 rows, mean distance 11.8 points before the correction and 11.2 after, 54% clearing the 6-point bar before and 64% after; the fitted correction is estimate = 0.067 + 0.774 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Arabic asked again on 1 market: 1 came back with it, 0 did not
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 1193 rows over 208 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 4d784237ceff
- Model provider: fallback (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 418/450, fallback-2 417/450, fallback-3 418/450, fallback-4 415/450, fallback-5 411/450

Markets passing the filters, by category: Other 38, Geopolitics 30, Politics & Elections 18, Sports 16, Companies & Earnings 9, Economy & Fed 7, Crypto 5 (Other 38 of 123, 31%)
Whole feed, by category: Other 748, Sports 570, Geopolitics 216, Politics & Elections 205, Crypto 146, Companies & Earnings 137, Economy & Fed 56 (Other 748 of 2078, 36%)

Where the others went:
- Rules could not settle the question: 8
- No usable news: 4
- News search failed: 0
- News already priced in: 29
- Spread too wide: 18
- No order book: 0
- Order book could not be read: 0
- No article could be read: 2
- Model had no view: 29
- Model answer unusable: 0
- Model confidence too low: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 3
- No dated news to judge it on: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- Two estimates disagreed: 0
- The two framings disagreed on the side: 5
- The second framing agreed but came in under the bar: 1
- Rules could not be read with confidence: 0
- No reason the market was wrong: 2
- Adversary defeated the thesis: 1
- Edge too small after fees: 14
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

Not gates: model provider could not answer 5. Those markets were not judged, so they are not filters.

117 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 26 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2027\-01\-01 13:51 UTC \(6 hours old\); no call made this run\.
- Batch estimates: 830 of 834 markets came back with a number in 34 batches \(largest 25, 303s of model time, 0 unanswered, 0 ids not asked for, 4 no view\)\.
- This pass ran 42 minutes after the last one, inside the 720\-minute floor, because 15 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 29 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.
- Left out of markets\-ar\.csv: 0xbe942473b2f7300cd456ccc94fe4876c3d12e69b4420ff25f16d8e625410b5e2 \- Houthis capture Taiz city by January 31, 2027? \- no Arabic for the question

## Closest call this run

Will the New England Patriots make the 2027 NFL Playoffs? (Sports) stopped here: adversary defeated the thesis.

## Markets that reached the high tier

1 market reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will FC Barcelona win on 2027\-01\-02?](https://polymarket.com/market/lal-esp-bar-2027-01-02-bar) | YES | 85% | 94% | +9 | +8.2 | +18% | Blind estimate with no dated reason |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-01 17:01 UTC, 3 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2027-01-01 17:01 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: Tesla's Texas robotaxi fleet surpassed 3,000 vehicles, while the company eyes potential boosts in Europe\. (from story 1, story 3)
- **NEW** [How Many Tesla Robotaxis Are in Texas? The Fleet Just Passed 3,000 \- Tesla North](https://news.google.com/rss/articles/CBMiggFBVV95cUxOWGZKTU9EeVZiejBVeVprTEFkbWFRUjZhcnY1SDlqWFc0WnFLRFJ3VHJ6dzF5eUxFZTA0SUVUMVZpT1kxRnRhVGVOVjB4YS00T1k0UHpQUG03NV9QTnY5RTByZWg5c2NDVzR1WW53YkE0aDlISzh4bEJQeENCekdtY1Nn?oc=5) - Tesla North (2027\-01\-01); headline only
- **NEW** [Tesla Optimus Gen 3: No\-Teleop Claim vs 182x Earnings \- shattered\.io](https://news.google.com/rss/articles/CBMilgFBVV95cUxPaWExYWNGUUtUamhhQVFYYmEteVdPalhuVV84VVEtUUFHYU9JeHZJU1FuMVNFVWU5c2RWNGdzWFpWaWpFSDU0endaYzhjcUZDUjktMU1DVTJOWkN2cHozVGNLcE1aUWtHdEc2Sl9KMmhaV0tQVXdzR2NwbjBaeG5raUxxSk5fOXlwNDdBN1dJVnAxNlZjV1E?oc=5) - shattered\.io (2027\-01\-01); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- [ETFs Are Net Sellers of JPMorgan Chase \(JPM\) on Dec\. 30 \- GuruFocus](https://news.google.com/rss/articles/CBMilgFBVV95cUxONE55QkxlWnBDaVVrSE5SYkhGcEZKdUhqaXhtTldTbTVrdHlNeFRRZDRJTEYwc0lFXzl1UTRreURidGxKNDY1Z09VcHFXYnNBYnFXUFVHcWVnUHRWTlBfZ003Ry12VGRNdWZRN2VhTFpFc3lpa3pYTmF2emFpVmFmVDZqY3loTEhONGxiVjYxVVh3dWpCb1E?oc=5) - GuruFocus (2027\-01\-01); headline only
- **NEW** [JPMorgan Chase & Co\. \(JPM\.NE\) Seasonal returns chart \- Yahoo Finance Australia](https://news.google.com/rss/articles/CBMiZEFVX3lxTE92cW9EcFRlR2lmTHlXZU9aeU44ek0talhJM0dMN0JEZ2tfUGNSaXRpMk5qeGVQRWs2emJnWDRMQVU2cF93clRTaDZCblAzY3FIQmZoVlpJdHNzanJnYXl2MlpMbm0?oc=5) - Yahoo Finance Australia (2027\-01\-01); headline only

### Consumer hardware

**AAPL** Apple
- What it means: nothing material (no story cited)
- **NEW** [Apple Stock Is Beating the S&P 500 by 12 Points Since Tim Cook Stepped Down \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMiugFBVV95cUxOR01mRmx3bnBnWU9BNlQ2TGpsTmZnMVZiUmxxOGo1dzF2cXFpeUZPUGprLXA5OVJkaTNSSTZIb1VaVHc1azJ2Wnd3YTVrMVJoSjk3Vjd2eGgwaDZkdG5VWmZCeHI3MjVEX05TaEN0SE5GWFJqdU90a0VMZWZuaC1QVzRSd1RGWHRrSXJjUmd0cmhBaUR1QUZmMjk5SEM0UHhpaUJlOFJyR0dKb2NMY1o5RHFFd1Z4V0N5MGc?oc=5) - 24/7 Wall St\. (2027\-01\-01); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: nothing material (no story cited)
- [Eli Lilly shares fell 3\.65% in a month, while M\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMiigFBVV95cUxPb1l0SlhsTkg5Rkg1MHVMUjM2X1NoV0Z0QVhxMGJTSlhTVjRiWEtaMmZaUW5KVENhaXo3dHFOaW5Sc2syZ29TSUxKZmpWLWhVbS0yS2ZWSkdDWmM4cElPZnBRVUtkSnVWNHozM3VQSDUxUjVVVzZSRDBkeTJPUTh3dnhoZHJBcUV2V3c?oc=5) - Pluang (2027\-01\-01); headline only
- [Eli Lilly Dropped by 5% Over a Month: This Analyst Says 33% Gains Are Coming Despite Broader Patient and Payer Access \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMi7wFBVV95cUxNR1J0d3A1TmNCemQxY1Q4S1FsU3lNS2xmM3N1UFhZZnpJRTkwdnlPeXhmZFpOb29ZNHQ0QWx2Y0R2angxcVRxa3J3OFZyTGlJci1PaVJURjBKYi01UFZURFRDYXRTMXA1eU5rZXVvSndLWjFjTEJwLVpNU0E2SS1RdnpnVk5pOVZ2eHYwemFhQ3pTVWliRGRkQTFIZVhndXdZMGs2cnprVjV0OXZzUUFGVWphNGUwc1hnbXp0d2ZOd0gwZzJBcDBMWEZMNEhnSTNwbDdqdVcwX2FJZDI0aGZDM1AtYjBpc2RmRTlsZ0RGTQ?oc=5) - 24/7 Wall St\. (2027\-01\-01); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: nothing material (no story cited)
- **NEW** [Daniel Foelber calls Alphabet a top 2027 buy, c\.\.\. \- Pluang](https://pluang.com/en/news-feed/pilihan-saham-alphabet-terbaik-sektor-komunikasi-2027) - Pluang (2027\-01\-01); headline only

**META** Meta
- What it means: New York's AI safety law imposes new reporting requirements, and Meta agreed to a $150 million Texas settlement\. (from story 1, story 2)
- **NEW** [OpenAI, Google And Meta Are Now On A 72\-Hour Clock\. New York's AI Safety Law Has Just Taken Effect\. \- Yahoo](https://www.yahoo.com/news/politics/articles/openai-google-meta-now-72-164647800.html) - Yahoo (2027\-01\-01); article read
- **NEW** [Meta to pay Texas $150M over Cambridge Analytica, spread over 8 years \- The Next Web](https://thenextweb.com/news/meta-cambridge-analytica-texas-150m-settlement) - The Next Web (2027\-01\-01); article read

### Retail and cloud

**AMZN** Amazon
- What it means: nothing material (no story cited)
- **NEW** [Amazon Was the Only Hyperscaler Stock to Beat the Nasdaq\-100 in 2026 \- Yahoo Finance](https://news.google.com/rss/articles/CBMioAFBVV95cUxQZWF0R2FXYlB3Vno3dFhSQl9hcXNHVF9vR1pOMlFGNjlIc0lwZl9GR2V1bUNCVUtZdWUzQm9LRVJ6dHFZZjRjYUh0Y203bXplYTZrSkMxckRENnkzQ1kybjZDc0dMeVFVdDEyRl9wR0lwWXgtcXlBYjJUX2lONmk3YzhNZkUwcVpnYm9iSlNBUUVLeHY2SkduUHNtTloycHVN?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: nothing material (no story cited)
- **NEW** [Elon Musk Just Delivered Fantastic News for Nvidia Stock Investors \- Nasdaq](https://news.google.com/rss/articles/CBMimgFBVV95cUxQWW5MOThpRmFxaFJNQzdvYjZaMk9kWUlOZTRwc0NFU1pYaktCZGdYc1JzY2IwUFQ3MTlkdEF0aXVOTHZibXNmaXJ5QWdIb18waGlGb3U0SjN0UkZSZHg1aVVzWG1wbHVVMDh2VXVSRmZadGpZcnd5REdyN000QWlfeU43d0xrT3RWbmZrVXp3ajZzVFJFdkxkRDhR?oc=5) - Nasdaq (2027\-01\-01); headline only
- **NEW** [This 1 Power Stock Has Beaten Nvidia Since 2021 and Just Had Its 8th Straight Up Year \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMiyAFBVV95cUxPMTBTallJZjhIRTRHcDdLUFkxN2tvMDVQbC1KVWVSeXBqQzNqMTFBdTJNRVJnZ2dCYTVCaEhQckVJUUh1SHZlZFJoUTBQbzVoSl9KVTV5dFNpQ3lON2JTSDJCbXozQ1VJVnlXT28zSlRkWElscl9PRVREUnV2RldxMU1JQVdkMThkTHMzUFc4TjBLcThONHhtMXpCZmdtUDlCUUxRbENETlcyMFo3WkdsVVZRZVZrejBMakE1MnB4WXFodnl1cm9Qbg?oc=5) - 24/7 Wall St\. (2027\-01\-01); headline only

### Software

**MSFT** Microsoft
- What it means: Microsoft faces a major capital expenditure hangover amid intense data growth competition\. (from story 2)
- **NEW** [How often does Microsoft beat the S&P 500 in a month for NASDAQ:MSFT by chanceuponatrade \- TradingView](https://news.google.com/rss/articles/CBMiowFBVV95cUxNZFkyUjNjNnNpNnVEZ3dXNWRrSWtzRWJJQkF1dWVQN3cxWUV2a25sTVNzUjBSN013cnRmR21rQ3JPenhySGRaVWYyRkFBbmJOTHdNNVRNcGY1STlBR1FGTlhtMUk3SVA0WjRWM0lzdkkzSVBBSTZPVXJMZFJxcndqN3RDckJBS3hQVGlkTm9zdFMwTkVjQkxMY1dHdmFiNEFkRHlv?oc=5) - TradingView (2027\-01\-01); headline only
- **NEW** [Snowflake vs\. Microsoft: 45% Data Growth vs\. a $457B CapEx Hangover—The “Safe” Giant Might Crack First \- The Globe and Mail](https://news.google.com/rss/articles/CBMiiwJBVV95cUxOemphV0QwQldTaUwyS0NoNV81Zmg4bldRTmRGb3ZrUVpxRHN5d0lMMGJNSnJBeC1MekR5YU9helFLczNuNTlxdDRtejM0Vm41anoyS0RQcUZna1VUSzEzREFDeHNhczlweWg3VElLNHh3MnBuUm9OZWdsTV9lbkQ3YTFMYktTRDBsN0F2NGVYSV82Z04yQ0ExVVh6MEh3Y3B0SGxrTEZmUGlJcVNKMVN6d3g4Qm9oTzZBWlZBRUdtSllrbWw5ZVMtWmNmY082dFFNZ3N5TTgwam5NZzVTaTA2OW1FalVVNDVramR5N2pOMjM4bDRrNEp5djhQZWZxTlBvQnJrd0dMZm1HZmM?oc=5) - The Globe and Mail (2027\-01\-01); headline only

Company watch: 10 companies, 17 stories, cached from the last check, 0 model calls.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 12 | 83.3% | 0.1563 | +18.7% | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 3569 model calls and 25451 seconds over 148 runs for 3 findings - 1189.7 calls and 8483.7 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 120. Resolved since: 12.

Over 12 resolved drops that had a market price to compare against: model Brier 0.1589, market Brier 0.1563. The model was closer than the price in 4 of them.

The dropped candidates were not better than the market price, so on this evidence the gates were not throwing away an edge.

- Edge too small after fees: 10 resolved drops, model closer than the price in 3 of 10.
- No reason given for the market being wrong: 2 resolved drops, model closer than the price in 1 of 2.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

71 entries: 68 open, 3 settled. Right 1 of 3 (33%), Brier 0.5397 against the price's 0.4209, average return -100.0% a side.
- 11 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 1/2 = 50% (-100.0% a side), HIGH 0/1 = 0% (-100.0% a side)

By category: Crypto 0/2 = 0% (-100.0% a side), Geopolitics 1/1 = 100%

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 586
- Model had no view: 372
- Edge too small after fees: 133
- The news search failed (rate limit or network): 99
- Spread too wide: 67
- No reason given for the market being wrong: 45
- The two framings disagreed on the side: 44
- Blind estimate with no dated reason: 43
- No news found: 34
- Rules too vague to settle the question: 28
- No article could be read: 26
- Adversary defeated the thesis: 22
- The three samples spread more than 10 points: 22
- Too far from the market to recommend: 15
- Question date contradicts the resolution date: 11
- Book could not fill the stake: 10
- The second framing agreed but came in under the bar: 9
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 42. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 20:00 UTC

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
