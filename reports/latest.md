# Polymarket suggestions

Updated: 2027-01-01 17:52 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 68 two-sided pairs and 72 multi-outcome sets.
- Markets: 2,089 open markets listed, 223 passed the hard filters (118 distinct events after collapsing 105 duplicate markets of the same event), 68 reached the full analysis.
- Companies: 10 watched companies, 17 stories, unchanged since the last check.
- Closest call: Will Chicago Bears win the 2026 NFC North? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 58.1 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 60 minutes. Across 12 markets it looked at, and 3,336 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 0 of 3,336 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 24.0 to 74.7 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12
- Price paths with a hole in them: 1 of 12 (largest 18.3h) - a stop could have fired inside one

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 68 two-sided pairs and 72 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 17:32 UTC
- Previous completed run: 2027-01-01 17:02 UTC (30 minutes before this one)
- Telegram: sent.
- Open markets listed: 2089
- Markets passing the hard filters: 223
- Market feed health: ok (2089 of 2089 markets well formed)
- Duplicate markets of the same event: 105
- Markets selected for the deep analysis: 131
- Markets that reached the deep analysis: 68
- Resolution windows: 27 markets within 48 hours of resolution; 11 of them reached the deep analysis (21 were added to the pool to get there)
- Model calls spent: 176 (ceiling 890)
- Markets the deep stage analysed: 65 (ceiling 110)
- Dated news against a dated reason: 65 deep rows had dated news, 9 of them named a dated event; 0 had none, 0 of them named one anyway.
- Picks taken: 0
- Measurement funnel: 27 sides priced, 27 inside the 15-85 band, 9 at the 6-point gap, 9 at the 6-point edge, 5 recorded
- Distance from the price: the batch stage 24.5 points on average over 30 markets, the deep stage 7.1 over 30 markets of the 65 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 89 markets, 13.7 points on average; Other 45 markets, 17.9 points on average; Geopolitics 28 markets, 20.0 points on average; Crypto 15 markets, 28.6 points on average; Companies & Earnings 10 markets, 17.6 points on average; Politics & Elections 9 markets, 18.1 points on average; Economy & Fed 3 markets, 25.1 points on average
- Estimate stability since the last pass: batch 646 markets, median 4.9 points (worst 75.3); deep 13 markets, median 2.5 points (worst 14.0)
- Deep stage distance from the price: 7.1 points median over 30 markets with the price in the prompt; after the evidence audit 5.5 points, and 3% of them more than 25 points away. Measured on fallback-5, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 944 rows, mean distance 20.4 points before the correction and 17.6 after, 80% clearing the 6-point bar before and 83% after; the fitted correction is estimate = 0.137 + 0.550 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 251 rows, mean distance 13.0 points before the correction and 12.1 after, 58% clearing the 6-point bar before and 69% after; the fitted correction is estimate = 0.066 + 0.763 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 948 rows over 179 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 57544d26db97
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 342/450, fallback-2 341/450, fallback-3 343/450, fallback-4 340/450, fallback-5 336/450

Markets passing the filters, by category: Other 35, Geopolitics 28, Sports 17, Politics & Elections 17, Companies & Earnings 10, Crypto 6, Economy & Fed 5 (Other 35 of 118, 30%)
Whole feed, by category: Other 752, Sports 579, Geopolitics 228, Politics & Elections 188, Crypto 151, Companies & Earnings 136, Economy & Fed 55 (Other 752 of 2089, 36%)

Where the others went:
- Rules could not settle the question: 9
- No usable news: 6
- News search failed: 0
- News already priced in: 35
- Spread too wide: 13
- No order book: 0
- Order book could not be read: 0
- No article could be read: 3
- Model had no view: 33
- Model answer unusable: 0
- Model confidence too low: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 1
- No dated news to judge it on: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- Two estimates disagreed: 0
- The two framings disagreed on the side: 4
- The second framing agreed but came in under the bar: 3
- Rules could not be read with confidence: 0
- No reason the market was wrong: 3
- Adversary defeated the thesis: 1
- Edge too small after fees: 18
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

Not gates: model provider could not answer 2. Those markets were not judged, so they are not filters.

106 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 25 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2027\-01\-01 13:51 UTC \(4 hours old\); no call made this run\.
- Batch estimates: 735 of 757 markets came back with a number in 31 batches \(largest 25, 300s of model time, 0 unanswered, 0 ids not asked for, 22 no view\)\.
- This pass ran 30 minutes after the last one, inside the 720\-minute floor, because 27 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 29 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.

