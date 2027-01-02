# Polymarket suggestions

Updated: 2027-01-02 16:47 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 18 two-sided pairs and 73 multi-outcome sets.
- Markets: 2,062 open markets listed, 168 passed the hard filters (78 distinct events after collapsing 90 duplicate markets of the same event), 18 reached the full analysis.
- Companies: 10 watched companies, 15 stories, 14 new stories since the last check.
- Closest call: Will Red Star FC win on 2027\-01\-02? (stopped because the edge was too small after fees).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 64.7 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 120 minutes. Across 12 markets it looked at, and 3,181 120-minute windows in their price paths, the YES price moved a median of 0.0 points in 120 minutes, and moved at least the 6 points it needs as a minimum edge in 57 of 3,181 (1.8%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 115.7 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12
- Price paths with a hole in them: 2 of 12 (largest 60.8h) - a stop could have fired inside one

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 18 two-sided pairs and 73 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-02 16:37 UTC
- Previous completed run: 2027-01-02 14:46 UTC (110 minutes before this one)
- Telegram: sent.
- Open markets listed: 2062
- Markets passing the hard filters: 168
- Market feed health: ok (2062 of 2062 markets well formed)
- Duplicate markets of the same event: 90
- Markets selected for the deep analysis: 23
- Markets that reached the deep analysis: 18
- Resolution windows: 11 markets within 48 hours of resolution; 11 of them reached the deep analysis (10 were added to the pool to get there)
- Model calls spent: 57 (ceiling 890)
- Markets the deep stage analysed: 17 (ceiling 110)
- Dated news against a dated reason: 17 deep rows had dated news, 3 of them named a dated event; 0 had none, 0 of them named one anyway.
- Picks taken: 0
- Measurement funnel: 14 sides priced, 14 inside the 15-85 band, 4 at the 6-point gap, 3 at the 6-point edge, 2 recorded
- Distance from the price: the batch stage 10.9 points on average over 14 markets, the deep stage 4.6 over 14 markets of the 17 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 151 markets, 12.7 points on average; Other 93 markets, 18.8 points on average; Crypto 34 markets, 26.9 points on average; Geopolitics 34 markets, 20.6 points on average; Politics & Elections 14 markets, 15.8 points on average; Companies & Earnings 12 markets, 16.7 points on average; Economy & Fed 5 markets, 26.7 points on average
- Estimate stability since the last pass: batch 262 markets, median 3.6 points (worst 68.6); deep 4 markets, median 7.0 points (worst 7.1)
- Deep stage distance from the price: 2.8 points median over 14 markets with the price in the prompt; after the evidence audit 3.7 points, and 0% of them more than 25 points away. Measured on fallback-3, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 1482 rows, mean distance 21.2 points before the correction and 17.3 after, 80% clearing the 6-point bar before and 81% after; the fitted correction is estimate = 0.160 + 0.448 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 358 rows, mean distance 10.9 points before the correction and 10.3 after, 52% clearing the 6-point bar before and 59% after; the fitted correction is estimate = 0.060 + 0.797 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 1497 rows over 258 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 7 markets, 45 rows.
- Too few to read: 7 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 20625f0ad0fc
- Model provider: fallback-3 (gemini-3.5-flash-lite), because the primary refused
- Deep stage model: groq-2 (qwen/qwen3.8-27b) 10 calls, groq (openai/gpt-oss-120b) 6 calls, fallback (gemini-3.5-flash-lite) 5 calls, fallback-2 (gemini-3.5-flash-lite) 5 calls, fallback-4 (gemini-3.5-flash-lite) 5 calls, fallback-5 (gemini-3.5-flash-lite) 5 calls, fallback-3 (gemini-3.5-flash-lite) 4 calls
- The free tiers were rate limited 4 times in the deep stage; each time the key cooled for a minute and came back.
- Deep stage waiting: 18s spent waiting for a cooling free tier.
- Free tier limit: openrouter said «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c», openrouter-2 said «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c», groq said «Rate limit reached for model `openai/gpt-oss-120b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on tokens per minute (TPM): Limit 8», groq-2 said «Rate limit reached for model `qwen/qwen3.8-27b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on input tokens per minute (ITPM): Lim»
- Model keys today: fallback 121/450, fallback-2 119/450, fallback-3 119/450, fallback-4 116/450, fallback-5 102/450

Markets passing the filters, by category: Other 21, Geopolitics 17, Politics & Elections 14, Sports 9, Crypto 8, Companies & Earnings 7, Economy & Fed 2 (Other 21 of 78, 27%)
Whole feed, by category: Sports 756, Other 559, Politics & Elections 218, Geopolitics 197, Crypto 175, Companies & Earnings 97, Economy & Fed 60 (Other 559 of 2062, 27%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 5
- Spread too wide: 0
- No order book: 0
- Order book could not be read: 0
- No article could be read: 1
- Model had no view: 3
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- No dated news to judge it on: 0
- Its answer is a live datum no article supplies: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- Two estimates disagreed: 0
- The two framings disagreed on the side: 2
- The second framing agreed but came in under the bar: 1
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 11
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

91 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 4 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2027\-01\-02 14:36 UTC \(2 hours old\); no call made this run\.
- The batch stage priced 400 of 806 visible markets: the ones settling soonest first, then the busiest books\.
- Batch estimates: 355 of 400 markets came back with a number in 16 batches \(largest 25, 204s of model time, 0 unanswered, 0 ids not asked for, 45 no view\)\.
- This pass ran 111 minutes after the last one, inside the 720\-minute floor, because 11 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 2 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.

## Closest call this run

Will Red Star FC win on 2027\-01\-02? (Sports) stopped here: edge too small after fees.

## Markets that reached the high tier

7 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Red Star FC win on 2027\-01\-02?](https://polymarket.com/market/fr2-raf-rst-2027-01-02-rst) | NO | 65% | 67% | +2 | +0.7 | +54% | Edge too small after fees |
| [Will AC Monza vs\. AC Milan end in a draw?](https://polymarket.com/market/sea-mon-mil-2027-01-02-draw) | NO | 74% | 77% | +3 | +2.2 | +35% | Edge too small after fees |
| [Will Georgia Bulldogs win the 2027 CFP National Championship?](https://polymarket.com/market/will-georgia-bulldogs-win-the-2027-cfp-national-championship) | NO | 44% | 50% | +6 | +4.4 | +127% | Edge too small after fees |
| [AFC Bournemouth vs\. Aston Villa FC: Both Teams to Score](https://polymarket.com/market/epl-bou-ast-2027-01-02-btts) | YES | 63% | 63% | +0 | -1.0 | +59% | Edge too small after fees |
| [RCD Espanyol de Barcelona vs\. FC Barcelona: Both Teams to Score](https://polymarket.com/market/lal-esp-bar-2027-01-02-btts) | YES | 59% | 59% | +0 | -0.9 | +70% | Edge too small after fees |
| [Will USL Dunkerque win on 2027\-01\-02?](https://polymarket.com/market/fr2-usd-usb-2027-01-02-usd) | YES | 35% | 43% | +8 | +7.3 | +186% | The second framing agreed but came in under the bar |
| [Will Mirra Andreeva win the 2027 Women's Australian Open?](https://polymarket.com/market/will-mirra-andreeva-win-the-2027-womens-australian-open) | NO | 81% | 83% | +2 | +1.3 | +24% | Edge too small after fees |

## Result

Nothing worth taking today.

## Companies and sectors

Checked 2027-01-02 16:47 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla Reports Record Quarterly, Annual Deliveries, Easily Beating Views \- Investor's Business Daily](https://www.investors.com/news/tesla-deliveries-quarterly-annual-deliveries-2026-tsla-stock/) - Investor's Business Daily (2027\-01\-02); article read
- **NEW** [Tesla says sold record number of vehicles worldwide in 2026 \- Gulf Today](https://www.gulftoday.ae/business/2027/01/02/tesla-says-sold-record-number-of-vehicles-worldwide-in-2026) - Gulf Today (2027\-01\-02); article read, partial

### Banks

**JPM** JPMorgan Chase
- [JPMorgan billionaire Jamie Dimon among Wall Street bosses unlocking $3\.2 billion stock awards \- Billionaires\.Africa](https://news.google.com/rss/articles/CBMi0gFBVV95cUxNVWVwaTl0bHFJaGkzbHlTWEo4ZHZUWVVQR0hQeTBNYkU5MHNyRDdwbW9NLWJZUW96TmlMbkFEWFJLY1VJdk5lOHNxRGFTSUZET2ZkR0lBclEyM3pNbjZrdVZQNTJfWGJ3dW9DZnViejZsc2xNbV85UHJDcFBFWXdGUVJGNlg4ZkM0R3habVlndFpwWXBGUEZPdFhzX3JwaG1OOXB5OTVRb2pNaWZMRDB0RUluVmt6WnV5WVF1YkhpSWpMUlZiSHhMZzdxYXlsVW9PV2c?oc=5) - Billionaires\.Africa (2027\-01\-02); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple \(AAPL\): One 1980 Share Is 224 Shares, Worth $75,562 \- FourWeekMBA](https://news.google.com/rss/articles/CBMiUEFVX3lxTE8xdWZxNmNrZnl5dVBrdjY0d1pYaTd1ZDJ3dHlsTjZOemdrRW1EdkRjQ2t6Sk9rLU9qcVRVZU1DenU2b2JxMk9FOGxZS2h4eS02?oc=5) - FourWeekMBA (2027\-01\-02); headline only
- **NEW** [Berkshire’s Portfolio Is Concentrated in 5 Stocks, but Apple May Be Its Best Buy for 2027 \- SSBCrack](https://news.google.com/rss/articles/CBMitAFBVV95cUxPN1hPMWtDMFRuOEJjaWtZTmtZWmJxaHZJVFdBNHpIZ3F5YkxzQ1dxWmJzUVJ2WUNGVzZVSTNLeVd2dF9ZckZkcFhkUHJrSGl6bEwxX1NIWHJNejdUS3g2OUNZVzNpZFVCMTQwWTJacnJEYnF1YXRjTHhiSjU0UjJqYU5PUllUREJXQUcxYTZfOXphLU0yeHZpSGRqS01tVDdrZmR3M3BRUGI3bFJMdE9Bc3NyZEU?oc=5) - SSBCrack (2027\-01\-02); headline only

### Energy

**XOM** Exxon Mobil
- **NEW** [The Dow Kicked Out Exxon in 2020 and Verizon in 2026\. Both Beat Their Replacements \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMiwwFBVV95cUxQSVBPWnZmczJoeHk2VTZIdXNnU3MzM1RpLUhmSXdnZWxDT2pEaVd6SW1MMURWbVVPb1FILTJxOTBWVmRPUThGV21MQkdUNW11UVVvN2hxZURXWXU5MERuR2NUczZyTXlVblVCc09QNnE4eFBlX3JWenJlV0o2TXJZVnZQQnhDaFlCWGdYQTVEb2hxU0V0bGdjUzhvamctWTE2eTY1X1IwZXBwdVVaU3EtazZfN3pDMElJRVdQTEpOSFFzdXM?oc=5) - 24/7 Wall St\. (2027\-01\-01); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet \(GOOGL\) Needs $142\.7B for Its First $500B Year \- FourWeekMBA](https://news.google.com/rss/articles/CBMilgFBVV95cUxPYWF5Y0VGcUpBZHBhTWRneWNFZGFfOTdhcXJ1ckVESVRyRHlVRXUwX21fU2w5MWJRWlIzUnc2allfZVNqZFZiMkx0V0NrWGlNaTlhVFhRalFORlQyNnlXX25PMW1MRDBudHM3eEdDVWI3Mk1iWTYtMG5jMXFsTDFuTXpEV21SWGNMM2w0OFZSTktzbEs3cHc?oc=5) - FourWeekMBA (2027\-01\-02); headline only

**META** Meta
- **NEW** [Meta Money, Declining Enrollment Issues District 24 Legislators Will Take To Upcoming Session \- KCCR\-AM](https://www.kccrradio.com/2027/01/02/meta-money-declining-enrollment-issues-district-24-legislators-will-take-to-upcoming-session/) - KCCR\-AM (2027\-01\-02); article read
- **NEW** [Meta \(META\) Outlook: $14\.6B More Sales, No More Profit \- FourWeekMBA](https://news.google.com/rss/articles/CBMikwFBVV95cUxOOEdYRlJGR1I1c0lxZmRMeVlTQnByRkIyNHkyNGVrSlJsUUFJZTg0TF81eTNiR2dXa2RNclZhVFFMUDJ5OUpmVnNBQThYMTY5eE9wUzhKQmxUNU5oQnA2UkJzN1BtZ1BDTTZCWEdTY3VtUkp2czVYRTB2X2J1Znl3cTktRHlRQ1NKcjc4Q1dLeWRDQVk?oc=5) - FourWeekMBA (2027\-01\-02); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [She Spends $45,000 on Amazon in Six Months Getting Ready to Apply for Medicaid at 79\. Her Receipts Show Only Totals, and That Delays Her Nursing Home Coverage \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMirgJBVV95cUxNMjZYOHFBNE9XU3NIbGxBcGlNNG0tQlE0ZkNsM2VpWFBiQ2MybldlcW9OZTR2MWU1RFlGSzF0WHRKMVdKOWFnMkt3TVJKMWh1clNzdXFONmtjNndqZTh5dlFHR211TUJMNHRQdXItQ3Jhdmk5RjJRQUVMcVpzWlVVcHhHX0lmM3hIcXdKZkRLZXdFUDhkWWVXR1BvNC1iWThQdjNIMlVhdG1HOEw0MDYtYXZ2Z0R0bmk2NHNiOFZpbFhVYVdzaE9DRDF0QVQya0JVVDdwLUdfamNkei1nNkZWNEVkckFjQmxEX0Zybk5tSjcyWUtuTUVuVWFaUlN3SmN2YjBDNkVaX001VFR1cUVzRFF5WmhzSUNtUTdSZ0tRcUhaWjVETlA2XzJOM2h1Zw?oc=5) - 24/7 Wall St\. (2027\-01\-02); headline only
- **NEW** [Goldman Sees Amazon’s AWS AI Sales Nearly Quintupling to $137 Billion by 2028 \- Yahoo Finance](https://news.google.com/rss/articles/CBMilAFBVV95cUxPLVRVVTZ2amt2NklOdWYxNGRqR1JWRlU1azB3VWtUeTRIUzl5LVZYR3ppMFlESE9iZjRhZ0pVSnRzZVJNVGpjSGQ3TjVyaUlWUVoxeTdwUDlyaVlpdTViQXBici1iSllGbEVaUURCaVpYVklZOFVRLW9MYTE4Qzd3dDZzRFdjTXlEeW16X3cxa1l3bFdX?oc=5) - Yahoo Finance (2027\-01\-02); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [At CES 2027, all eyes will be on Nvidia and Jensen Huang \- GamesBeat](https://gamesbeat.com/at-ces-2027-all-eyes-will-be-on-nvidia-and-jensen-huang/) - GamesBeat (2027\-01\-02); article read

### Software

**MSFT** Microsoft
- **NEW** [Microsoft’s Cheaper AI Security Model Has a Catch Its Tests Revealed \- ProPakistani](https://news.google.com/rss/articles/CBMipgFBVV95cUxOV3ZLZjNleUNpY1lzbFBhTnVmY2E3UGllYmpPX1NrcGlxbG1JcVp4ZHRraXlCWjV4LUctQkhaNm10NDBWN0l4YlB2Ykw3eFNUTWNYbnkxQkxYUGRiM3pEZi1ZbFY2NDFpNWVLVEMzWnV5U00tMmFWd1MyM1NGS0RLNUZoQkZSVGh0cDVXOW9QN1E2aGo0MWlaR251M1ZiX0NMRERIVjFR0gGrAUFVX3lxTE5SdmhyZDZfM1REblNNSWpTYmZIM2VpalRXenV2SUF1N0hwRjlRbkpDNVRGYzktVGh0UnJ3a2Q5bmZ3Z2tqelAyQVJLMzBmam82MXFPUGt2elNNMENjNjR4RHhLWVhwWmVsVHlsQ3ZoZlJjZ193US1vdUtQUWxVYm4zZ0U2Sm15bWlXWEtNRGZwdm9iN19VUUtJTjk1NFNKMkdZbmtsTGpUbGQ3NA?oc=5) - ProPakistani (2027\-01\-02); headline only
- **NEW** [Microsoft targets a scalable quantum computer b\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMiiwFBVV95cUxQeUpERVB3Y2xOZ3VyOU1kXzBVSkVJQ0FjTTdPVGJRbWhsazVYbnMzSHFGanFfelU4LWtNTW5VV2pMVFdFQ2NLR2x6VmpJRVZDTHRuRDI1SkluamZMTHczX21CZ0NVdUE3elFZcHRoRWhQcjg0Uk05OW15cTNMT3Q5d1BxakI5bkM5VUFF?oc=5) - Pluang (2027\-01\-02); headline only

Company watch: 10 companies, 15 stories, 14 new since the last check, 1 model call.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 14 | 57.1% | 0.2597 | -11.1% | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 4470 model calls and 36296 seconds over 158 runs for 3 findings - 1490.0 calls and 12098.7 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 120. Resolved since: 23.

Over 23 resolved drops that had a market price to compare against: model Brier 0.2507, market Brier 0.2419. The model was closer than the price in 17 of them.

The dropped candidates were not better than the market price, so on this evidence the gates were not throwing away an edge.

- Edge too small after fees: 20 resolved drops, model closer than the price in 15 of 20.
- No reason given for the market being wrong: 2 resolved drops, model closer than the price in 2 of 2.
- Adversary defeated the thesis: 1 resolved drop, model closer than the price in 0 of 1.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

93 entries: 88 open, 5 settled. Right 2 of 5 (40%), Brier 0.4128 against the price's 0.4159, average return +19.0% a side.
- 11 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 2/3 = 67% (+138.1% a side), HIGH 0/2 = 0% (-100.0% a side)

By category: Crypto 0/2 = 0% (-100.0% a side), Geopolitics 2/2 = 100% (+376.2% a side), Sports 0/1 = 0% (-100.0% a side)

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 694
- Model had no view: 492
- Edge too small after fees: 232
- Spread too wide: 111
- The news search failed (rate limit or network): 99
- The two framings disagreed on the side: 62
- No news found: 58
- No article could be read: 51
- No reason given for the market being wrong: 46
- Blind estimate with no dated reason: 46
- Rules too vague to settle the question: 42
- The three samples spread more than 10 points: 28
- Adversary defeated the thesis: 25
- Too far from the market to recommend: 15
- The second framing agreed but came in under the bar: 14
- Question date contradicts the resolution date: 4
- Its answer is a live datum no article supplies: 2
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 1.

Not gates: the model provider could not answer 56. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 8 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-02 16:47 UTC

Picks made: 2
Resolved: 0
Still open: 2
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

No suggestion has resolved yet, so there is no score. The measurement record above has scored 5 markets; suggestions are what this section scores.
That is not evidence either way. Come back after a few weeks.

### The bot's own record: still running

0 resolved suggestions so far, which is too few to judge the record on. It is read from 8.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.

### The baseline

The price on the same kind of market: 0.1621 Brier over 14 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
