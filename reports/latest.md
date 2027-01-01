# Polymarket suggestions

Updated: 2027-01-01 14:04 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 34 two-sided pairs and 80 multi-outcome sets.
- Markets: 2,071 open markets listed, 86 passed the hard filters (38 distinct events after collapsing 48 duplicate markets of the same event), 34 reached the full analysis.
- Companies: 10 watched companies, 15 stories, unchanged since the last check.
- Closest call: Will FC Barcelona win on 2027\-01\-02? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 58.4 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 60 minutes. Across 12 markets it looked at, and 3,334 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 0 of 3,334 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 24.0 to 30.6 hours of it here, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 34 two-sided pairs and 80 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 13:51 UTC
- Previous completed run: 2027-01-01 13:00 UTC (50 minutes before this one)
- Telegram: sent.
- Open markets listed: 2071
- Markets passing the hard filters: 86
- Market feed health: ok (2071 of 2071 markets well formed)
- Duplicate markets of the same event: 48
- Markets selected for the deep analysis: 51
- Markets that reached the deep analysis: 34
- Resolution windows: 13 markets within 48 hours of resolution; 10 of them reached the deep analysis (13 were added to the pool to get there)
- Model calls spent: 133 (ceiling 890)
- Markets the deep stage analysed: 32 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 17 sides priced, 17 inside the 15-85 band, 9 at the 6-point gap, 9 at the 6-point edge, 2 recorded
- Distance from the price: the batch stage 16.0 points on average over 18 markets, the deep stage 10.3 over 18 markets of the 32 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 61 markets, 11.7 points on average; Geopolitics 18 markets, 22.9 points on average; Other 16 markets, 15.7 points on average; Crypto 11 markets, 20.4 points on average; Companies & Earnings 3 markets, 18.2 points on average
- Estimate stability since the last pass: batch 695 markets, median 4.7 points (worst 79.7); deep 8 markets, median 4.5 points (worst 46.9)
- Deep stage distance from the price: 12.0 points median over 18 markets with the price in the prompt; after the evidence audit 6.8 points, and 6% of them more than 25 points away. Measured on fallback-4, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- The audit moved the estimate much closer to the price than the model's own first number was: on this evidence the deep stage is ratifying the market rather than disagreeing with it, and a stage that ratifies the price cannot beat it.
- Estimate bias, batch stage: 644 rows, mean distance 21.1 points before the correction and 18.2 after, 82% clearing the 6-point bar before and 86% after; the fitted correction is estimate = 0.144 + 0.549 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 170 rows, mean distance 14.8 points before the correction and 13.5 after, 63% clearing the 6-point bar before and 78% after; the fitted correction is estimate = 0.047 + 0.760 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Arabic asked again on 20 markets: 19 came back with it, 1 did not
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 647 rows over 74 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: e1f75be5aefc
- Model provider: fallback-4 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 228/450, fallback-2 227/450, fallback-3 227/450, fallback-4 225/450, fallback-5 220/450

Markets passing the filters, by category: Sports 14, Geopolitics 11, Crypto 7, Other 4, Companies & Earnings 1, Politics & Elections 1 (Other 4 of 38, 11%)
Whole feed, by category: Other 766, Sports 515, Geopolitics 210, Politics & Elections 195, Crypto 179, Companies & Earnings 139, Economy & Fed 67 (Other 766 of 2071, 37%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 2
- News search failed: 0
- News already priced in: 15
- Spread too wide: 0
- No order book: 0
- Order book could not be read: 0
- No article could be read: 2
- Model had no view: 14
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- The three samples spread past the bar, so the pick was dropped: 2
- Two estimates disagreed: 0
- The two framings did not both clear the bar on the same side: 6
- Rules could not be read with confidence: 0
- No reason the market was wrong: 1
- Adversary defeated the thesis: 2
- Edge too small after fees: 8
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

49 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 9 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: refreshed bitcoin, ethereum, solana, xrp at 2027\-01\-01 13:51 UTC \(call 1 of 2 today\)\.
- Batch estimates: 787 of 791 markets came back with a number in 32 batches \(largest 25, 343s of model time, 0 unanswered, 0 ids not asked for, 4 no view\)\.
- This pass ran 51 minutes after the last one, inside the 720\-minute floor, because 13 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 7 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.

## Closest call this run

Will FC Barcelona win on 2027\-01\-02? (Sports) stopped here: adversary defeated the thesis.

## Markets that reached the high tier

6 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will FC Barcelona win on 2027\-01\-02?](https://polymarket.com/market/lal-esp-bar-2027-01-02-bar) | YES | 85% | 97% | +12 | +11.4 | +18% | Adversary defeated the thesis |
| [Will Birmingham City FC vs\. Portsmouth FC end in a draw?](https://polymarket.com/market/elc-bir-por-2027-01-01-draw) | YES | 26% | 26% | +0 | -1.3 | +285% | Edge too small after fees |
| [Will West Bromwich Albion FC vs\. Stoke City FC end in a draw?](https://polymarket.com/market/elc-wba-sto-2027-01-01-draw) | YES | 29% | 29% | +0 | -0.7 | +245% | Edge too small after fees |
| [Will Derby County FC win on 2027\-01\-01?](https://polymarket.com/market/elc-der-bbr-2027-01-01-der) | YES | 40% | 42% | +2 | +1.1 | +150% | Edge too small after fees |
| [Will Chicago Bears win the 2026 NFC North?](https://polymarket.com/market/will-chicago-bears-win-the-2026-nfc-north) | NO | 32% | 37% | +5 | +4.2 | +212% | Edge too small after fees |
| [Next Russia\-Ukraine senior diplomatic meeting by January 31, 2027?](https://polymarket.com/market/next-russia-ukraine-senior-diplomatic-meeting-by-january-31-2027) | YES | 78% | 97% | +19 | +19.0 | +28% | The three samples spread more than 10 points |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-01 13:00 UTC, 63 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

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

Company watch: 10 companies, 15 stories, cached from the last check, 0 model calls.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | not scored | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 2617 model calls and 19178 seconds over 142 runs for 3 findings - 872.3 calls and 6392.7 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 115. Resolved since: 4.


- Book could not fill the stake: 1 resolved drop, no market price recorded, so no comparison.
- Adversary defeated the thesis: 1 resolved drop, no market price recorded, so no comparison.
- Edge too small after fees: 1 resolved drop, no market price recorded, so no comparison.
- No reason given for the market being wrong: 1 resolved drop, no market price recorded, so no comparison.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

44 entries: 43 open, 1 settled. Right 1 of 1 (100%), Brier 0.0225 against the price's 0.0992, no settled return recorded.
- 9 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 1/1 = 100%

By category: Geopolitics 1/1 = 100%

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 428
- Model had no view: 221
- The news search failed (rate limit or network): 99
- Edge too small after fees: 52
- No reason given for the market being wrong: 37
- Blind estimate with no dated reason: 29
- The two framings did not both clear the bar on the same side: 21
- Adversary defeated the thesis: 16
- The three samples spread more than 10 points: 16
- No article could be read: 13
- Too far from the market to recommend: 13
- Book could not fill the stake: 10
- No news found: 9
- Question date contradicts the resolution date: 8
- Spread too wide: 8
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 26. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 14:04 UTC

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
