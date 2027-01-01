# Polymarket suggestions

Updated: 2027-01-01 13:00 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 47 two-sided pairs and 86 multi-outcome sets.
- Markets: 2,099 open markets listed, 85 passed the hard filters (38 distinct events after collapsing 47 duplicate markets of the same event), 47 reached the full analysis.
- Companies: 10 watched companies, 15 stories, 13 new stories since the last check.
- Closest call: Will West Ham United FC win on 2027\-01\-01? (stopped because the edge was too small after fees).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 58.4 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 60 minutes. Across 12 markets it looked at, and 3,324 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 0 of 3,324 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 30.6 hours of it here, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 47 two-sided pairs and 86 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 12:44 UTC
- Previous completed run: 2027-01-01 11:50 UTC (54 minutes before this one)
- Telegram: sent.
- Open markets listed: 2099
- Markets passing the hard filters: 85
- Market feed health: ok (2099 of 2099 markets well formed)
- Duplicate markets of the same event: 47
- Markets selected for the deep analysis: 61
- Markets that reached the deep analysis: 47
- Resolution windows: 27 markets within 48 hours of resolution; 24 of them reached the deep analysis (25 were added to the pool to get there)
- Model calls spent: 154 (ceiling 890)
- Markets the deep stage analysed: 46 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 26 sides priced, 26 inside the 15-85 band, 15 at the 6-point gap, 14 at the 6-point edge, 8 recorded
- Distance from the price: the batch stage 11.6 points on average over 27 markets, the deep stage 8.0 over 27 markets of the 46 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 52 markets, 12.3 points on average; Geopolitics 18 markets, 20.2 points on average; Other 16 markets, 17.1 points on average; Crypto 11 markets, 18.8 points on average; Companies & Earnings 3 markets, 19.8 points on average
- Estimate stability since the last pass: batch 703 markets, median 4.9 points (worst 70.4); deep 6 markets, median 0.5 points (worst 2.3)
- Deep stage distance from the price: 11.0 points median over 27 markets with the price in the prompt; after the evidence audit 8.4 points, and 0% of them more than 25 points away. Measured on fallback-5, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 606 rows, mean distance 21.5 points before the correction and 18.4 after, 83% clearing the 6-point bar before and 87% after; the fitted correction is estimate = 0.149 + 0.532 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 159 rows, mean distance 15.1 points before the correction and 13.5 after, 65% clearing the 6-point bar before and 79% after; the fitted correction is estimate = 0.032 + 0.772 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 609 rows over 73 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 898f26ae6527
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 201/450, fallback-2 201/450, fallback-3 201/450, fallback-4 198/450, fallback-5 193/450

