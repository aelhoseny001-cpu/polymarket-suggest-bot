# Polymarket suggestions

Updated: 2027-01-02 10:48 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 28 two-sided pairs and 85 multi-outcome sets.
- Markets: 2,100 open markets listed, 223 passed the hard filters (114 distinct events after collapsing 109 duplicate markets of the same event), 28 reached the full analysis.
- Companies: 10 watched companies, 14 stories, unchanged since the last check.
- Closest call: Will Brighton & Hove Albion FC win on 2027\-01\-02? (stopped because the edge was too small after fees).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 60.5 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 120 minutes. Across 12 markets it looked at, and 3,180 120-minute windows in their price paths, the YES price moved a median of 0.0 points in 120 minutes, and moved at least the 6 points it needs as a minimum edge in 15 of 3,180 (0.5%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 109.7 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12
- Price paths with a hole in them: 2 of 12 (largest 60.8h) - a stop could have fired inside one

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 28 two-sided pairs and 85 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-02 10:35 UTC
- Previous completed run: 2027-01-02 08:53 UTC (102 minutes before this one)
- Telegram: sent.
- Open markets listed: 2100
- Markets passing the hard filters: 223
- Market feed health: ok (2100 of 2100 markets well formed)
- Duplicate markets of the same event: 109
- Markets selected for the deep analysis: 47
- Markets that reached the deep analysis: 28
- Resolution windows: 26 markets within 48 hours of resolution; 15 of them reached the deep analysis (22 were added to the pool to get there)
- Model calls spent: 70 (ceiling 890)
- Markets the deep stage analysed: 24 (ceiling 110)
- Dated news against a dated reason: 24 deep rows had dated news, 2 of them named a dated event; 0 had none, 0 of them named one anyway.
- Picks taken: 0
- Measurement funnel: 10 sides priced, 10 inside the 15-85 band, 5 at the 6-point gap, 3 at the 6-point edge, 3 recorded
- Distance from the price: the batch stage 11.1 points on average over 11 markets, the deep stage 6.7 over 11 markets of the 24 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 134 markets, 12.2 points on average; Other 89 markets, 18.7 points on average; Geopolitics 33 markets, 20.0 points on average; Crypto 31 markets, 26.5 points on average; Politics & Elections 14 markets, 15.8 points on average; Companies & Earnings 12 markets, 16.7 points on average; Economy & Fed 5 markets, 26.7 points on average
- Estimate stability since the last pass: batch 321 markets, median 5.0 points (worst 57.1); deep 3 markets, median 1.1 points (worst 2.1)
- Deep stage distance from the price: 8.4 points median over 11 markets with the price in the prompt; after the evidence audit 7.0 points, and 0% of them more than 25 points away. Measured on fallback-5, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 1454 rows, mean distance 21.3 points before the correction and 17.3 after, 80% clearing the 6-point bar before and 81% after; the fitted correction is estimate = 0.161 + 0.444 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 345 rows, mean distance 11.2 points before the correction and 10.6 after, 54% clearing the 6-point bar before and 61% after; the fitted correction is estimate = 0.060 + 0.795 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 1467 rows over 253 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 6 markets, 40 rows.
- Too few to read: 6 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 4b739c199bab
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Deep stage model: fallback (gemini-3.5-flash-lite) 10 calls, fallback-4 (gemini-3.5-flash-lite) 9 calls, fallback-5 (gemini-3.5-flash-lite) 9 calls, fallback-2 (gemini-3.5-flash-lite) 8 calls, fallback-3 (gemini-3.5-flash-lite) 8 calls, groq (openai/gpt-oss-120b) 6 calls, groq-2 (qwen/qwen3.8-27b) 4 calls
- The free tiers were rate limited 1 time in the deep stage; each time the key cooled for a minute and came back.
- Deep stage waiting: 23s spent waiting for a cooling free tier.
- Free tier limit: openrouter said «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c», openrouter-2 said «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c», groq said «Rate limit reached for model `openai/gpt-oss-120b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on tokens per minute (TPM): Limit 8», groq-2 said «Rate limit reached for model `qwen/qwen3.8-27b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on input tokens per minute (ITPM): Lim»
- Model keys today: fallback 75/450, fallback-2 74/450, fallback-3 74/450, fallback-4 73/450, fallback-5 59/450

Markets passing the filters, by category: Other 42, Geopolitics 26, Politics & Elections 16, Companies & Earnings 10, Sports 9, Crypto 7, Economy & Fed 4 (Other 42 of 114, 37%)
Whole feed, by category: Other 740, Sports 524, Politics & Elections 234, Geopolitics 224, Crypto 184, Companies & Earnings 121, Economy & Fed 73 (Other 740 of 2100, 35%)

Where the others went:
- Rules could not settle the question: 1
- No usable news: 3
- News search failed: 0
- News already priced in: 13
- Spread too wide: 2
- No order book: 0
- Order book could not be read: 0
- No article could be read: 4
- Model had no view: 11
- Model answer unusable: 0
- Model confidence too low: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- No dated news to judge it on: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- Two estimates disagreed: 0
- The two framings disagreed on the side: 3
- The second framing agreed but came in under the bar: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 1
- Adversary defeated the thesis: 0
- Edge too small after fees: 7
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

Not gates: model provider could not answer 2. Those markets were not judged, so they are not filters.

110 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 11 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary could not be reached, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2027\-01\-01 13:51 UTC \(21 hours old\); no call made this run\.
- The batch stage priced 400 of 907 visible markets: the ones settling soonest first, then the busiest books\.
- Batch estimates: 390 of 400 markets came back with a number in 16 batches \(largest 25, 259s of model time, 7 unanswered, 0 ids not asked for, 3 no view\)\. Batches that failed: 2 \(the answer was cut off before the array closed\)\.
- This pass ran 102 minutes after the last one, inside the 720\-minute floor, because 26 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 8 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.

## Closest call this run

Will Brighton & Hove Albion FC win on 2027\-01\-02? (Sports) stopped here: edge too small after fees.

## Markets that reached the high tier

2 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Brighton & Hove Albion FC win on 2027\-01\-02?](https://polymarket.com/market/epl-bri-mun-2027-01-02-bri) | YES | 55% | 62% | +7 | +5.4 | +82% | Edge too small after fees |
| [Brighton & Hove Albion FC vs\. Manchester United FC: Both Teams to Score](https://polymarket.com/market/epl-bri-mun-2027-01-02-btts) | YES | 65% | 67% | +2 | +1.1 | +54% | Edge too small after fees |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-02 08:53 UTC, 2 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2027-01-02 08:53 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- [Tesla Charging Network Logged 68 Million Sessions in Q4, Up 27% \- Tesla North](https://news.google.com/rss/articles/CBMigwFBVV95cUxOd2tHYzFwSXpLOUJFQ0l1SlF2d3RTX2JQRUZMWS1Mdmg4RXFjSWpJTnJHV1V3RmxpdnEydmhIWUtNZm1OODcwQ2ZWZThBeDdHSkhfRTZSWXl2Mld6RENRX0V2T2tBUHJoOUJJWXNqVDM3dTFtcUhXeUpGY2NlckY3c0VhSQ?oc=5) - Tesla North (2027\-01\-02); headline only

### Banks

**JPM** JPMorgan Chase
- [JPMorgan Chase TCPA Class Action Settlement Checks Mailed \- Top Class Actions](https://news.google.com/rss/articles/CBMiuwFBVV95cUxOanp1QXY2QkJHNWdSc1h5M3gwbjR0LWRVaGFZUkxUZDhIZHNXRUpCZVo1UjRVTEZLNkhmRFRGUVpkai1tWE8taWhYZm5UU1pNRnhMUFFCeWg3Ukw3OG9iRXlKbFFMc05wLUVaWHZjT2phZURCREYwd0l1eXNsRzJQSTMzaXExVm1ydVN5bUlEOWtMVzhrcGlfbHJUbHo1dlNsTUZkZzNidkVqZkt2NTEzck1UbVpaLXBPUWZj?oc=5) - Top Class Actions (2027\-01\-01); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Can Apple stock drift higher without a clear trend for NASDAQ:AAPL by chanceuponatrade \- TradingView](https://news.google.com/rss/articles/CBMioAFBVV95cUxQZ1Y3d1FBZTVmaERKcE5pWTQ0YVpvSVNiTGh2clhqNGdURDV0SDdmbHR4UEhhTi1GZ3ZNaHNURUNLaDVXNDBXOFZyYVJ1UU9QQWZNdncxZUk2SmVjZTBNUGEtUktNUWZEay1WYjVsV2N0THQ2OGsxOXp0YjdldnMyMkRNWEF2Vm9HUWg1NXFtdkVhZTVtbnA2NnNIcUFZa1RY?oc=5) - TradingView (2027\-01\-02); headline only

### Energy

**XOM** Exxon Mobil
- [The Dow Kicked Out Exxon in 2020 and Verizon in 2026\. Both Beat Their Replacements \- AOL\.com](https://news.google.com/rss/articles/CBMifkFVX3lxTFB1a1pPTkdrVmFlQm1VNGh3Z0VadmtMRl9yUXF1MHMwQTNnVktGUXJ2SjdrZ2FFVEJJT21Md3A1QnVHbllxVGdfRFE1ei0taHVvZTlId0gzckFUbFJ4TlBUVm42WmlKbG91OXJTVnlGNVRxSVRuR2w2SnVkR2wtdw?oc=5) - AOL\.com (2027\-01\-01); headline only

### Healthcare

**LLY** Eli Lilly
- [Eli Lilly offers new self\-paying Zepbound patie\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOWW1odThvWDBtWTF3YVNFR3NJYUtOWUtvY19MZWpaR3ZudHFFVjhXblVVa1locERoazNuR0hUcFotSUk4M1lsaFVVb0RNd2FUdF8tQTZ0OWpEbnpPMFFNRHlWM3JqYkdXbUlBTzVvaERxVVdoNDdQUU1HcEdHRzk3LXdkMmF0dm5HdS1Z?oc=5) - Pluang (2027\-01\-01); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Kasich\-Era Contracts Give Amazon \(NASDAQ: AMZN\), Meta \(NASDAQ: META\) And Alphabet \(NASDAQ: GOOGL\) Decades\-Long Ohio Tax Edge Over Rivals \- Foreign Policy Journal](https://news.google.com/rss/articles/CBMihgJBVV95cUxNRlhIV1c0aHROUlJ0T3pacHdxcGZBT3ZZdmRqU0hMT0ttV2ZMN0ZUZkhmWmhfcVIyMmF0blpTYVJTVHgxcVY3V2J2bTh6ejRPSVMzc1c4bFNzLURRcjFuT2N3V09QZV80QkxlX0lVLXdtQXZSMTFXRk5pYlBjYThlVUFraXRCR240UzBHbUFIZ2dwUkZnZ2dFeFZ5bVo2SjV4SW5oQ09iQ0NTamloYXRBQ1ZvelcxR3hxTDNkemxoTTgtd216NFkzYXRxVXhJWkFpM1RNbksxU2lhTlJhYTRWZWE3TlFfM1BiSTMyRjVsU0ZydFVvdER2YzR0RU9HNjRPajNCcHVR?oc=5) - Foreign Policy Journal (2027\-01\-02); headline only

**META** Meta
- **NEW** [Popular Meta Ray\-Ban smart glasses are back at their lowest price thanks to Amazon deal \- PC Guide](https://www.pcguide.com/deals/popular-meta-ray-ban-smart-glasses-are-back-at-their-lowest-price-thanks-to-amazon-deal/) - PC Guide (2027\-01\-02); article read
- **NEW** [Key facts: Meta reportedly aids age checks; AI reset after Llama 4; LeCun cites limits \- TradingView](https://www.tradingview.com/news/tradingview:fc41072ea9bcb:0-key-facts-meta-reportedly-aids-age-checks-ai-reset-after-llama-4-lecun-cites-limits/) - TradingView (2027\-01\-02); headline only

### Retail and cloud

**AMZN** Amazon
- [1 Reason to Buy Amazon Stock for the New Year \- Yahoo Finance](https://news.google.com/rss/articles/CBMilAFBVV95cUxNVHJGX0dsNG9iUmtSX29ObHd1TEh2NU1HSzcydWx3c1E2WlE2R0NWelBTOHhVbUtyd091ZHlUaEtfQVpITGRrRERMYzQ1RVAxYzVPUGx1alZ6b2JYdVRrRlNCVWtjdDBEYmhYYlVkMUt6LU1tYmwyV3AzUGJteW01Z0tjTnZuME5ZN0Q5VkFCNzhuSTF2?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Key facts: NVIDIA Blackwell sales to China face ban; commitments disclosed; revenue rose \- TradingView](https://www.tradingview.com/news/tradingview:dab3a67c2108c:0-key-facts-nvidia-blackwell-sales-to-china-face-ban-commitments-disclosed-revenue-rose/) - TradingView (2027\-01\-02); headline only
- **NEW** [2027 Nvidia Forecast Hinges on AI Spending and Margin Recovery \- FXEmpire](https://news.google.com/rss/articles/CBMiswFBVV95cUxNbWphaFc5ckJvR2toVG5Zb1FhVG5NcW9QMnNrQW14UFhRRk1YNHBFZzBpbURSUTdoZlNwdkpVRFNIZlFzSlE1a2xINUpwcU11LUl4VGkzYjF3ckFZR0xhVmNnRkFNcURSRGMtS3dhaXdmTkdzZnVtQWk2R2hlc0ctYWJ0SExVMTJQeHprdWFGeTRpWTJDQkt1TEpocjNOUmtqVXFONWNWaGFRbGNUX0g0QVQwWQ?oc=5) - FXEmpire (2027\-01\-02); headline only

### Software

**MSFT** Microsoft
- **NEW** [Key facts: Microsoft joins NY AI law; extends EEA updates; German PCs run older Windows \- TradingView](https://www.tradingview.com/news/tradingview:894c60a17859e:0-key-facts-microsoft-joins-ny-ai-law-extends-eea-updates-german-pcs-run-older-windows/) - TradingView (2027\-01\-02); headline only
- **NEW** [Dan Ives Says Microsoft Is The ‘Most Underrated’ Big Tech Stock, Sees Shares Soaring Over 53% To $700 \- TradingView](https://news.google.com/rss/articles/CBMi7gFBVV95cUxQSkdXTjJCSGxubGZJVTRpR29VZTJSRmlERnljWDdRX01yNWJaWm1vb0EtTHVBUFREb2xmZDBqSEthNTVBUzJac09YUnJfejhuMWtoOWV4V2VaaHQ0RE1PTENPaWZseUg4ZW1LWkJtY3lRTUk5NkxKMkMyMmY1R25Ed2IzeHZLUjdQcGx2NHlQQlRKRWZ5XzRoYnJmOGJiMlByWHFTaUtwREJpSHRKS2RzV3pBdXhZbFpqR3ZraFFOSnJvdGdST1hBN3ZTeUhCbm9CZ0xrdENQTEJsZ0hOS25IMkRjcjlnU2VhZ1VhNnZn?oc=5) - TradingView (2027\-01\-02); headline only

Company watch: 10 companies, 14 stories, cached from the last check, 0 model calls.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 2 | 0.0% | 0.6078 | -100.0% | baseline |
| v1-current: current rules | edge >= 0.06 | 1 | 100.0% | 0.4191 | +257.1% | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 4228 model calls and 34381 seconds over 155 runs for 3 findings - 1409.3 calls and 11460.3 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 120. Resolved since: 2.

Over 2 resolved drops that had a market price to compare against: model Brier 0.5969, market Brier 0.6078. The model was closer than the price in 1 of them.

The dropped candidates were, on average, better forecast than the market price. That is a reason to look at which gate is being too strict, not a reason to remove a gate on its own.

- Edge too small after fees: 2 resolved drops, model closer than the price in 1 of 2.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

87 entries: 83 open, 4 settled. Right 2 of 4 (50%), Brier 0.4054 against the price's 0.4658, average return +58.7% a side.
- 11 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 2/3 = 67% (+138.1% a side), HIGH 0/1 = 0% (-100.0% a side)

By category: Crypto 0/2 = 0% (-100.0% a side), Geopolitics 2/2 = 100% (+376.2% a side)

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 702
- Model had no view: 488
- Edge too small after fees: 200
- Spread too wide: 104
- The news search failed (rate limit or network): 99
- No news found: 55
- The two framings disagreed on the side: 55
- No reason given for the market being wrong: 47
- No article could be read: 47
- Blind estimate with no dated reason: 44
- Rules too vague to settle the question: 42
- The three samples spread more than 10 points: 28
- Adversary defeated the thesis: 26
- Too far from the market to recommend: 15
- The second framing agreed but came in under the bar: 12
- Question date contradicts the resolution date: 11
- Book could not fill the stake: 10
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 56. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-02 10:48 UTC

Picks made: 2
Resolved: 0
Still open: 2
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

No suggestion has resolved yet, so there is no score. The measurement record above has scored 4 markets; suggestions are what this section scores.
That is not evidence either way. Come back after a few weeks.

### The bot's own record: still running

0 resolved suggestions so far, which is too few to judge the record on. It is read from 8.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.

### The baseline

The price on the same kind of market: 0.1709 Brier over 12 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