## Closest call this run

Will Chicago Bears win the 2026 NFC North? (Sports) stopped here: adversary defeated the thesis.

## Markets that reached the high tier

9 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Leeds United FC win on 2027\-01\-01?](https://polymarket.com/market/epl-lee-eve-2027-01-01-lee) | YES | 53% | 58% | +5 | +4.1 | +89% | Edge too small after fees |
| [US x Cuba effective ceasefire continues through January 15, 2027?](https://polymarket.com/market/us-x-cuba-effective-ceasefire-continues-through-january-15-2027) | YES | 77% | 79% | +2 | +1.6 | +30% | Edge too small after fees |
| [Leeds United FC vs\. Everton FC: Both Teams to Score](https://polymarket.com/market/epl-lee-eve-2027-01-01-btts) | YES | 49% | 50% | +1 | -0.4 | +104% | Edge too small after fees |
| [Will Leeds United FC vs\. Everton FC end in a draw?](https://polymarket.com/market/epl-lee-eve-2027-01-01-draw) | NO | 73% | 73% | +0 | -1.1 | +37% | Edge too small after fees |
| [Will Georgia Bulldogs win the 2027 CFP National Championship?](https://polymarket.com/market/will-georgia-bulldogs-win-the-2027-cfp-national-championship) | YES | 50% | 53% | +3 | +1.4 | +100% | Edge too small after fees |
| [Will the Fed hike\-hike\-hike in the next three decisions \(Dec\-Jan\-Mar\)?](https://polymarket.com/market/will-the-fed-hikehikehike-in-the-next-three-decisions-decjanmar-2027) | YES | 65% | 67% | +2 | +2.0 | +54% | Edge too small after fees |
| [Houthis capture Taiz city by January 31, 2027?](https://polymarket.com/market/houthis-capture-taiz-city-by-january-31-2027) | YES | 55% | 54% | -1 | -0.8 | +82% | Edge too small after fees |
| [Will Bitcoin reach $50,000 December 28\-January 3?](https://polymarket.com/market/will-bitcoin-reach-50k-december-28-january-3-2027-from-december-31) | YES | 65% | 97% | +32 | +30.9 | +54% | Blind estimate with no dated reason |
| [Miguel Díaz\-Canel out as leader of Cuba by March 31, 2027?](https://polymarket.com/market/miguel-diaz-canel-out-as-leader-of-cuba-by-march-31-2027) | YES | 18% | 20% | +2 | +1.5 | +456% | Edge too small after fees |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-01 17:01 UTC, 51 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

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
| follow the price (baseline) | the market's own favourite | 16 | 68.8% | 0.2200 | +5.7% | baseline |
| v1-current: current rules | edge >= 0.06 | 1 | 0.0% | 0.4276 | -100.0% | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 3192 model calls and 23014 seconds over 146 runs for 3 findings - 1064.0 calls and 7671.3 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 120. Resolved since: 17.

Over 17 resolved drops that had a market price to compare against: model Brier 0.2286, market Brier 0.2090. The model was closer than the price in 5 of them.

The dropped candidates were not better than the market price, so on this evidence the gates were not throwing away an edge.

- Edge too small after fees: 16 resolved drops, model closer than the price in 5 of 16.
- Adversary defeated the thesis: 1 resolved drop, model closer than the price in 0 of 1.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

59 entries: 56 open, 3 settled. Right 1 of 3 (33%), Brier 0.5397 against the price's 0.4209, average return -100.0% a side.
- 11 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 1/2 = 50% (-100.0% a side), HIGH 0/1 = 0% (-100.0% a side)

By category: Crypto 0/2 = 0% (-100.0% a side), Geopolitics 1/1 = 100%

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 528
- Model had no view: 309
- Edge too small after fees: 101
- The news search failed (rate limit or network): 99
- No reason given for the market being wrong: 42
- Blind estimate with no dated reason: 36
- The two framings disagreed on the side: 36
- Spread too wide: 31
- No news found: 27
- No article could be read: 22
- The three samples spread more than 10 points: 22
- Adversary defeated the thesis: 21
- Too far from the market to recommend: 14
- Rules too vague to settle the question: 13
- Question date contradicts the resolution date: 10
- Book could not fill the stake: 10
- The second framing agreed but came in under the bar: 6
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 36. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 17:52 UTC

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

The price on the same kind of market: 0.1376 Brier over 8 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
