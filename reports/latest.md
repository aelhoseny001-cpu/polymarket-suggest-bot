# Polymarket suggestions

Updated: 2026-12-31 19:46 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 64 multi-outcome sets.
- Markets: 2,071 open markets listed, 60 passed the hard filters (24 distinct events after collapsing 36 duplicate markets of the same event), 16 reached the full analysis.
- Companies: 10 watched companies, 21 stories, 18 new stories since the last check.
- Closest call: Will Chicago Bears win the 2026 NFC North? (stopped because no reason was given for the market being wrong).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 84.1 minutes over the last 23 intervals, but the floor skips any pass within 360 minutes of the last one, so the delay is priced at 360 minutes. Across 12 markets it looked at, and 2,552 360-minute windows in their price paths, the YES price moved a median of 0.0 points in 360 minutes, and moved at least the 6 points it needs as a minimum edge in 95 of 2,552 (3.7%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 19.6 to 69.7 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 64 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-31 19:38 UTC
- Previous completed run: 2026-12-31 12:56 UTC (402 minutes before this one)
- Telegram: sent.
- Open markets listed: 2071
- Markets passing the hard filters: 60
- Market feed health: ok (2070 of 2071 markets well formed)
- Duplicate markets of the same event: 36
- Markets screened without a model call: 24
- Markets that reached the full analysis: 16
- Model calls spent: 66 (ceiling 560)
- Markets that reached the model: 14 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 8 sides priced, 8 inside the 15-85 band, 7 at the 6-point gap, 7 at the 6-point edge, 4 recorded
- Distance from the price: the batch stage 35.4 points on average, the deep stage 26.1, over 9 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 17 markets, 16.9 points on average; Geopolitics 10 markets, 28.8 points on average; Other 5 markets, 21.2 points on average; Companies & Earnings 2 markets, 14.0 points on average; Crypto 2 markets, 13.8 points on average
- Estimate stability since the last pass: batch 454 markets, median 5.0 points (worst 70.0); deep 1 market, median 18.5 points (worst 18.5)
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered, plus the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 24 rows over 24 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 0 markets, 0 rows.
- Too few to read: 0 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: eaf81d64aefd
- Model provider: fallback (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 76/450, fallback-2 76/450, fallback-3 74/450, fallback-4 74/450, fallback-5 73/450

Markets passing the filters, by category: Sports 10, Geopolitics 8, Crypto 3, Other 2, Companies & Earnings 1 (Other 2 of 24, 8%)
Whole feed, by category: Other 656, Sports 647, Geopolitics 289, Crypto 188, Companies & Earnings 117, Politics & Elections 102, Economy & Fed 72 (Other 656 of 2071, 32%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 8
- No article could be read: 2
- Model had no view: 2
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 3
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 2
- Too far from the market to recommend: 2
- The reason says the market has already resolved: 0
- The estimate moved 25 points or more since the last pass: 0
- The seven repeats did not support the pick: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 1
- Adversary defeated the thesis: 0
- Edge too small after fees: 0
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 1
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 3

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-31 12:45 UTC \(7 hours old\); no call made this run\.
- Batch estimates: 688 of 688 markets came back with a number in 28 batches \(largest 25, 217s of model time, 0 unanswered, 0 ids not asked for\)\.
- The estimate prompts carried no price this run: the model was asked blind, and the price was compared to the answer in code afterwards\.
- 3 markets where both readers agreed at least 15 points from the price\. Two readers who agree that far from the price are one model with one bias until the record says otherwise, not two confirmations\.

## Closest call this run

Will Chicago Bears win the 2026 NFC North? (Sports) stopped here: no reason given for the market being wrong. That is the furthest any market got this run.

## Markets that reached the high tier

3 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | NO | 46% | 78% | +32 | +30.8 | $2.92 | Too far from the market to recommend |
| [Will the average Ornn B300 rental price in January 2027 be above $9.00?](https://polymarket.com/market/b300-average-rental-price-in-january-2027-above-9pt00) | NO | 29% | 65% | +36 | +35.9 | $2.50 | Too far from the market to recommend |
| [Will China delay rare earth export controls by January 10?](https://polymarket.com/market/will-china-delay-rare-earth-export-controls-by-january-10) | YES | 81% | 95% | +14 | +14.0 | $3.68 | Stake below the market's minimum order |

## Held back: recorded, not recommended

2 markets cleared every other gate and stopped here: the bot's own estimate sat more than 25 points from the price, or its reason said the market has already resolved. Each one is in the measurement record and is scored when it settles. None of them is a suggestion.

| Market | Side | Price | Bot | Distance | Held back because | The reason it gave |
| --- | --- | --- | --- | --- | --- | --- |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | NO | 46% | 78% | 32 points | Too far from the market to recommend | The market overweights Alcaraz's end-of-2026 momentum while ignoring emerging knee problems and tough competition from Sinner, Djokovic, and Zverev. |
| [Will the average Ornn B300 rental price in January 2027 be above $9.00?](https://polymarket.com/market/b300-average-rental-price-in-january-2027-above-9pt00) | NO | 29% | 65% | 36 points | Too far from the market to recommend | The price likely underweights recent reports showing B300 spot and forward rates declining in December. |

## Result

Nothing worth taking today.

## Companies and sectors

Checked 2026-12-31 19:46 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: The company debuted its new Optimus V3 humanoid robot in action\. (from story 2)
- **NEW** [Tesla Supercharger Utrecht: The Wall Prices and Hours \- Tesla North](https://news.google.com/rss/articles/CBMiekFVX3lxTE1paTN6UTV4Z3pVNnZaX2Q0VVRpeU1QTGN0LXVUMEdiejEwckFUNUJkVW9PVnY1dkJKaE9zQjRmVUE0Mm1IdTgxY0ZzWFdfR05pbWJuQkNSRko1Tkx2ZlFOWGhsMmJhNi1aV2E2azZROWstdkRYb0xGQ1d3?oc=5) - Tesla North (2026\-12\-31); headline only
- **NEW** [Tesla debuts Optimus V3 in action \- AOL\.com](https://news.google.com/rss/articles/CBMif0FVX3lxTFA4UVRPWktIcVFmTVNjbkNLdUJwcHREUmQwQTFBQzB3b1JibWFPZVVFal9ZbTdqUjhHM29URmpoc3hGRU1sUFQwSFB3S0FiWHl2VV9NZVVzdTY3UFRabm9TNUVncVMtZnEzT1hqY1JsWGNXV0swV0x5NjVXWVBOQW8?oc=5) - AOL\.com (2026\-12\-31); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- **NEW** [JP Morgan Chase & \(JPM\): JPMorgan notes tied to three indices, 5\-year term, principal protected \- Quantisnow](https://www.quantisnow.com/insight/sec-form-fwp-filed-by-jp-morgan-chase-co-6844313) - Quantisnow (2026\-12\-31); headline only
- **NEW** [JP Morgan Chase & \(JPM\): JPMorgan notes tied to Nasdaq\-100 Tech and Russell 2000, maturing 2030 \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxPREFLdXBlOHB5Y21vZ3RieGVqbXhFV3h2M09GNjZEcHRnTFRJcnFLbExWWmxQRnpPZHZONXp3dWNmOVFNTmQ3dW1RUThhdHJhREcwRTAzVXg5NjJQbFpMZjFmeURrU2o5VUUzVzVmVDVKUHhMVlc1dWx4OXA1eW52WnpDTlpDY0ZzNFN3?oc=5) - Quantisnow (2026\-12\-31); headline only

### Consumer hardware

**AAPL** Apple
- What it means: nothing material (no story cited)
- **NEW** [Find A Juicy Return From Rangebound Apple Stock With An Iron Condor Strategy \- Investor's Business Daily](https://news.google.com/rss/articles/CBMiqAFBVV95cUxObERhQUVYT2hDeHdhcl9VUDRULW8xOGYzSExkYUFXTmYwWkJ2V2NLbzV6Wjc0bGhtYnljWUMwbm9aRG9hdUc4aWpvaHVZLXZxUm9vaXZEbWM5OXAtUl92cG9Tc3dJaFNoUFJDWFc0c2k0Uzc4ZU03N3JLUERUakxjOFdvcnRQREFDRlNHZ21Wcmt3X2VHSm9Pa0FYcU1Vc1pOOElBU1hCd3g?oc=5) - Investor's Business Daily (2026\-12\-31); headline only
- **NEW** [Apple TV and other streamers quietly end shows without announcing it \- qz\.com](https://news.google.com/rss/articles/CBMiekFVX3lxTE9iZ0QyYjgya2R5UFdtZzBOeXlwVnpVcE83aHJZN3FJVkFqMWpUV1BWX3gxQkRLTFdybkk5SXE5MHE3QVIxb1E3bV80UllvdjhUWllFZDk5VEJFRWZTdDU2SlI4WUlsdnFTNTk0bnlWYlFia0wwQWxfWkFB?oc=5) - qz\.com (2026\-12\-31); headline only

### Energy

**XOM** Exxon Mobil
- What it means: Geopolitical conflict in Iran is eroding profits despite soaring oil prices\. (from story 1)
- **NEW** [Iran War Erodes Exxon, Chevron Profits Even as Oil Prices Soar \- EnergyNow\.com](https://news.google.com/rss/articles/CBMilwFBVV95cUxPQ3o2NU5lU3hsSjJodkhCbW00V1hfNl8yczMwQ1JXMUZOWThDMDhJYlo1ckpfWk1ma3JoVGlzTlkxVVplbm1wcnVJek5rbEZiUEtCdkxfdE1yYnNKTDNEbWFKWjROc0dxckRlM09xck82TVdlNWZFVkFDakoxc1paZWdHVTBSS18xNGg0M3NyLV9DY2tlTVRj?oc=5) - EnergyNow\.com (2026\-12\-31); headline only
- [Exxon Mobil Corporation Stocks \- Oninvest](https://news.google.com/rss/articles/CBMiYkFVX3lxTE9EQ3dvWk9MUTdvZElEZnl2TC03R1FDUjFiYjJSTzBSTk9YNVFnTWEyUEc3WTZrcFphUkRqZmtnXzlkWmN5MDM1bWZ4RlZPQXh0anBrdlFaUnBreFRGRUYweFpR?oc=5) - Oninvest (2026\-12\-31); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: The company increased its quarterly dividend payout by 15%\. (from story 1)
- **NEW** [Eli Lilly and Abbott raise quarterly dividends by 15% and just over 6%, respectively\. \- Pluang](https://pluang.com/en/news-feed/eli-lilly-abbott-naikkan-dividen-2027) - Pluang (2026\-12\-31); headline only
- **NEW** [Eli Lilly \(LLY\): $47 of $71 in Sales a Share Is One Drug \- FourWeekMBA](https://news.google.com/rss/articles/CBMihgFBVV95cUxPQ2Rhb1dySDJsYW9VMjFBVmtJbG5XbzJzaWREQjZnRGQ1UEtCdGtiYUpWUmlaLVNoRmdLbENHVHFoZnJNSmpVSHhBLUo2U0Y4U1FvT2RiaklNd1lFQVZZaGJ1QklVVllXRWJDdWppQ1RGTTFUSlp3Y1RhalJic1BOUFBydDE5dw?oc=5) - FourWeekMBA (2026\-12\-31); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: nothing material (no story cited)
- **NEW** [Alphabet \(GOOGL\) Owns 29 Stocks: SpaceX 1st, 12 Drug Makers \- FourWeekMBA](https://news.google.com/rss/articles/CBMidEFVX3lxTE10VDV2OUhlQ2k2SFl0T3hTRDcwM3l2cUpDMkpsZXI3Um8xRmhHNU14NnVITGlicWI3QTFDemVILXRNZU9TMGNCU19LdTl2MkM4VGhZODl4OEQyWUdZMklLX080ejlodnBmTURXMHQ0RU53M3p3?oc=5) - FourWeekMBA (2026\-12\-31); headline only
- **NEW** [Should Investors Be Worried About Alphabet? \- Nasdaq](https://news.google.com/rss/articles/CBMif0FVX3lxTE1oTGxMSFdxMkprY2FtVGgxNG1GZS1rMVVJMEhOa05VYUV0dkJBSEJna0JaM1JnYlFTTmFyMTh3MjV0eXQtWlJBaVp4YjA5YWtpcUxyeEQ5WGxtRnNGQUt5WDNSUUZzN00tdGw3aGJtWUFOd05fcjc5U3QwcndJZWM?oc=5) - Nasdaq (2026\-12\-31); headline only

**META** Meta
- What it means: The company is advancing its artificial intelligence initiatives by promoting its Muse model\. (from story 1)
- [Meta Pushes Muse Out Front as Promise of AI’s Next Big Thing \- Bloomberg\.com](https://www.bloomberg.com/news/newsletters/2026-12-31/meta-pushes-muse-out-front-as-ai-s-next-big-thing) - Bloomberg\.com (2026\-12\-31); headline only
- **NEW** [META: Meta AI Chief Apologizes for Remarks on Human Intelligence \- GuruFocus](https://www.gurufocus.com/news/9277039/meta-meta-ai-chief-apologizes-for-remarks-on-human-intelligence) - GuruFocus (2026\-12\-31); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: nothing material (no story cited)
- **NEW** [Amazon has overtaken Tesla as Tom Lee’s top Mag\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMijwFBVV95cUxPN1l6WXFYcVBPQnhDclBTY0NYRjlNOTdRRjBsQ05FVUQwZUp0ZHBOOUpxcUhTV1Ita3VNLWZHXzFlb0FFZGFfUk01R0drMW55QkNEcS1qQjA2YkhNcHo0TERaRzdNQkFTelF5VVp4OWRkU2FDZV9HZ1dyYS1RUUhUZWN6TGpEczZ5WTFVUVRncw?oc=5) - Pluang (2026\-12\-31); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: nothing material (no story cited)
- **NEW** [Is Nvidia Still the Best AI Stock to Own? \- The Globe and Mail](https://news.google.com/rss/articles/CBMiwwFBVV95cUxPSWI5NUk3dXh6c2tSenlSSXAxSUlmdVFyaUpWc0k3ZzlhS0hKZUFwQU9pQ1luWWtreGtPSVBxLXIzOXJSRTJBUnp5dDFkcDVmbTlWTjJHVkxKbC1wMUNXX2VJV0hpcER4ZXdrcWl6TF9uYmNKeUFSSTF0Z0V0cUpSeGZxdldQREhnOG9BVndnbnF1NEVQRlJRMDFwLWxXQmo5dm5zejlqYUVzb242QjQ0R2YwUHhuN1RTaFhObkl1R3VUWXc?oc=5) - The Globe and Mail (2026\-12\-31); headline only

### Software

**MSFT** Microsoft
- What it means: The company faces increased regulatory and market scrutiny regarding its artificial intelligence deployment strategy\. (from story 2)
- **NEW** [Daniel Sparks says Microsoft has less to prove than Palantir in 2027, but neither stock looks cheap\. \- Pluang](https://news.google.com/rss/articles/CBMihwFBVV95cUxQakpyQ1Y1WWtKRk5GR0ZKTzZOLUJOQ01DVzFFU1AzTWZ2RFdXUWRMUVdVQm16WWJEMXd2ZnFiNi1oWnNzWVJVampfTUxGMGdTZldhc1BCcUtLRE5wVlZHTkwyME44UzNONnJYeWlfWkNieVdtOTJ4QmFSamNsMHRqV3FaSlBoNXc?oc=5) - Pluang (2026\-12\-31); headline only
- **NEW** [Microsoft Shares Slip Amid Scrutiny Over AI Deployment Strategy \- 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTE9QcmZhV0JDS2x6MmFXNXNZUjVFWjJuVUJXZWx2Mk1kNXo1TnhSdUgtbnFvcFVLYTFnUGEtSHk4akx2TVNLam5fTHdrREpPSmJLUUcxRkhBcERnMUF2SDVicllB?oc=5) - 재경일보 (2026\-12\-31); headline only

Company watch: 10 companies, 21 stories, 18 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 1134 model calls and 8968 seconds over 122 runs for 3 findings - 378.0 calls and 2989.4 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 42. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded at $5 a market whether or not his bankroll could size it. This is how the edge gets measured before anything can be placed, and none of it is a suggestion: his message and the page read the picks only.

14 entries: 14 open, 0 settled.
- 2 markets where the bot changed sides since it was recorded. Each is still one measurement, and the entry keeps the side and probability it held before.
Of those entries, 3 could have been placed at the $20 bankroll (3 still open); the rest are measurement only.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 216
- Model had no view: 90
- Edge too thin to size a stake: 46
- No reason given for the market being wrong: 18
- Book could not fill the stake: 10
- Stake below the market's minimum order: 10
- Question date contradicts the resolution date: 8
- Adversary defeated the thesis: 8
- Edge too small after fees: 6
- Blind estimate with no dated reason: 5
- No article could be read: 3
- Too far from the market to recommend: 3
- No news found: 1
- Spread too wide: 1
- Picks made: 3

Not gates: the model provider could not answer 13. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; The news search failed (rate limit or network); and 10 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-31 19:46 UTC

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

The price on the same kind of market: 0.2857 Brier over 3 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-29  YES Next Russia-Ukraine senior diplomatic meeting by December 31
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15,
