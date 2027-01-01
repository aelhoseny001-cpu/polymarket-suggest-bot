# Polymarket suggestions

Updated: 2027-01-01 03:56 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 69 multi-outcome sets.
- Markets: 2,089 open markets listed, 74 passed the hard filters (32 distinct events after collapsing 42 duplicate markets of the same event), 15 reached the full analysis.
- Companies: 10 watched companies, 19 stories, unchanged since the last check.
- Closest call: Will Chicago Bears win the 2026 NFC North? (stopped because the analysis gave no reason for the price being wrong).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 57.4 minutes over the last 23 intervals, but the floor skips any pass within 720 minutes of the last one, so the delay is priced at 720 minutes. Across 12 markets it looked at, and 1,752 720-minute windows in their price paths, the YES price moved a median of 0.5 points in 720 minutes, and moved at least the 6 points it needs as a minimum edge in 0 of 1,752 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 24.0 to 77.9 hours of it here, 2 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 69 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 03:50 UTC
- Previous completed run: 2027-01-01 02:54 UTC (55 minutes before this one)
- Telegram: sent.
- Open markets listed: 2089
- Markets passing the hard filters: 74
- Market feed health: ok (2088 of 2089 markets well formed)
- Duplicate markets of the same event: 42
- Markets screened without a model call: 32
- Markets that reached the full analysis: 15
- Resolution windows: 2 markets within 48 hours of resolution; 0 of them reached the deep analysis
- Model calls spent: 59 (ceiling 890)
- Markets that reached the model: 15 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 6 sides priced, 6 inside the 15-85 band, 6 at the 6-point gap, 5 at the 6-point edge, 2 recorded
- Distance from the price: the batch stage 23.5 points on average, the deep stage 21.4, over 7 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 20 markets, 17.9 points on average; Geopolitics 13 markets, 29.8 points on average; Other 7 markets, 20.6 points on average; Crypto 5 markets, 18.2 points on average; Companies & Earnings 3 markets, 16.3 points on average
- Estimate stability since the last pass: batch 574 markets, median 5.0 points (worst 60.0); deep 4 markets, median 1.5 points (worst 4.0)
- Deep stage distance from the price: blind median 18.5 points over 7 markets; after the evidence audit 19.0 points. Measured on fallback-5, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered, plus the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 337 rows over 45 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 85aff55c2cf0
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 46/450, fallback-2 45/450, fallback-3 45/450, fallback-4 45/450, fallback-5 45/450