Markets passing the filters, by category: Sports 14, Geopolitics 11, Crypto 7, Other 4, Companies & Earnings 1, Politics & Elections 1 (Other 4 of 38, 11%)
Whole feed, by category: Other 781, Sports 498, Geopolitics 222, Politics & Elections 197, Crypto 183, Companies & Earnings 150, Economy & Fed 68 (Other 781 of 2099, 37%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 2
- News search failed: 0
- News already priced in: 12
- Spread too wide: 0
- No order book: 0
- Order book could not be read: 0
- No article could be read: 1
- Model had no view: 19
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 6
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- The three samples spread past the bar, so the pick was dropped: 4
- Two estimates disagreed: 0
- The two framings did not both clear the bar on the same side: 6
- Rules could not be read with confidence: 0
- No reason the market was wrong: 1
- Adversary defeated the thesis: 0
- Edge too small after fees: 12
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

48 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 7 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-31 12:45 UTC \(24 hours old\); no call made this run\.
- Batch estimates: 788 of 817 markets came back with a number in 33 batches \(largest 25, 332s of model time, 0 unanswered, 0 ids not asked for, 29 no view\)\.
- This pass ran 55 minutes after the last one, inside the 720\-minute floor, because 27 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 8 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.

## Closest call this run

Will West Ham United FC win on 2027\-01\-01? (Sports) stopped here: edge too small after fees.

## Markets that reached the high tier

11 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will FC Barcelona win on 2027\-01\-02?](https://polymarket.com/market/lal-esp-bar-2027-01-02-bar) | YES | 85% | 97% | +12 | +11.1 | +18% | Blind estimate with no dated reason |
| [Will West Ham United FC win on 2027\-01\-01?](https://polymarket.com/market/elc-bri-whu-2027-01-01-whu) | YES | 59% | 60% | +1 | +0.2 | +70% | Edge too small after fees |
| [Will Brighton & Hove Albion FC vs\. Manchester United FC end in a draw?](https://polymarket.com/market/epl-bri-mun-2027-01-02-draw) | YES | 24% | 28% | +4 | +2.6 | +317% | Edge too small after fees |
| [Will Bristol City FC vs\. West Ham United FC end in a draw?](https://polymarket.com/market/elc-bri-whu-2027-01-01-draw) | YES | 24% | 24% | +0 | -0.9 | +317% | Edge too small after fees |
| [Will Liverpool FC win on 2027\-01\-02?](https://polymarket.com/market/epl-liv-cov-2027-01-02-liv) | YES | 80% | 95% | +15 | +14.3 | +25% | Blind estimate with no dated reason |
| [Will Crewe Alexandra FC vs\. Oldham Athletic AFC end in a draw?](https://polymarket.com/market/el2-cre-old-2027-01-01-draw) | YES | 29% | 32% | +3 | +1.6 | +245% | Edge too small after fees |
| [Will Chicago Bears win the 2026 NFC North?](https://polymarket.com/market/will-chicago-bears-win-the-2026-nfc-north) | YES | 71% | 80% | +9 | +7.8 | +41% | Blind estimate with no dated reason |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | YES | 56% | 62% | +6 | +5.0 | +79% | Edge too small after fees |
| [West Bromwich Albion FC vs\. Stoke City FC: Both Teams to Score](https://polymarket.com/market/elc-wba-sto-2027-01-01-btts) | YES | 51% | 59% | +8 | +6.7 | +96% | The two framings did not both clear the bar on the same side |
| [Middlesbrough FC vs\. Preston North End FC: Both Teams to Score](https://polymarket.com/market/elc-mid-pne-2027-01-01-btts) | YES | 53% | 62% | +9 | +7.3 | +89% | The three samples spread more than 10 points |
| [Will Oldham Athletic AFC win on 2027\-01\-01?](https://polymarket.com/market/el2-cre-old-2027-01-01-old) | YES | 33% | 34% | +1 | -0.0 | +203% | Edge too small after fees |

## Result

Nothing worth taking today.

## Companies and sectors

Checked 2027-01-01 13:00 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla \(TSLA\) is reportedly canceling Cybertruck orders, pauses the production line, hikes Cyberbeast price by $5K \- Tesla Oracle](https://news.google.com/rss/articles/CBMi4gFBVV95cUxOaXhSLS1iRHdaOGxiVHY4YzdpVzR0dGJGZTlGREpFa2dUbTZycVdHNzNKMEVmWmFoTXU3RjR1OG5XdW9YRVd2aDNGSkVWV2Rzdi1sOVRwWThubmVoeHdob000b0VVbmZWeEFRTVpTaUFtUHo5dzB5M3d0NUpsYjM4OVBZN21ESUVlQmxKSEFLQWR2WG8tMXpaMDEyMnl0UFFodzBvemlTTzEzdHlVT1pCcTU5OWdLYXE3Z2hDSUlzYUEzQnVMZU5kMzVZUVpHQWxENzRyTjdkaTllb20xQUpfTFln?oc=5) - Tesla Oracle (2027\-01\-01); headline only
- **NEW** [Is a $29,990 Cybercab a Better Investment Than $29,990 of Tesla Stock? \- WEEX](https://news.google.com/rss/articles/CBMiwAFBVV95cUxNemJORTRwbHQ1MnR6ZFRPWVROczlWWUtUMVhmRy1DRWJmQ3E5YmFnWXJvQVVGa19FQ3hwYk9Sd2hXSWJKWXQ2S19JU2ZEUzBuV24xQWNVR2VlcV96a3lWTU1mbl8xREQ5ZnRpWWpJbWhZTVh0cjB0OVRnSG5CdjNfX2dLSl9HSktvOURxMWdBamhlc09xZWFrWERIT3ZXa2FHdF84MjlRbVJacUxCOE9EMnJjLUVrNFFFVnB5aXRVVl8?oc=5) - WEEX (2027\-01\-01); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [ETFs Are Net Sellers of JPMorgan Chase \(JPM\) on Dec\. 30 \- GuruFocus](https://news.google.com/rss/articles/CBMilgFBVV95cUxONE55QkxlWnBDaVVrSE5SYkhGcEZKdUhqaXhtTldTbTVrdHlNeFRRZDRJTEYwc0lFXzl1UTRreURidGxKNDY1Z09VcHFXYnNBYnFXUFVHcWVnUHRWTlBfZ003Ry12VGRNdWZRN2VhTFpFc3lpa3pYTmF2emFpVmFmVDZqY3loTEhONGxiVjYxVVh3dWpCb1E?oc=5) - GuruFocus (2027\-01\-01); headline only
- [JPM vs\. BAC: Which Banking Giant is Likely to Outperform in 2027? \- The Globe and Mail](https://news.google.com/rss/articles/CBMi4gFBVV95cUxQOUtDaGg0U05vNjgtR2V3X25nNWhoOS1QY2lCYVFWbHlnbnZGd2duSUlyNmc4REdtUlBOdEh2alNoZHRHbmtNRzZEZ3o4MEJfa2ZzWmtDMW9rQkFzcllxdzRfa2ZDVlY4U21qNEl3RUpyWlhuazFRTkNTajZacDVCWUNORzUzdk91dU84aVZLRko2ZGFZNE0tLU1yMWF2VDlYdEd4MWNndkNXaXlSdHR1UjMwNDRvb1loVkkzTl9Md19MM1paMElabEw2RTJhc0gzQU9fb2w3MW1TSzBxWmlLVWFB?oc=5) - The Globe and Mail (2027\-01\-01); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Meet the Unstoppable Vanguard ETF With 44\.8% of Its Portfolio Parked in Apple, Nvidia, and Microsoft \- WEEX](https://www.weex.com/news/detail/meet-the-unstoppable-vanguard-etf-with-448-of-its-portfolio-parked-in-apple-nvidia-and-microsoft-gjrikk5m2wio1gjn7tgac3ym) - WEEX (2027\-01\-01); article read

### Energy

**XOM** Exxon Mobil
- **NEW** [ETFs Are Net Sellers of Exxon Mobil \(XOM\) on Dec\. 30 \- GuruFocus](https://news.google.com/rss/articles/CBMikgFBVV95cUxOcmJLeXJJZ3ZLSVB4Mk9FamdubzlDUUs5d1FWc09yRktuUnAxdkpTU0hsLVdCdkdUYkhEQUtfZEJWOW54RkNkUlpsV2NFUUJicUcxaG5xYU5jdUVXQUozajdfWUl3T3ROTFJubGVJenppUFktM1RLLWw1SV8tanBjd1ctRGtGQ1p6ejY4RjNKS2llUQ?oc=5) - GuruFocus (2027\-01\-01); headline only
- [Why the Market Dipped But Exxon Mobil Holdings \(XOM\) Gained Today \- Yahoo\! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOSTJZR3VGbHQ4ZDZlYXJsLUQyRVpPazZjSG41MEJ4RThIWGFMZ1p1bkxVZXozT0QyTUlNZDRPZXlyWkgwLURtWmtsZkMxeDkxVy1TM3V1VnlZMHY5SkI0bVk2SnNWX0EzMTJOU1JWSWhKRmVtZ0hjOUh3WVZUb2FFampiX0U?oc=5) - Yahoo\! Finance Canada (2026\-12\-31); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [Eli Lilly shares fell 3\.65% in a month, while M\.\.\. \- Pluang](https://pluang.com/en/news-feed/analis-prediksi-kenaikan-saham-eli-lilly-33-persen) - Pluang (2027\-01\-01); headline only
- **NEW** [Eli Lilly Dropped by 5% Over a Month: This Analyst Says 33% Gains Are Coming Despite Broader Patient and Payer Access \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMi7wFBVV95cUxNR1J0d3A1TmNCemQxY1Q4S1FsU3lNS2xmM3N1UFhZZnpJRTkwdnlPeXhmZFpOb29ZNHQ0QWx2Y0R2angxcVRxa3J3OFZyTGlJci1PaVJURjBKYi01UFZURFRDYXRTMXA1eU5rZXVvSndLWjFjTEJwLVpNU0E2SS1RdnpnVk5pOVZ2eHYwemFhQ3pTVWliRGRkQTFIZVhndXdZMGs2cnprVjV0OXZzUUFGVWphNGUwc1hnbXp0d2ZOd0gwZzJBcDBMWEZMNEhnSTNwbDdqdVcwX2FJZDI0aGZDM1AtYjBpc2RmRTlsZ0RGTQ?oc=5) - 24/7 Wall St\. (2027\-01\-01); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet Could Make as Many AI Chips as Nvidia Next Year\. Here's What That Could Mean for Nvidia Stock in 2027\. \- The Globe and Mail](https://www.theglobeandmail.com/investing/markets/stocks/GOOGL/pressreleases/9504313/alphabet-could-make-as-many-ai-chips-as-nvidia-next-year-heres-what-that-could-mean-for-nvidia-stock-in-2027/) - The Globe and Mail (2027\-01\-01); headline only

**META** Meta
- **NEW** [Meta agrees to pay Texas $150 million over Cambridge Analytica scandal \- Israel National News](https://news.google.com/rss/articles/CBMiWkFVX3lxTE5pbktXYWc1QmJpUTdQbUhRZEtOa1BPRFhtMExvOVdZYVhJRDJianNscHdmWE40T2dHT05yREh2WTc3OEhNamZBek9hT2gwX1JmU250MGRpUlo3Zw?oc=5) - Israel National News (2027\-01\-01); headline only
- **NEW** [Walmart embraced Meta’s Muse\. Amazon blocked it but let in Instinct, an AI agent that recommends products \- Fortune](https://news.google.com/rss/articles/CBMie0FVX3lxTFB3Y28wVTJFVzV0SlNVOHlyMFdhSDFXMDdUQnNsTGJ2cjlGN01saG52YVBUVjZ1SUwwNmtpdlA1dDhWWENuemlJYVR2Tm1DeDM1UTctTDhGZm5SLUxJTHptVlRUeXRJd29ZNktFUi1NQ3JRUDhVbVFKaTY5QQ?oc=5) - Fortune (2027\-01\-01); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon, Meta and Google Keep Ohio’s Full Tax Break Into the 2050s \- AOL\.com](https://www.aol.com/articles/amazon-meta-google-keep-ohio-124742000.html) - AOL\.com (2027\-01\-01); article read

### Semiconductors

**NVDA** Nvidia
- **NEW** [NVIDIA Has Lost Nearly 26% This Year\. Anyone Investing in the Stock Should Circle Jan\. 15 \- AOL\.com](https://news.google.com/rss/articles/CBMifEFVX3lxTE84c2U5TUdEcTQ4SlBaMXY4SlRXYXdJZG55WldLVWFVN2FtT0hXbVlvNVFILUJBaF9BaXRNZC1BZ2luWVlEb3BoMHVxWVdwLXFQX3d5YkxwX1d1MEJhczdEMFBfaUlvSS00aExKSGRPNXBRTHB0QVlTMzhobVQ?oc=5) - AOL\.com (2027\-01\-01); headline only
- **NEW** [Nvidia Stock \(NVDA\): 2024’s Price, 3\.7 Times Profit a Share \- FourWeekMBA](https://news.google.com/rss/articles/CBMifkFVX3lxTFBVS0J3dnNCS2hWZHhGOG1OZWlUWDJLRWFRZDVrYVdqX2swNWVnbm83WlZZaGI0VU5lZXJqNjNlcVlIZHMwQk1SMUlQaWlQN3JwcnpBT0hySlBXR0tRVnlwX2otT0ZtdjlmYjZrWHVzUjRUUjFpeTcwb3RHaVdrZw?oc=5) - FourWeekMBA (2027\-01\-01); headline only

Company watch: 10 companies, 15 stories, 13 new since the last check, 1 model call.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | not scored | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 2484 model calls and 18417 seconds over 141 runs for 3 findings - 828.0 calls and 6139.0 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 104. Resolved since: 4.


- Book could not fill the stake: 1 resolved drop, no market price recorded, so no comparison.
- Adversary defeated the thesis: 1 resolved drop, no market price recorded, so no comparison.
- Edge too small after fees: 1 resolved drop, no market price recorded, so no comparison.
- No reason given for the market being wrong: 1 resolved drop, no market price recorded, so no comparison.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

42 entries: 41 open, 1 settled. Right 1 of 1 (100%), Brier 0.0225 against the price's 0.0992, no settled return recorded.
- 8 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 1/1 = 100%

By category: Geopolitics 1/1 = 100%

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 413
- Model had no view: 207
- The news search failed (rate limit or network): 99
- Edge too small after fees: 44
- No reason given for the market being wrong: 36
- Blind estimate with no dated reason: 29
- The two framings did not both clear the bar on the same side: 15
- Adversary defeated the thesis: 14
- The three samples spread more than 10 points: 14
- Too far from the market to recommend: 13
- No article could be read: 11
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 8
- Spread too wide: 8
- No news found: 7
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 26. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 13:00 UTC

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
