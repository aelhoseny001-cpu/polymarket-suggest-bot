# Polymarket suggestions

Updated: 2027-01-01 17:02 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 72 two-sided pairs and 87 multi-outcome sets.
- Markets: 2,085 open markets listed, 224 passed the hard filters (114 distinct events after collapsing 110 duplicate markets of the same event), 72 reached the full analysis.
- Companies: 10 watched companies, 17 stories, 14 new stories since the last check.
- Closest call: Will Chicago Bears win the 2026 NFC North? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 58.4 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 60 minutes. Across 12 markets it looked at, and 3,324 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 0 of 3,324 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 73.9 hours of it here, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12
- Price paths with a hole in them: 1 of 12 (largest 18.3h) - a stop could have fired inside one

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 72 two-sided pairs and 87 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 16:40 UTC
- Previous completed run: 2027-01-01 15:51 UTC (49 minutes before this one)
- Telegram: sent.
- Open markets listed: 2085
- Markets passing the hard filters: 224
- Market feed health: ok (2085 of 2085 markets well formed)
- Duplicate markets of the same event: 110
- Markets selected for the deep analysis: 133
- Markets that reached the deep analysis: 72
- Resolution windows: 30 markets within 48 hours of resolution; 15 of them reached the deep analysis (23 were added to the pool to get there)
- Model calls spent: 186 (ceiling 890)
- Markets the deep stage analysed: 68 (ceiling 110)
- Dated news against a dated reason: 26 deep rows had dated news, 6 of them named a dated event; 42 had none, 0 of them named one anyway.
- Picks taken: 0
- Measurement funnel: 26 sides priced, 26 inside the 15-85 band, 11 at the 6-point gap, 10 at the 6-point edge, 5 recorded
- Distance from the price: the batch stage 21.8 points on average over 26 markets, the deep stage 8.6 over 26 markets of the 68 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 80 markets, 13.3 points on average; Other 41 markets, 17.7 points on average; Geopolitics 28 markets, 21.1 points on average; Crypto 13 markets, 23.0 points on average; Companies & Earnings 7 markets, 13.0 points on average; Politics & Elections 7 markets, 14.8 points on average; Economy & Fed 2 markets, 24.7 points on average
- Estimate stability since the last pass: batch 649 markets, median 4.8 points (worst 85.5); deep 11 markets, median 2.3 points (worst 17.3)
- Deep stage distance from the price: 7.0 points median over 26 markets with the price in the prompt; after the evidence audit 5.0 points, and 4% of them more than 25 points away. Measured on fallback-3, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 827 rows, mean distance 20.6 points before the correction and 17.8 after, 80% clearing the 6-point bar before and 84% after; the fitted correction is estimate = 0.138 + 0.554 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 227 rows, mean distance 13.8 points before the correction and 12.6 after, 60% clearing the 6-point bar before and 71% after; the fitted correction is estimate = 0.067 + 0.753 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 830 rows over 161 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 50c310766554
- Model provider: fallback-3 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 307/450, fallback-2 306/450, fallback-3 308/450, fallback-4 305/450, fallback-5 300/450

Markets passing the filters, by category: Other 32, Geopolitics 27, Sports 18, Politics & Elections 17, Crypto 8, Companies & Earnings 7, Economy & Fed 5 (Other 32 of 114, 28%)
Whole feed, by category: Other 691, Sports 649, Geopolitics 215, Crypto 182, Politics & Elections 171, Companies & Earnings 121, Economy & Fed 56 (Other 691 of 2085, 33%)

Where the others went:
- Rules could not settle the question: 6
- No usable news: 7
- News search failed: 0
- News already priced in: 38
- Spread too wide: 10
- No order book: 0
- Order book could not be read: 0
- No article could be read: 4
- Model had no view: 37
- Model answer unusable: 0
- Model confidence too low: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 2
- No dated news to judge it on: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- Two estimates disagreed: 0
- The two framings disagreed on the side: 3
- The second framing agreed but came in under the bar: 3
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 2
- Edge too small after fees: 16
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

Not gates: model provider could not answer 5. Those markets were not judged, so they are not filters.