Markets passing the filters, by category: Geopolitics 11, Sports 11, Other 5, Crypto 4, Companies & Earnings 1 (Other 5 of 32, 16%)
Whole feed, by category: Other 717, Sports 651, Geopolitics 260, Crypto 178, Politics & Elections 115, Companies & Earnings 113, Economy & Fed 55 (Other 717 of 2089, 34%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 16
- Spread too wide: 1
- No order book: 0
- Order book could not be read: 0
- No article could be read: 0
- Model had no view: 6
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 2
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 2
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved 25 points or more since the last pass: 0
- Two estimates disagreed: 0
- The two framings did not both clear the bar on the same side: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 1
- Adversary defeated the thesis: 0
- Edge too small after fees: 0
- Book could not fill the stake: 0
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 3
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 1

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-31 12:45 UTC \(15 hours old\); no call made this run\.
- Batch estimates: 630 of 630 markets came back with a number in 26 batches \(largest 25, 219s of model time, 0 unanswered, 0 ids not asked for\)\.
- The estimate prompts carried no price this run: the model was asked blind, and the price was compared to the answer in code afterwards\.
- 3 markets where both readers agreed at least 15 points from the price\. Two readers who agree that far from the price are one model with one bias until the record says otherwise, not two confirmations\.

## Closest call this run

Will Chicago Bears win the 2026 NFC North? (Sports) stopped here: no reason given for the market being wrong. That is the furthest any market got this run.

## Markets that reached the high tier

5 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Hull City AFC win on 2027-01-02?](https://polymarket.com/market/epl-sun-hul-2027-01-02-hul) | YES | 23% | 32% | +9 | +8.1 | $0.53 | Edge too thin to size a stake |
| [Will Aston Villa FC win on 2027-01-02?](https://polymarket.com/market/epl-bou-ast-2027-01-02-ast) | YES | 33% | 42% | +9 | +7.9 | $0.60 | Edge too thin to size a stake |
| [Will SS Lazio win on 2027-01-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-laz) | NO | 51% | 58% | +7 | +5.8 | $0.60 | Edge too thin to size a stake |
| [Will Brighton & Hove Albion FC win on 2027-01-02?](https://polymarket.com/market/epl-bri-mun-2027-01-02-bri) | NO | 47% | 66% | +18 | +17.3 | $1.67 | Stake below the market's minimum order |
| [Will Brock Purdy win the 2026 NFL MVP?](https://polymarket.com/market/will-brock-purdy-win-the-2026-nfl-mvp) | NO | 36% | 85% | +49 | +48.2 | $3.81 | Blind estimate with no dated reason |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-01 02:54 UTC, 61 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2027-01-01 02:54 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: Tesla demonstrated its Optimus Gen 3 humanoid robot, showcasing ongoing progress in robotics development\. (from story 2)
- **NEW** [TSLA: Musk's Wealth Tops $1T as SpaceX Offsets Tesla Drop \- GuruFocus](https://www.gurufocus.com/news/9277385/tsla-musks-wealth-tops-1t-as-spacex-offsets-tesla-drop) - GuruFocus (2027\-01\-01); headline only
- **NEW** [TSLA: Tesla Shows Off Optimus Gen 3 Humanoid Robot Demo \- GuruFocus](https://news.google.com/rss/articles/CBMimAFBVV95cUxQam5DSTJvRWtSTlZ5Q1p1LWo3N1dMbElSUzBDY3N4QnN5NnZKWVU2VExQcngxZzlwY3hUbi0tcFM2QXpjeHE0Sk92VzdDdlVlOTZYY0dJVW5HeHlKYjRRaTRtQjR6dmxkemczaDdDdVptdjhYQnAxNWRGWjdYdWxmQTVHZ1dJTUNyVHdGSngxNklDZVJqMGpZTA?oc=5) - GuruFocus (2027\-01\-01); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- [JP Morgan Chase & \(JPM\): Structured note tied to S&P 500 with 75% barrier, due 2032 \- Quantisnow](https://news.google.com/rss/articles/CBMihgFBVV95cUxOTXlab2g1SEdZdEpXa2RsQkRsMko2aGlJRmdGZC1GRnJBQkF5b214VWdBZnVFNVBpR2dQYU9ibl9HclFfcFozMHVkSWZ4SmlOUW5MMGZaR3NtMGx5eXFlN3hSbUxfU1Bnanp2QjJtckZtZ0hxLU5xNjJfZ05kOUtkdEE5RV81UQ?oc=5) - Quantisnow (2026\-12\-31); headline only
- [JPM: SEC Form FWP filed by JP Morgan Chase & Co\. \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxONnp1YVBHUmhjMmlscmpiR283RjNSWmk5cW84MjNpVnF5dHF0Y2dycjF4b3poM01aVVVVQVcwVWxJaVh6ODBnYXVGd0dzX1FJb1NFNGF3d1JTeU5Yam1uV21RTFVka19jQW1wOXItcWxpaTFjQjFUOEJ2cTl4Tm1QUnFCeEhBbnpqcG1J?oc=5) - Quantisnow (2026\-12\-31); headline only

### Consumer hardware

**AAPL** Apple
- What it means: Apple is carrying a record $14\.5 billion of inventory, indicating shifts in hardware supply management\. (from story 1)
- **NEW** [Apple \(AAPL\) Is Carrying A Record $14\.5 Billion Of Inventory \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxQQmxyTXZ6NWpGOF85NGdxUDRRUnJmd3I4dUk1NnRacHI1SnpRWHhOZWoyeTNrdElNMkVnY2s2RXRfTDF6YnFJaHhtbU1BbkhYTG8wNGx1U29LVjFxaU51ZjJiZ3Z4UHBQYXhhVE16dzE2LV9OdWtwb3hoSk9fM0gyb3RVOFNuajdvZkk0c1BURGYwckJmNjBEajRR?oc=5) - Yahoo Finance (2027\-01\-01); headline only
- [Apple stock closes 2026 up 24%, beats Magnificent Seven peers \- news\.lavx\.hu](https://news.google.com/rss/articles/CBMikgFBVV95cUxPYV9HOXpWX1BnSm9aZkk3dnhGSnVWYlF2MW93MlRRWEtzOWxEZWVfeHpxYUhRWkpTTEFnYldIWnpzTzhpLWpWSEFnSEkxVWppTGxZOTFlSURmYllseGh5aXJZbUhDVnkxNy1oanpRY1AyTEk0d00zZUdtRzY0YWtBczBZTUlISE5JQWp3RThGZHlaUQ?oc=5) - news\.lavx\.hu (2026\-12\-31); headline only

### Energy

**XOM** Exxon Mobil
- What it means: nothing material (no story cited)
- **NEW** [Why the Market Dipped But Exxon Mobil Holdings \(XOM\) Gained Today \- Yahoo\! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOSTJZR3VGbHQ4ZDZlYXJsLUQyRVpPazZjSG41MEJ4RThIWGFMZ1p1bkxVZXozT0QyTUlNZDRPZXlyWkgwLURtWmtsZkMxeDkxVy1TM3V1VnlZMHY5SkI0bVk2SnNWX0EzMTJOU1JWSWhKRmVtZ0hjOUh3WVZUb2FFampiX0U?oc=5) - Yahoo\! Finance Canada (2026\-12\-31); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: Eli Lilly offered a discount on Zepbound and raised its quarterly dividend by 15%\. (from story 1, story 2)
- [Healthcare Stocks Slip As Eli Lilly Offers Zepbound Discount \- Finimize](https://news.google.com/rss/articles/CBMikwFBVV95cUxPdWhvWmN5OXlhM29XWjJuc2NldC1YcGJRM2RwdEo0NmRPNlg5ZnNuX2x4bDF4ZUotRmVrbGNIQjB4NFVLcTlhNzlQeEFyNlp4RURZNnpkcFlpVXJIQkU0Wm5IdW8wNzhMTW5LWVp6MWVYOGJOZ0pIdDBuRmVTWmN6Si1tc0VTSUxxM0dvcUJYUmNVYUU?oc=5) - Finimize (2026\-12\-31); headline only
- [Eli Lilly and Abbott raise quarterly dividends by 15% and just over 6%, respectively\. \- Pluang](https://news.google.com/rss/articles/CBMieEFVX3lxTE1nYUM1ZHBsT3ZRTTJjVG9rT2VDMmZmWDJVQ212QUZuSVczRFE5MzRoS3pMTTl3Y0V2elN2cTJQc1R1NEVKdm80aks4N3FwWXhLTEZrbWl4N3Q4dGhJU3FuR3N4dDBmT2IzWkUzYzE5cmtKb2ZMQk9WMg?oc=5) - Pluang (2026\-12\-31); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: nothing material (no story cited)
- **NEW** [GOOGL: Alphabet director proposes to sell 82 Class C shares \- Quantisnow](https://news.google.com/rss/articles/CBMigwFBVV95cUxOTHRqbEQ2QUlyZmx4NXB3MkotbVUweVB4a0tfYTg5d1k5RDdTU3F0ZHNfT2I0cF9qbWY3U3p2WXdqSXRHZUVUT1pibUVFbVE0dG92VFQ4Z0tJVThLQnRjNGFkR1JYMWttYTcyOEJ0OXNYbzlOektFWk9QaHlnQWpfV0twQQ?oc=5) - Quantisnow (2026\-12\-31); headline only
- [An article says Amazon, Alphabet and Nvidia sha\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMikwFBVV95cUxNM2l6WnRPcXIyLWp4NXVhbnRRZld4WlBNRGpmSWM0NUVXWVc0WkttS053aERFTFhWMHdrMnczeTdEOXJ3WTR2VjN4TVFxc2xzZ1hzOUZRVWpQdU5XbTNyMFNONzBaZXV2SGFZUkdiOWhEdjBZQ3E3TnVtcy1MQU5qWnFLV0tvMlNfZ25kcnA5WmlGNWs?oc=5) - Pluang (2026\-12\-31); headline only

**META** Meta
- What it means: Meta is pushing its Muse AI model forward as the next major technological development\. (from story 2)
- **NEW** [White House Says OpenAI, Anthropic, Google, Meta, SpaceX, Nvidia, Amazon and Microsoft Met Dec 31 AI\-Safety Auditor Deadline \- AI Weekly](https://news.google.com/rss/articles/CBMingFBVV95cUxNOGVyM3EycFZvaGlfakVYa3hmczMzdlJ2ZU5BRjc3M1FjQkZwcnRmdVlkZkFCTnAwanYzNFJROWdKWkppSWh0aDRKRnFrVnZ2ekpHbWNORkk2ZEZRRWIwYmxWQmZKZnZHbUx4elJsZnJIZjU4Tl92SFZnRTBEdWxMajBweGNFNGF6UWMxYjg4bXpIMlRoWkVJNzBNcjgtUQ?oc=5) - AI Weekly (2027\-01\-01); headline only
- [Meta Pushes Muse Out Front as Promise of AI’s Next Big Thing \- Bloomberg](https://news.google.com/rss/articles/CBMipgFBVV95cUxNcWFaclh5emdWa3A0eFZxcVBqQU1KM2JOeHYzWFhsaThETjVXS2JPZHNHOXp0YkEya1hRcW1PZzFLS2tzcVZndGxQMUlBZUo1c0xSLXlwUlkzeE13MlhMV0xYRFBpa0RPVTBBZmh1dV93emZGV0R0eUZTUVVkbHpkbS1ka0x4NHgxNTVLTU1xSnFURnNJdVMyNGtCRW1pS3MtWE1ZR2ZB?oc=5) - Bloomberg (2027\-01\-01); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: Amazon has started delivery robot trials in Austin, testing automated logistics technology for operations\. (from story 2)
- **NEW** [Amazon \(AMZN\) Added $394M of Debt a Day Through September \- FourWeekMBA](https://fourweekmba.com/amazon-amzn-long-term-debt-394-million-a-day-2026/) - FourWeekMBA (2027\-01\-01); headline only
- **NEW** [Amazon\.com \(AMZN\) Starts Delivery Robot Trials In Austin \- Yahoo Finance](https://news.google.com/rss/articles/CBMimwFBVV95cUxOUWt2X2N5VGFpVDFiUkVPSXFhZmZXWE1GcEt6VGRma1ZmNlMxOVdXUUpqUlVFSS0teVpodVpWNTAxdGdrS183YkNaZkNHeGpDTDZYSFJPQlVCSk1BMzJ4RnpqT1pvTVJ5Tm5iMDJnaEZGTXRIekg0V1E3dzJWckV5Q3VBdVZoWTc2SVUzeEFUOVpMQ1YxYy1uMEVNOA?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: nothing material (no story cited)
- **NEW** [US markets today: Nvidia, Broadcom to Anthropic – Which AI stocks ended 2026 with biggest gains and losses? \- Livemint](https://www.livemint.com/market/stock-market-news/us-markets-today-nvidia-broadcom-to-anthropic-which-ai-stocks-ended-2026-with-biggest-gains-and-losses-11798769272104.html) - Livemint (2027\-01\-01); article read
- **NEW** [Nvidia Has Fallen Nearly 28% in a Year, but Wall Street Still Says Buy \- bloomingbit](https://en.bloomingbit.io/feed/news/127801) - bloomingbit (2027\-01\-01); article read

Company watch: 10 companies, 19 stories, cached from the last check, 0 model calls.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 1715 model calls and 13114 seconds over 133 runs for 3 findings - 571.7 calls and 4371.2 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 56. Resolved since: 3.


- Adversary defeated the thesis: 1 resolved drop, no market price recorded, so no comparison.
- Edge too small after fees: 1 resolved drop, no market price recorded, so no comparison.
- No reason given for the market being wrong: 1 resolved drop, no market price recorded, so no comparison.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded at $5 a market whether or not his bankroll could size it. This is how the edge gets measured before anything can be placed, and none of it is a suggestion: his message and the page read the picks only.

26 entries: 25 open, 1 settled. Right 1 of 1 (100%), Brier 0.0225 against the price's 0.0992, paper P&L $+2.35 at $5 a market.
- 2 markets where the bot changed sides since it was recorded. Each is still one measurement, and the entry keeps the side and probability it held before.
Of those entries, 3 could have been placed at the $20 bankroll (3 still open); the rest are measurement only.

By tier: medium 1/1 ($+2.35)

By category: Geopolitics 1/1 ($+2.35)

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 329
- Model had no view: 121
- Edge too thin to size a stake: 76
- The news search failed (rate limit or network): 58
- Stake below the market's minimum order: 29
- No reason given for the market being wrong: 28
- Blind estimate with no dated reason: 14
- Adversary defeated the thesis: 12
- Too far from the market to recommend: 11
- Book could not fill the stake: 10
- No article could be read: 9
- Question date contradicts the resolution date: 8
- Spread too wide: 7
- Edge too small after fees: 6
- No news found: 1
- Picks made: 3

Not gates: the model provider could not answer 21. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; The two framings did not both clear the bar on the same side; The three samples spread more than 10 points; Model confidence too low; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 03:56 UTC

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

The price on the same kind of market: 0.2157 Brier over 4 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-29  YES Next Russia-Ukraine senior diplomatic meeting by December 31
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15,
