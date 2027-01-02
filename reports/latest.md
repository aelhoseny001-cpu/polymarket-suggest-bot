# Polymarket suggestions

Updated: 2027-01-02 04:00 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 59 two-sided pairs and 76 multi-outcome sets.
- Markets: 2,084 open markets listed, 208 passed the hard filters (112 distinct events after collapsing 96 duplicate markets of the same event), 59 reached the full analysis.
- Companies: 10 watched companies, 14 stories, 9 new stories since the last check.
- Closest call: Will Ethereum dip to $1,500 December 28\-January 3? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 60.1 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 120 minutes. Across 12 markets it looked at, and 3,192 120-minute windows in their price paths, the YES price moved a median of 0.0 points in 120 minutes, and moved at least the 6 points it needs as a minimum edge in 0 of 3,192 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 77.7 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12
- Price paths with a hole in them: 1 of 12 (largest 18.3h) - a stop could have fired inside one

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 59 two-sided pairs and 76 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-02 02:47 UTC
- Previous completed run: 2027-01-01 22:31 UTC (256 minutes before this one)
- Telegram: sent.
- Open markets listed: 2084
- Markets passing the hard filters: 208
- Market feed health: 2083 of 2084 markets well formed, and nothing recorded a problem: the count is what the record shows.
- Duplicate markets of the same event: 96
- Markets selected for the deep analysis: 105
- Markets that reached the deep analysis: 59
- Resolution windows: 38 markets within 48 hours of resolution; 23 of them reached the deep analysis (29 were added to the pool to get there)
- Model calls spent: 162 (ceiling 890)
- Markets the deep stage analysed: 57 (ceiling 110)
- Dated news against a dated reason: 57 deep rows had dated news, 5 of them named a dated event; 0 had none, 0 of them named one anyway.
- Picks taken: 0
- Measurement funnel: 23 sides priced, 23 inside the 15-85 band, 8 at the 6-point gap, 6 at the 6-point edge, 5 recorded
- Distance from the price: the batch stage 15.6 points on average over 19 markets, the deep stage 6.0 over 23 markets of the 57 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 102 markets, 13.6 points on average; Other 75 markets, 20.1 points on average; Geopolitics 33 markets, 20.0 points on average; Crypto 20 markets, 29.5 points on average; Politics & Elections 13 markets, 16.6 points on average; Companies & Earnings 12 markets, 16.7 points on average; Economy & Fed 5 markets, 26.7 points on average
- Estimate stability since the last pass: batch 329 markets, median 9.4 points (worst 77.0); deep 4 markets, median 3.7 points (worst 14.3)
- Deep stage distance from the price: 4.9 points median over 23 markets with the price in the prompt; after the evidence audit 4.9 points, and 0% of them more than 25 points away. Measured on fallback, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 1374 rows, mean distance 21.5 points before the correction and 17.5 after, 80% clearing the 6-point bar before and 82% after; the fitted correction is estimate = 0.160 + 0.446 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 331 rows, mean distance 11.3 points before the correction and 10.8 after, 54% clearing the 6-point bar before and 62% after; the fitted correction is estimate = 0.061 + 0.794 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 1387 rows over 237 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 6 markets, 40 rows.
- Too few to read: 6 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 61c2ca3bca07
- Model provider: fallback (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 25/450, fallback-2 24/450, fallback-3 24/450, fallback-4 24/450, fallback-5 24/450

Markets passing the filters, by category: Other 39, Geopolitics 27, Politics & Elections 17, Sports 12, Crypto 8, Companies & Earnings 6, Economy & Fed 3 (Other 39 of 112, 35%)
Whole feed, by category: Other 748, Sports 550, Politics & Elections 214, Geopolitics 207, Crypto 184, Companies & Earnings 117, Economy & Fed 64 (Other 748 of 2084, 36%)

Where the others went:
- Rules could not settle the question: 4
- No usable news: 4
- News search failed: 0
- News already priced in: 26
- Spread too wide: 12
- No order book: 0
- Order book could not be read: 0
- No article could be read: 2
- Model had no view: 32
- Model answer unusable: 0
- Model confidence too low: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- No dated news to judge it on: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- The three samples spread past the bar, so the pick was dropped: 4
- Two estimates disagreed: 0
- The two framings disagreed on the side: 2
- The second framing agreed but came in under the bar: 1
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 1
- Edge too small after fees: 17
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

Not gates: model provider could not answer 2. Those markets were not judged, so they are not filters.

96 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 14 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary refused every call, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2027\-01\-01 13:51 UTC \(13 hours old\); no call made this run\.
- Batch estimates: 479 of 721 markets came back with a number in 29 batches \(largest 25, 3568s of model time, 181 unanswered, 0 ids not asked for, 61 no view\)\. Batches that failed: 18 \(the answer was cut off before the array closed\)\.
- This pass ran 256 minutes after the last one, inside the 720\-minute floor, because 38 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 23 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.

## Closest call this run

Will Ethereum dip to $1,500 December 28\-January 3? (Crypto) stopped here: adversary defeated the thesis.

## Markets that reached the high tier

12 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Sunderland AFC win on 2027\-01\-02?](https://polymarket.com/market/epl-sun-hul-2027-01-02-sun) | YES | 48% | 49% | +1 | +0.2 | +108% | Edge too small after fees |
| [Will Hull City AFC win on 2027\-01\-02?](https://polymarket.com/market/epl-sun-hul-2027-01-02-hul) | NO | 79% | 80% | +1 | -0.1 | +27% | Edge too small after fees |
| [Will ACF Fiorentina win on 2027\-01\-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-fio) | NO | 73% | 79% | +6 | +4.9 | +37% | Edge too small after fees |
| [Will Liverpool FC win on 2027\-01\-02?](https://polymarket.com/market/epl-liv-cov-2027-01-02-liv) | YES | 80% | 86% | +6 | +5.2 | +25% | Edge too small after fees |
| [Will Brentford FC win on 2027\-01\-02?](https://polymarket.com/market/epl-bre-cry-2027-01-02-bre) | YES | 63% | 65% | +2 | +0.6 | +59% | Edge too small after fees |
| [Will Club Atlético de Madrid win on 2027\-01\-02?](https://polymarket.com/market/lal-ray-mad-2027-01-02-mad) | YES | 59% | 60% | +1 | +0.2 | +70% | Edge too small after fees |
| [Brighton & Hove Albion FC vs\. Manchester United FC: Both Teams to Score](https://polymarket.com/market/epl-bri-mun-2027-01-02-btts) | YES | 64% | 65% | +1 | -0.2 | +56% | Edge too small after fees |
| [Will Brock Purdy win the 2026 NFL MVP?](https://polymarket.com/market/will-brock-purdy-win-the-2026-nfl-mvp) | NO | 37% | 43% | +6 | +4.9 | +170% | Edge too small after fees |
| [Will Brighton & Hove Albion FC win on 2027\-01\-02?](https://polymarket.com/market/epl-bri-mun-2027-01-02-bri) | YES | 55% | 58% | +3 | +1.3 | +82% | Edge too small after fees |
| [Miguel Díaz\-Canel out as leader of Cuba by March 31, 2027?](https://polymarket.com/market/miguel-diaz-canel-out-as-leader-of-cuba-by-march-31-2027) | YES | 24% | 29% | +5 | +5.3 | +317% | Edge too small after fees |
| [US\-Iran Hormuz Agreement by March 31, 2027?](https://polymarket.com/market/us-iran-hormuz-agreement-by-march-31-2027) | NO | 78% | 90% | +12 | +11.7 | +28% | The three samples spread more than 10 points |
| [Will Ethereum dip to $1,500 December 28\-January 3?](https://polymarket.com/market/will-ethereum-dip-to-1500-december-28-january-3-2027) | NO | 44% | 60% | +16 | +16.1 | +127% | Adversary defeated the thesis |

## Result

Nothing worth taking today.

## Companies and sectors

Checked 2027-01-02 04:00 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla Charging Network Logged 68 Million Sessions in Q4, Up 27% \- Tesla North](https://news.google.com/rss/articles/CBMigwFBVV95cUxOd2tHYzFwSXpLOUJFQ0l1SlF2d3RTX2JQRUZMWS1Mdmg4RXFjSWpJTnJHV1V3RmxpdnEydmhIWUtNZm1OODcwQ2ZWZThBeDdHSkhfRTZSWXl2Mld6RENRX0V2T2tBUHJoOUJJWXNqVDM3dTFtcUhXeUpGY2NlckY3c0VhSQ?oc=5) - Tesla North (2027\-01\-02); headline only
- **NEW** [Tesla's Optimus Gen 3 Is Finally Here\. Why It Could Be a $220 Billion Game Changer\. \-\- Barrons\.com \- Moomoo](https://news.google.com/rss/articles/CBMikgFBVV95cUxOWlBIOVhOVXdVcVJCYzlHdlVNcm5RSHBCV3VfakZmajBQVmExbXFObm11X1lJRklxX3pGVVFuNEkzSDhiZmUwbDN0YTJoT0Etbi1VR3ZJb3BnQVl0eFRpNFppX3VoZWI5OTItM1k4VmJaYVdlQzhrdkpCMVNQbG1va1ZzSGNzSFVDeUN4RVBwclZoZw?oc=5) - Moomoo (2027\-01\-01); headline only

### Banks

**JPM** JPMorgan Chase
- [JPMorgan Chase TCPA Class Action Settlement Checks Mailed \- Top Class Actions](https://news.google.com/rss/articles/CBMiuwFBVV95cUxOanp1QXY2QkJHNWdSc1h5M3gwbjR0LWRVaGFZUkxUZDhIZHNXRUpCZVo1UjRVTEZLNkhmRFRGUVpkai1tWE8taWhYZm5UU1pNRnhMUFFCeWg3Ukw3OG9iRXlKbFFMc05wLUVaWHZjT2phZURCREYwd0l1eXNsRzJQSTMzaXExVm1ydVN5bUlEOWtMVzhrcGlfbHJUbHo1dlNsTUZkZzNidkVqZkt2NTEzck1UbVpaLXBPUWZj?oc=5) - Top Class Actions (2027\-01\-01); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple \(AAPL\) Stock Could Be 31% Overvalued After Memory Cost Warning \- Yahoo Finance](https://news.google.com/rss/articles/CBMilAFBVV95cUxQU0V6cGl3dkFpbWJmdFpWeFpEUlczUm1lLVNGMzlhU2VWbVZfZ1Q2MkJEcDFSTG9sV0lXa3RqTURuTHUxRzB3Vm1QeUpQaE5FbktzR1E3aG5rd3ZHRDJ0aHMtQktYNHFTdjNYc1YyWUQwZ3dtVTMtSVNJZ1VwMm4ya3J3YjZpSDF5VFA1QTNMMUd6cjFi?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### Energy

**XOM** Exxon Mobil
- [The Dow Kicked Out Exxon in 2020 and Verizon in 2026\. Both Beat Their Replacements \- AOL\.com](https://news.google.com/rss/articles/CBMifkFVX3lxTFB1a1pPTkdrVmFlQm1VNGh3Z0VadmtMRl9yUXF1MHMwQTNnVktGUXJ2SjdrZ2FFVEJJT21Md3A1QnVHbllxVGdfRFE1ei0taHVvZTlId0gzckFUbFJ4TlBUVm42WmlKbG91OXJTVnlGNVRxSVRuR2w2SnVkR2wtdw?oc=5) - AOL\.com (2027\-01\-01); headline only

### Healthcare

**LLY** Eli Lilly
- [Eli Lilly offers new self\-paying Zepbound patie\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOWW1odThvWDBtWTF3YVNFR3NJYUtOWUtvY19MZWpaR3ZudHFFVjhXblVVa1locERoazNuR0hUcFotSUk4M1lsaFVVb0RNd2FUdF8tQTZ0OWpEbnpPMFFNRHlWM3JqYkdXbUlBTzVvaERxVVdoNDdQUU1HcEdHRzk3LXdkMmF0dm5HdS1Z?oc=5) - Pluang (2027\-01\-01); headline only
- [Eli Lilly Closes Lower on Wall Street amid Mild Pullback \- 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTFAxNFBSOUFDbXZHWEI4NXRHS0ZBVHRoNDV1YzRjZ2d6NDFHODhVdGl2WVl1R0RlOFlLdWtseXNxanh0SndwTjRTSDJpb2YtTmZFT2phQ1Z4RWRuYWV1SV9OM2xB?oc=5) - 재경일보 (2027\-01\-01); headline only

### Internet and advertising

**META** Meta
- **NEW** [Arm Stock Jumps 16% on Meta Muse, CPU Link Unproven \- shattered\.io](https://shattered.io/arm-stock-jumps-16-percent-meta-muse-agi-cpu-rally-link-unproven-jan-2/) - shattered\.io (2027\-01\-02); article read
- **NEW** [Meta Scam Ad Case: Discovery Opens, $2\.5B Alleged Losses \- shattered\.io](https://shattered.io/meta-scam-ad-lawsuit-discovery-california-2-5-billion-jan-2/) - shattered\.io (2027\-01\-02); article read

### Retail and cloud

**AMZN** Amazon
- **NEW** [1 Reason to Buy Amazon Stock for the New Year \- Yahoo Finance](https://news.google.com/rss/articles/CBMilAFBVV95cUxNVHJGX0dsNG9iUmtSX29ObHd1TEh2NU1HSzcydWx3c1E2WlE2R0NWelBTOHhVbUtyd091ZHlUaEtfQVpITGRrRERMYzQ1RVAxYzVPUGx1alZ6b2JYdVRrRlNCVWtjdDBEYmhYYlVkMUt6LU1tYmwyV3AzUGJteW01Z0tjTnZuME5ZN0Q5VkFCNzhuSTF2?oc=5) - Yahoo Finance (2027\-01\-01); headline only
- [Amazon says its shopping AI reached over 400 mi\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMiigFBVV95cUxNRjc5eXZoN24wc2Uzd2hlVjNUNDdRVV9CS2E5YmtQQ3UycnYxRjJzaHg0bE5seFoxSENzbnU1SFRvYXZYWHU5dUd5V0hkd0kxVjJyNnBMaGNYRkI3bkJKbnpRMThaR3dOY3ktRW94clFJeFlFcDNaT19lV1d5VFVNRTNMMHZtcUk5WEE?oc=5) - Pluang (2027\-01\-01); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [$NVIDIA \(NVDA\.US\)$ will 2027 gets worse? \- Moomoo](https://www.moomoo.com/community/feed/nvidia-nvda-us-will-2027-gets-worse-117889785069574) - Moomoo (2027\-01\-02); headline only
- **NEW** [NVIDIA Stock And California Tech Shares After The Tax Fight ముగ \- Yahoo Finance](https://news.google.com/rss/articles/CBMinAFBVV95cUxOV21VdmlrNXJiUFppQ2p4WGEzMUFEbFRYTEtJOUJyS19sb0Vhdzh0ajE1Z0R0bzBqQXZfejRSazU0YXRDM1lfUHVGeWVaU2JCNk9SZlY0SFV4WWd4Sm5KUXA2WmQ2a200dzVsb2pkaDZSamdEVmFmZjBCQ2ZaWnRzdHNhSW5hUVE1SW5UbWpsWlptRTZuRWRTemhRTkg?oc=5) - Yahoo Finance (2027\-01\-02); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft, Costco, and Micron Have Gone Decades Without a Stock Split\. Here's the One I Think Goes First\. \- Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/microsoft-costco-micron-gone-decades-014101031.html) - Yahoo Finance (2027\-01\-02); article read, partial

Company watch: 10 companies, 14 stories, 9 new since the last check, 1 model call.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 6 | 50.0% | 0.3040 | -24.3% | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 3966 model calls and 32446 seconds over 152 runs for 3 findings - 1322.0 calls and 10815.3 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 120. Resolved since: 6.

Over 6 resolved drops that had a market price to compare against: model Brier 0.2881, market Brier 0.3040. The model was closer than the price in 5 of them.

The dropped candidates were, on average, better forecast than the market price. That is a reason to look at which gate is being too strict, not a reason to remove a gate on its own.

- Edge too small after fees: 6 resolved drops, model closer than the price in 5 of 6.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

80 entries: 76 open, 4 settled. Right 2 of 4 (50%), Brier 0.4054 against the price's 0.4658, average return +58.7% a side.
- 11 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 2/3 = 67% (+138.1% a side), HIGH 0/1 = 0% (-100.0% a side)

By category: Crypto 0/2 = 0% (-100.0% a side), Geopolitics 2/2 = 100% (+376.2% a side)

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 662
- Model had no view: 444
- Edge too small after fees: 168
- The news search failed (rate limit or network): 99
- Spread too wide: 98
- The two framings disagreed on the side: 51
- No news found: 48
- No reason given for the market being wrong: 45
- Blind estimate with no dated reason: 43
- Rules too vague to settle the question: 41
- No article could be read: 34
- The three samples spread more than 10 points: 28
- Adversary defeated the thesis: 23
- Too far from the market to recommend: 15
- Question date contradicts the resolution date: 11
- The second framing agreed but came in under the bar: 11
- Book could not fill the stake: 10
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 52. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-02 04:00 UTC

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