111 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 28 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2027\-01\-01 13:51 UTC \(3 hours old\); no call made this run\.
- Batch estimates: 725 of 730 markets came back with a number in 30 batches \(largest 25, 245s of model time, 0 unanswered, 0 ids not asked for, 5 no view\)\.
- This pass ran 49 minutes after the last one, inside the 720\-minute floor, because 30 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 34 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.
- Left out of markets\-ar\.csv: 0xc98928904d91c44bdc4af3d70d0e08f1199aa8aae3e879e197ae38f0e93eab44 \- Will the Fed hike\-hike\-hike in the next three decisions \(Dec\-Jan\-Mar\)? \- no Arabic for the question
- Left out of markets\-ar\.csv: 0x01b3c3db609911e17fdf23711180244f4f000000000000000000000000000000 \- Will Iran target a Gulf State by January 15, 2027? \- no Arabic for the question
- Left out of markets\-ar\.csv: 0xf4e33dc0c74d621e275fe5bf2d089050e253f6623ad0d903989b84b9ac3c57d4 \- Will the average Ornn H200 rental price in March 2027 be above $5\.00? \- no Arabic for the question
- Left out of markets\-ar\.csv: 0x1d93fa6dfc6cd2b2686b32d9d47e5c03614963d22f4a383cc2b2c8763a334c9c \- Will Carnell Tate win the 2026 NFL Offensive Rookie of the Year award for the 2026\-27 NFL  \- English text in the what would change it
- Left out of markets\-ar\.csv: 0x010e00b33bb7c9e9ac723524deeb0e346c000000000000000000000000000000 \- Cuba nationwide internet/power outage by January 31? \- no Arabic for the question

## Closest call this run

Will Chicago Bears win the 2026 NFC North? (Sports) stopped here: adversary defeated the thesis.

## Markets that reached the high tier

5 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will FC Barcelona win on 2027\-01\-02?](https://polymarket.com/market/lal-esp-bar-2027-01-02-bar) | YES | 85% | 97% | +12 | +11.4 | +18% | Blind estimate with no dated reason |
| [US x Cuba effective ceasefire continues through January 15, 2027?](https://polymarket.com/market/us-x-cuba-effective-ceasefire-continues-through-january-15-2027) | YES | 75% | 79% | +4 | +4.0 | +33% | Edge too small after fees |
| [Will AFC Bournemouth win on 2027\-01\-02?](https://polymarket.com/market/epl-bou-ast-2027-01-02-bou) | NO | 56% | 56% | +0 | -1.0 | +79% | Edge too small after fees |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | YES | 56% | 58% | +2 | +0.6 | +79% | Edge too small after fees |
| [Will the price of Ethereum be above $1,600 on January 2?](https://polymarket.com/market/ethereum-above-1600-on-january-2-2027) | YES | 65% | 68% | +3 | +2.8 | +54% | Edge too small after fees |

## Result

Nothing worth taking today.

## Companies and sectors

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

Company watch: 10 companies, 17 stories, 14 new since the last check, 1 model call.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 7 | 42.9% | 0.3136 | -28.8% | baseline |
| v1-current: current rules | edge >= 0.06 | 1 | 0.0% | 0.4276 | -100.0% | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 3016 model calls and 21841 seconds over 145 runs for 3 findings - 1005.3 calls and 7280.3 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 120. Resolved since: 7.

Over 7 resolved drops that had a market price to compare against: model Brier 0.3469, market Brier 0.3136. The model was closer than the price in 1 of them.

The dropped candidates were not better than the market price, so on this evidence the gates were not throwing away an edge.

- Edge too small after fees: 6 resolved drops, model closer than the price in 1 of 6.
- Adversary defeated the thesis: 1 resolved drop, model closer than the price in 0 of 1.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

54 entries: 53 open, 1 settled. Right 1 of 1 (100%), Brier 0.0225 against the price's 0.0992, no settled return recorded.
- 10 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 1/1 = 100%

By category: Geopolitics 1/1 = 100%

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 493
- Model had no view: 276
- The news search failed (rate limit or network): 99
- Edge too small after fees: 83
- No reason given for the market being wrong: 39
- Blind estimate with no dated reason: 35
- The two framings disagreed on the side: 32
- The three samples spread more than 10 points: 22
- No news found: 21
- Adversary defeated the thesis: 20
- No article could be read: 19
- Spread too wide: 18
- Too far from the market to recommend: 14
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 9
- Rules too vague to settle the question: 5
- The second framing agreed but came in under the bar: 3
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 34. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 17:02 UTC

Picks made: 2
Resolved: 0
Still open: 2
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

No suggestion has resolved yet, so there is no score. The measurement record above has scored 1 market; suggestions are what this section scores.
That is not evidence either way. Come back after a few weeks.

### The bot's own record: still running

0 resolved suggestions so far, which is too few to judge the record on. It is read from 8.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.

### The baseline

The price on the same kind of market: 0.1326 Brier over 7 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
