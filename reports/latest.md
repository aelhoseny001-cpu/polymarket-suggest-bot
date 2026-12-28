# Polymarket suggestions

Updated: 2026-12-28 21:25 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided pairs and 84 multi-outcome sets.
- Markets: 2,096 open markets listed, 98 passed the hard filters (50 distinct events after collapsing 48 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 18 stories, 15 new since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 61 minutes over the last 23 intervals (the workflow asks for 15). Across 12 markets it looked at, and 3,146 61-minute windows in their price paths, the YES price moved a median of 0.3 points in 61 minutes, and moved at least the 6 points it needs as a minimum edge in 84 of 3,146 (2.7%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 8 two-sided pairs (8 order books fetched, 8 second legs skipped as already too expensive) and 84 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-28 21:24 UTC
- Previous completed run: 2026-12-28 20:43 UTC (41 minutes before this one). Over the last 23 intervals the record shows a run every 60.6 minutes against this 15-minute schedule: about 75% of the slots the cron asks for produced no run. GitHub drops scheduled runs under load, so a quiet report here can be the schedule rather than the market.
- Open markets listed: 2096
- Markets passing the hard filters: 98
- Market feed health: ok (2096 of 2096 markets well formed)
- Duplicate markets of the same event: 48
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 1 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 24, Geopolitics 11, Crypto 9, Politics & Elections 3, Economy & Fed 2, Companies & Earnings 1

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. It is asked again at 2026-12-28 23:24 UTC, 2 hours after the last real check. The wait stretches while it stays down, so a week-long pause costs a handful of probes instead of one every half hour.

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

Run notes:
- Santiment: cached from 2026\-12\-28 04:18 UTC \(17 hours old\); no call made this run\.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

Checked 2026-12-28 21:24 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Banks

**JPM** JPMorgan Chase
- **NEW** [JP Morgan Chase & \(JPM\): Six\-year S&P 500 futures\-linked note with 40% buffer \- Quantisnow](https://www.quantisnow.com/insight/sec-form-fwp-filed-by-jp-morgan-chase-co-6841228) - Quantisnow (2026\-12\-28); headline only
- [JPMorgan Increases Bet on World's Largest Bitcoin Treasury Firm by 50% \- Cryptonews\.net](https://news.google.com/rss/articles/CBMiWEFVX3lxTE1yenFmZHhXcG8zdk1hN1lJaXJBWndOeEVfcEtDRVdma0hpQU1BdGxIcnN4UmowWndtbW5ScEF6bERGcDJXeDljSHpid0k2eTNhRjhTZFVWdzc?oc=5) - Cryptonews\.net (2026\-12\-28); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Judge orders OpenAI, io Products and Tang Tan to produce files in Apple trade\-secret suit \- Crypto Briefing](https://cryptobriefing.com/openai-ordered-produce-files-apple-lawsuit/) - Crypto Briefing (2026\-12\-28); article read
- **NEW** [Apple dividend paid in USDC reaches 20 Solana wallets \- Crypto News](https://news.google.com/rss/articles/CBMiakFVX3lxTE5GSEs2MVBCMUwtVnNfeFRib3A2LTRjUG5BOUljc0JCTktYaUlCMHBRX3NLSlVuOVNXU3d3cHp0ZjJ2NjhTdzJHa2VqV0g4Y0hWQmFLQ2R3azVJM2k4T0lrSGRiWEZiVVJITVE?oc=5) - Crypto News (2026\-12\-28); headline only

### Energy

**XOM** Exxon Mobil
- [Cuba Attack: Who Benefits? Exxon Demands One Billion \- AktienCheck\.de](https://news.google.com/rss/articles/CBMic0FVX3lxTE01MC05RFZlN2NIRXQyS0pud2Rib2g5UEpfX0VWNFVUYlhUZnhvZlJ5cmlCVFB6ZWhBaVBPa0xqVU1zc3Q3M0pXWTRHOXN4bFJ3R2dnaExPUmM3NGpQM3hFWkdERnNsSThGdWtVYzlTei1FSVE?oc=5) - AktienCheck\.de (2026\-12\-28); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [The Obesity\-Drug Race Just Got Reset\. Here's Where Lilly, Novo, Viking, and Pfizer Stand Heading Into 2027 \- The Globe and Mail](https://www.theglobeandmail.com/investing/markets/markets-news/motley/9457630/the-obesity-drug-race-just-got-reset-here-s-where-lilly-novo-viking-and-pfizer-stand-heading-into-2027/) - The Globe and Mail (2026\-12\-28); headline only
- **NEW** [Eli Lilly’s obesity\-drug lead appears strong fo\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMijwFBVV95cUxNODBMYTljXzRqdVpNMHdZLVRqb0pDTE9FSUdfcTdDVzk1cHM3U0lFVXZDc3NFb0d2Nl9VVTFxRW9VbHFtRmFUNExvYWJlTTZHQkx1dGR4ODRlMUI3YlVHS3VLbS05Rk0tTUVURV9nSktCTjBSLUJkZUpIWkNhMXhJeTFnNE9BRk5jbnZpbzE5NA?oc=5) - Pluang (2026\-12\-28); headline only

### Internet and advertising

**GOOGL** Alphabet
- [Alphabet Stock Has Plenty of Wall Street Support\. But There’s a Catch\. \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMisAFBVV95cUxQSzdvMjhkYVlRMy15TUZKeUdMWEdfNzh6ZmlTZ0FnaS1UblE4Z1pQUExJMDhYSUxtOVpXT2Rma3lsZXk1M09FRl9Ga0FRVWFjblZQdUswUmlaYUk0WnhiUWtETlFPd0VtUUt4OFdhVkREWXNqV3NDWmVaaUtacXFDeGo2MEYzMk82WmJKUDI2ZjRvM200MlNxWjV4dnlyMkpkYk5zMlRiT0RFY3pIN1ZqVw?oc=5) - 24/7 Wall St\. (2026\-12\-28); headline only
- **NEW** [Alphabet Inc Class C \- Google](https://news.google.com/rss/articles/CBMiaEFVX3lxTE9qaENJMk43cHBqSnI1OHF1S0ZZbEd2TDRra3dLQWRGeGp1V3N2Q0VpRDNwQWMtR0w2OFFOYVp3YTFjOWc0U0RiV3djcFU2azctLWE3VFZ5NWxGUVNkMDJWSVVRYjFfVXhW?oc=5) - Google (2026\-12\-28); headline only

**META** Meta
- **NEW** [Form 144 Meta Platforms For: 28 December By Investing\.com \- Investing\.com Nigeria](https://ng.investing.com/news/stock-market-news/form-144-meta-platforms-for-28-december-93CH-2877148) - Investing\.com Nigeria (2026\-12\-28); headline only
- **NEW** [Meta Stock Has Gained About 30% Since Nov\. 20\. Here's the 1 Number That Could Change My Mind About It\. \- Yahoo Finance](https://news.google.com/rss/articles/CBMilgFBVV95cUxNNEtxcmQ3bmhPSThJWGlXeldvWUsxek43dkNmUmdvRkZ0SFhfckh2UTBtclhyaEx3WE5URy1hYnNONUNHY0RBWUlLTWdJVkw4eDljNGEwRXdPakNWVklIOWdJdlVyWUVscmNpVlE2VDFhQWVvQkF3NHlIWThQWDVUNlZWaUlva0RqSExyOHg4RXNNWk9icHc?oc=5) - Yahoo Finance (2026\-12\-28); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon Prime Subscribers Could Get Almost 50% of Their Money Back Following Lawsuit \- Gadget Review](https://news.google.com/rss/articles/CBMisAFBVV95cUxPcXVSN2pwUUdoblNjeGdRcHNnVlFPVTF5X1U4VGxBTlVZY1B6aE9ySkE3TFM3ZzVGNy1EYmFwaHMwcHZkczJPZ1V6YjBwS0tIZURteGNtTWdpS3cxbkdBNndOS0c0Zkh6SHVzb1hFdkJqeFRGY0VLZVRubDhYQ216QWUwbXhaUjl6eklvRS1nUFR0b2pzMEotM2lsenk4dEdTN3g0LVFUZEdtQm1hYVBldQ?oc=5) - Gadget Review (2026\-12\-28); headline only
- **NEW** [Amazon has added 5,000 satellites to its Leo pl\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMijAFBVV95cUxOdWVQakktdC1EWHdPTEVWV21VS19RcTdXZUFhMGxBdS1wT2JGaXdraWNsbTBHOUtTcWU3a05rdkIxeFFpWDJfVFVCMWJXclkyRVpFZ3NlTVUxYUhYWDdKNml5eW1ieFVRTzU3ZmN0RjlVYnFoTzZ4Y0RoTUhBd1hJQWtWampMVXpKRnVOMg?oc=5) - Pluang (2026\-12\-28); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Hive chairman says strong results get lost when Bitcoin and Nvidia fall \- TheStreet](https://news.google.com/rss/articles/CBMisgFBVV95cUxOZXFtaE5pQjFYcUVJT19hSXR2bG9HcjdQTDZpNjdJNXlOQUVQbUQ4Mkw1bVQ5SzdPS3Y1RDRISUp4QndiUUZWUUktUXNYc2k4RV9TVzYyVFF3N2ZMMUp2bGd1YlI0ajFQUXpIU0N5Y0UyLTdJMWVhREl4bnJBMFJpalpyMWdydW5pMDJCMG1QcVJsam9lVHhzUjB4MURUeGdzSUEyV09zbTczLUF0UkVIRWJn?oc=5) - TheStreet (2026\-12\-28); headline only
- **NEW** [NVDA INVESTOR ALERT: Bragar Eagel & Squire, P\.C\. is \- GlobeNewswire](https://news.google.com/rss/articles/CBMi0gJBVV95cUxPWFl0cTdialdoQ0xFREpWa3Axdk1qLU1ENkEtZ0xlejhmRGhqcTNmSXBnR3k5eGJtbjJRRjRrZlo5WHNKWlhZNGNxaWl0Q3F4R21UcDAwTllVbXZJaV9oMGNta3BMa0RyV3I3RHBzVlk5eEV0ZlNhWTEtdWdFdXMyU3VPSFQ0eDA5djRnTExOakZLVnlNSHVSWWxJN0FwaDBtZmVMcWVqVXN6M1VCM3Y3R2t0SFhjQWluc1hiNkR3N1Ayd0IyOUlSRE5BVXR5RzVGMzBBcXhYVTkzT0hUektVTzljR2RpU3VKdjdPUjZjWlMwS3oxdUVCUDRoX2tRT2dCd3p2TXdUT3ZORXByTEhlZERldGxQSlQwb1hjMWdnNGVlUEFPZVNrSUVYbVdTY1luUTNXcWtXWGM2ZEExUjFsMXo0MXlpbWRncFlCdndWTWpWZw?oc=5) - GlobeNewswire (2026\-12\-28); headline only

### Software

**MSFT** Microsoft
- **NEW** [Budget Season Looms As Enterprise AI Adoption Gaps Threaten Microsoft's \(NASDAQ: MSFT\) Copilot Revenue Model \- www\.foreignpolicyjournal\.com](https://news.google.com/rss/articles/CBMi6AFBVV95cUxOd0NRb2JiSV8yWHUxam9HUFBpWlUtdy1iMnRtMEpqLVpvSFpleDJKbkZYdWZ5ZVZ4ekhPLUdmVEc4QmRuZ0YtQWR0RGhPNnJXQXZTRnFyZ2VRZHBZMUdJbG0ydnhfWDAzc1dmdzNsX3Y5QUdWMkhROXh2OE1TeEdaenZBTmlTd3VsX1o1U1l6TklQTVc2UjBFV0ZlUjhUN1RNQTVhajlodFc5ZWNqWk1ubHB5SWVmMHY0RTVhUjF4ak1mSHZSMkM5YmpwckNsMDFzSUNNRV94UDBxT2pPcmkwbWE4X3lJMGxz?oc=5) - www\.foreignpolicyjournal\.com (2026\-12\-28); headline only
- **NEW** [Microsoft \(NASDAQ: MSFT\) CEO Nadella Warns AI Era Could Mirror Renaissance's Dark Side As Stock Slides Toward First Annual Loss Since 2022 \- www\.foreignpolicyjournal\.com](https://news.google.com/rss/articles/CBMikAJBVV95cUxNYUZqeUFRR3lONEgta3ltOU91SThnNmtiREJ0LW1hdkpIN0ZsbzZScHFjdlhQcS1wdGozTk1PbzVMYWlfbkFySm5oWlQtQ2QyM2stODJNOGhkMGVwWFJQVE82cEM0LWJQRHUyWUdwY19jNDZkblRZNThHbHpmOXd3SVBfQUJnRXVsQ1psbkJkMHNZekdGY1d3Ym9sZWRkWlBoeUZPZ01xUTduYjVFbDBNY0JtNkZLUjN5YzN2Rlh5RHJPVkwyQzZ0TmpsN1BKMnFYLVptaXJHdm9aWHVRdG5RbmlLZ05aNnFHWWxTdGtGY284ZXFfU1J2NVVjQXRqUnZtLVBVZ3FFQWZ2WDhsdktPQw?oc=5) - www\.foreignpolicyjournal\.com (2026\-12\-28); headline only

Company watch: 10 companies, 18 stories, 15 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 181 model calls and 2717 seconds over 92 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 70
- The model provider could not answer: 34

Gates that have not fired yet: Model answer unusable; Order book could not be read; Question date contradicts the resolution date; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; and 14 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-28 21:25 UTC

Suggestions made: 0
Resolved: 0
Still open: 0
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

Nothing has resolved yet, so there is no score. That is not
evidence either way. Come back after a few weeks.

### Paper stake: base size

0 resolved suggestions so far, which is too few to size the paper stake on. It stays at the base until 8 have resolved.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.
