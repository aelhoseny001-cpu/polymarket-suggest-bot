# Polymarket suggestions

Updated: 2026-12-30 21:37 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 63 multi-outcome sets.
- Markets: 2,078 open markets listed, 66 passed the hard filters (25 distinct events after collapsing 41 duplicate markets of the same event), 10 reached the full analysis.
- Companies: 10 watched companies, 14 stories, 13 new stories since the last check.
- Closest call: US x Cuba effective ceasefire continues through January 15, 2027? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 63 minutes over the last 23 intervals (the floor skips any pass within 360 minutes of the last one). Across 10 markets it looked at, and 2,760 63-minute windows in their price paths, the YES price moved a median of 0.0 points in 63 minutes, and moved at least the 6 points it needs as a minimum edge in 21 of 2,760 (0.8%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 23.9 to 47.6 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 10

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 63 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-30 21:33 UTC
- Previous completed run: 2026-12-30 14:55 UTC (398 minutes before this one)
- Telegram: sent.
- Open markets listed: 2078
- Markets passing the hard filters: 66
- Market feed health: ok (2078 of 2078 markets well formed)
- Duplicate markets of the same event: 41
- Markets screened without a model call: 25
- Markets that reached the full analysis: 10
- Model calls spent: 52 (ceiling 560)
- Markets that reached the model: 10 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 6 sides priced, 6 inside the 15-85 band, 4 at the 6-point gap, 4 at the 6-point edge, 3 recorded
- Distance from the price: the batch stage 20.2 points on average, the deep stage 22.6, over 8 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Geopolitics 5 markets, 27.6 points on average; Sports 3 markets, 5.8 points on average; Companies & Earnings 1 market, 20.5 points on average; Other 1 market, 75.5 points on average
- Model provider: fallback-3 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 75/450, fallback-2 73/450, fallback-3 73/450, fallback-4 71/450, fallback-5 72/450

Markets passing the filters, by category: Geopolitics 10, Crypto 5, Other 4, Sports 3, Companies & Earnings 2, Politics & Elections 1 (Other 4 of 25, 16%)
Whole feed, by category: Sports 813, Other 608, Geopolitics 258, Crypto 140, Politics & Elections 102, Companies & Earnings 91, Economy & Fed 66 (Other 608 of 2078, 29%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 15
- No article could be read: 0
- Model had no view: 2
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 2
- Adversary defeated the thesis: 2
- Edge too small after fees: 0
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 2
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 2

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-30 07:59 UTC \(14 hours old\); no call made this run\.
- Batch estimates: 629 of 629 markets came back with a number in 26 batches \(largest 25, 96s of model time, 0 unanswered, 0 ids not asked for\)\.
- The estimate prompts carried no price this run: the model was asked blind, and the price was compared to the answer in code afterwards\.
- 2 markets where both readers agreed at least 15 points from the price\. Two readers who agree that far from the price are one model with one bias until the record says otherwise, not two confirmations\.

## Closest call this run

US x Cuba effective ceasefire continues through January 15, 2027? (Geopolitics) stopped here: adversary defeated the thesis. That is the furthest any market got this run.

## Markets that reached the high tier

2 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [US x Cuba effective ceasefire continues through January 15, 2027?](https://polymarket.com/event/us-cuba-effective-ceasefire-continues-through) | NO | 30% | 97% | +67 | +67.0 | $4.79 | Adversary defeated the thesis |
| [Will Leeds United FC win on 2027-01-01?](https://polymarket.com/event/epl-lee-eve-2027-01-01) | NO | 47% | 50% | +3 | +1.8 | $0.17 | Edge too thin to size a stake |

## Result

Nothing worth taking today.

## Companies and sectors

Checked 2026-12-30 21:37 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: Tesla approaches near\-record annual vehicle deliveries, driven by strong output at its Shanghai facility and rebounding car sales demand\. (from story 1, story 2)
- **NEW** [Musk: Tesla vs Other Cars Is “Like Smartphone vs Flip Phone\.” Near\-Record Sales Say Tesla’s Car Business Is Back \- Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/musk-tesla-vs-other-cars-205516921.html) - Yahoo Finance (2026\-12\-30); article read, partial
- **NEW** [Musk: “Tesla Shanghai Is Incredible\.” It Built 1 Million Cars in 2026, and a Record Year Is in Reach \- Yahoo Finance](https://news.google.com/rss/articles/CBMiowFBVV95cUxQUW1MaENBb0ozMVhJS2dmSEtMeVBYYVA1cXk0UlFCSnpCS2lFdW9tTkJJdHZqMjRKVnhGS3RwQldqdWtIRmViWVlMRWpiQW1UZjhhdnFVSU5Dc1dqVHFYTVBPdXpObTJYb2d3UUF6TXBNcWdQTXMtTnpndzFZSUNIWlV6MGFYNldrNEdJY0ZIZ2ZtSEdxdGpkZ2lZU0V0dlNCMzFj?oc=5) - Yahoo Finance (2026\-12\-30); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- **NEW** [JPM: SEC Form FWP filed by JP Morgan Chase & Co\. \- Quantisnow](https://www.quantisnow.com/insight/sec-form-fwp-filed-by-jp-morgan-chase-co-6843631) - Quantisnow (2026\-12\-30); headline only
- **NEW** [A\-Rod's ex\-financial adviser killed herself after turning down tens of millions from JPMorgan in poaching dispute: report \- New York Post](https://news.google.com/rss/articles/CBMi8AFBVV95cUxQdmhLbXJENFJEeGF4c0FLdVBLRE5zZmVQQkxLRHRzZ1RDb1B0NXpPNktTck5fb2lXUnNiVUpzdUZmWlVFbE5kck5MZWFMMDVxdzhQdU1aMDVWa2k5WHFVeWVZLUJXaDNQWEpkWUxxOGthUEM3ZzEzWTZMNWg4LVI5MmFFeE1paW14RlpHMGtrcElUYnFjOEY3UWVWVjZiYU9BaHRpNGNJS0pvM2VTdlpBX1ZBQ2J4R0FnS3czcmtjZ21GcGszQWVNRnp2OXFVY25UMW45ck8yNzZ0dm0yNzJjZ2dnN2FvMnpXSVRxRkFvZ3g?oc=5) - New York Post (2026\-12\-30); headline only

### Consumer hardware

**AAPL** Apple
- What it means: New Brazilian content mandates in 2027 impact Apple TV operations, while potential price increases threaten consumer hardware demand\. (from story 1, story 2)
- **NEW** [Apple TV to face new Brazilian content requirements starting in 2027 \- 9to5Mac](https://news.google.com/rss/articles/CBMiogFBVV95cUxQQkxBREQ1bWIteXoybm9EckdNc2tGSFZVWW9yaFZJUk81ZGhGNld4RzdDTWdTeHhNLTlvbGtqMUxNY2dBbVhnNWZxbFFZMWRxbUNKOW9uUWR1YlpIQ3BFblhTbEhtR2M5dkxtZTV4aElmVEpvLVZIRERzNndqT2ZJOTNIN1h6R1dSaHpsbHpDU0xmSWxWVHhXTUI4TmZ1NFFTRHc?oc=5) - 9to5Mac (2026\-12\-30); headline only
- **NEW** [Your Apple iPhone upgrade may soon get more expensive \- TheStreet](https://news.google.com/rss/articles/CBMivAFBVV95cUxPVEF3aVpibFZFNjNma2hvemdCcjZiV3F2R2d3SGlXUEtFaVFOb2JCUXZuYzFiaEgwU2dYbEU4WjRGUUUtS0lvNFJTVGI5N2ZCUXVpRi1EZkR4MXpKTmpjYWVKWHVwcmxpQUNSMWxVNFRaa1luNGwzNGRrdjJuREpvTUxRYTNubUZ1THpvTXBqM0kzWkZRUTB3clVqZHV6Y0t1Wnh3ZUN6RmEyOWQxbElLWFNicEZEZ0NrQllNQQ?oc=5) - TheStreet (2026\-12\-30); headline only

### Energy

**XOM** Exxon Mobil
- What it means: Exxon Mobil's ongoing expansion projects in Guyana and the Permian Basin are successfully attracting increased hedge fund interest\. (from story 1)
- **NEW** [Exxon Mobil’s \(XOM\) Guyana Expansion and Permian Growth Are Drawing Hedge Fund Interest \- Yahoo Finance](https://news.google.com/rss/articles/CBMikwFBVV95cUxOVDh4eDdZQmUyT2NXVFdmZlc1SVNoNm5tNWZtVUdnTkotdGk0NXpoRTBZM2U4M3VzRktDRDFIdXFSWWZwdXJUZ0JNVi15b3pWT1RDZVcyNFlQSmlJR1BCVnFnMEZmNjd3UF9GZXpGWFNxZUV6Z1hueEpTbVpjVFFCX2cyVTJtU2tib2NweG1JZF9OUms?oc=5) - Yahoo Finance (2026\-12\-30); headline only
- [Exxon Mobil shares struggle below key resistance as upside momentum stalls: weekly analysis \- Traders Union](https://news.google.com/rss/articles/CBMijgFBVV95cUxNVmJhbHVFOVhqbV9sOU1nUXNmQURtMi1CUENJMnllX1pFLTRzejhrYlJnYzFaX1g2YUNqRHNOTDV2V0R2VnA3alkxa0J2S0J5SUtMS3dNQ3BQWXpwejZTbXpvVURoOUxGOWlCRmJfVnl1MEZEcmJvUkZUYXd2NjRteVNqRXBHc3ctc3dFajJn?oc=5) - Traders Union (2026\-12\-30); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: A reported cybersecurity hack exposes vulnerabilities in Alphabet's network defenses\. (from story 1)
- **NEW** [Google Hack Exposes Weak Alphabet Cybersecurity, Sending GOOG Toward Support \- FXLeaders](https://news.google.com/rss/articles/CBMiugFBVV95cUxOSkpYWmZQeGk1bjYzSkhLSEp6SVM2Yjh2UFJGclNUQXMyY0hwQkI5MlRnajRITkdlLXJZNEJRaHRnSUlzdnFmbXNPdUo2NWZVZ0pwNWttSnpUUDlIc1UxOFB4ZTdMdk0wbWZjMGVXZURFdUNlQ2gxRUg5MmZ0bXc5WFdlRnVUa3ZpZU9PWWpsZllfV0k4Wko3NW9oa21tbHFWWVI2T25SQS1ZdkFFZUZMTVVBLUh4aUIwdlE?oc=5) - FXLeaders (2026\-12\-30); headline only
- **NEW** [I Own Alphabet and Amazon Stock\. Do I Really Need to Own Anthropic, Too? \- Nasdaq](https://news.google.com/rss/articles/CBMinwFBVV95cUxPQUpDZkt2REhiUzRpV3ZnUHdNektUR0VrZ0VGUl9KZmRqeXIwOGpPU3hrWTVXRWQ5SXVlSjRSMmNuU3VFWi1iUmFIUUF2ZVBEcTRjcGs4VW1IckJTTFZGSFJVeHhYcXliSENvaXB4bFFtMEQxQ09weU1nZVFEcjVFajBnMFVlb0lGcDBvc2ZYZFFrSWZPSjAtbDZVRHBRaFE?oc=5) - Nasdaq (2026\-12\-30); headline only

**META** Meta
- What it means: Meta's AI chief apologized following leaked audio containing derogatory remarks about humans, creating potential reputational issues for the company\. (from story 1, story 2)
- **NEW** [Meta’s AI Chief Apologizes After Leaked Audio Reveals What He Thinks of Human Workers \- Decrypt](https://decrypt.co/385846/meta-ai-chief-apologizes-leaked-audio-reveals) - Decrypt (2026\-12\-30); article read
- **NEW** [Meta AI chief apologizes for saying AI is superior to ‘stupid’ humans, using slur \- The Guardian](https://news.google.com/rss/articles/CBMijAFBVV95cUxNeFNSNlpoWjU3U0ZOcU84QkVjMURuaXBpQldLY0NmMEVic1ZPMHZFdHJOOEdsUDI2VU5hS21ESDVzcjYxbUhaVmJsQmx3YlhId01HTUxial9ERllxd3Z2b25VVGdQMXA1TG9UeDRPZGdrSXlhT1RRQkRXVks3RGlDUHpCNkFtRlNFOE43Yw?oc=5) - The Guardian (2026\-12\-30); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: nothing material (no story cited)
- **NEW** [Jensen Huang Makes $126M Stock Donation\. What His Nvidia Holdings Are Worth Now\. \- Barron's](https://www.barrons.com/articles/jensen-huang-nvidia-stock-donation-9b0ecb3c) - Barron's (2026\-12\-30); headline only

### Software

**MSFT** Microsoft
- What it means: nothing material (no story cited)
- **NEW** [Microsoft AI chief predicts major rogue AI incident, medical breakthroughs in 2027 \- Reuters](https://news.google.com/rss/articles/CBMiywFBVV95cUxQMzVEX3hHTWwwSktBdkpTQy1lU2tZWHRVNXZGVUN3dE9hRmxQRmRzcjFoLTVWUWR0TUsyY1NrRkxOWkE5S3k2aEpZdWNwLS1SUk42d1AtQ0JLYzgwMGRtRVo1X0JPRXB6Z1Q1QzNlSkpJVjhORWh2cUVidzlER1ZXOTE1NVFMZF8yMk5KTml2ODB2Y09VN3lnSkhwbjRiazgzVk1FcDBLbTV5NW56M001NC1mVGk4THc5anhvN2o0OFJxREQ5cTRDcHdCcw?oc=5) - Reuters (2026\-12\-30); headline only

Company watch: 10 companies, 14 stories, 13 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 761 model calls and 6118 seconds over 116 runs for 3 findings - 253.7 calls and 2039.3 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 28. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded at $5 a market whether or not his bankroll could size it. This is how the edge gets measured before anything can be placed, and none of it is a suggestion: his message and the page read the picks only.

6 entries: 6 open, 0 settled.
Of those entries, 1 could have been placed at the $20 bankroll (1 still open); the rest are measurement only.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 153
- Model had no view: 51
- Edge too thin to size a stake: 31
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 8
- No reason given for the market being wrong: 7
- Edge too small after fees: 6
- Adversary defeated the thesis: 5
- Stake below the market's minimum order: 3
- No article could be read: 1
- No news found: 1
- Spread too wide: 1
- Blind estimate with no dated reason: 1
- Picks made: 3

Not gates: the model provider could not answer 10. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; The news search failed (rate limit or network); and 9 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-30 21:37 UTC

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

The price on the same kind of market: 0.8501 Brier over 1 resolved market the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-29  YES Next Russia-Ukraine senior diplomatic meeting by December 31
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15,
