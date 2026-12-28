# Polymarket suggestions

Updated: 2026-12-28 06:43 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 6 two-sided books and 94 multi-outcome sets.
- Markets: 2,088 open markets listed, 121 passed the hard filters (66 distinct events after collapsing 55 duplicate markets of the same event), 6 reached the full analysis.
- Companies: 10 watched, 18 stories, 13 new since the last check.
- Closest call: Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (stopped because the model provider could not answer).

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 6 markets it looked at, and 1,645 hour-long windows in their price paths, the YES price moved a median of 0.4 points in an hour, and moved at least the 6 points it needs as a minimum edge in 51 of 1,645 (3.1%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 6

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 6 two-sided books and 94 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-28 06:43 UTC
- Previous completed run: 2026-12-28 05:43 UTC (59 minutes before this one)
- Open markets listed: 2088
- Markets passing the hard filters: 121
- Market feed health: ok (2087 of 2088 markets well formed)
- Duplicate markets of the same event: 55
- Markets screened without a model call: 12
- Markets that reached the full analysis: 6
- Model calls spent: 3 (ceiling 8)
- Markets that reached the model: 2 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 34, Geopolitics 14, Crypto 9, Economy & Fed 3, Sports 3, Politics & Elections 2, Companies & Earnings 1

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 6
- No article could be read: 0
- Model had no view: 0
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 2
- No model key configured: 0
- Stopped by the bot's own record: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 0

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

Run notes:
- Santiment: cached from 2026\-12\-28 04:18 UTC \(2 hours old\); no call made this run\.

## Closest call this run

Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (Economy & Fed) stopped here: the model provider could not answer. That is the furthest any market got this run.

## Result

Nothing to report: no market could be evaluated, because the model provider did not answer. That is not a quiet market.

## Companies and sectors

Checked 2026-12-28 06:43 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla's \(NASDAQ: TSLA\) Robotaxi Cost Edge Sharpens As Waymo's Chinese Van Tariff Exceeds An Entire Cybercab's Price \- Foreign Policy Journal](https://news.google.com/rss/articles/CBMi7wFBVV95cUxNbGxRZEFic21QMUpnRzZyMjZZUkdhSlBEUjdjemNNX3RhVTJqSFRBSjlkUFRIbVJfX3VhaUdmUENBckFqS3ViSXVGQnNldXoyZHdDbnJnUlN5cFduOU9CbV9uVGZ5RVoxamg3SkYxdWczZzlJNElDMnRtRmlFWW1Ia2NQdlRNSy0xanhpTjc1eXFHazVBeHRjNEYzWkgzaC04d3lQQTVVdnlfd3ZZWWZYOExmMWxvazhmdnpUVy1wazE2QUJxTFhWMl92X0REWkduakhkMVJ6VElPSlRYZkRyMXZ3ZEY1OFhzaWlMVEpwSQ?oc=5) - Foreign Policy Journal (2026\-12\-28); headline only

### Banks

**JPM** JPMorgan Chase
- [JPMorgan Chase: AI Giants Face $930B Cash Flow Black Hole — Could SpaceX Be the Unexpected Solution to Plug This Massive Gap? \- eu\.36kr\.com](https://news.google.com/rss/articles/CBMiU0FVX3lxTFBvLVg5VW1zeTBIS3J1NnpTbkd4ejlkbTVfSVF0YUo3ZWRmd0JrQ3g2TUxIbWlTYWNvWXRJWXBtbUwwQi16cU5lZDlNT2tsVzgtTlV3?oc=5) - eu\.36kr\.com (2026\-12\-28); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [George Soros Fund Picks Meta Over Apple as AI Investment \- 조선일보](https://news.google.com/rss/articles/CBMijgFBVV95cUxQUmhhTndTTExRU2toU0NpaGFTUnctaUdrM3VmZUxLLW1QOURkcUFuYjZ4WUNzZ2dTdlpXZlZaRGo4SnMzSzdrVHRvSjRZZmpmMXVwX2ZrNlpSWFpRcjIzVkJHQlVqVTNDZlEwSWoxeGhDa1FYemVuTEZNYlNDRFFtRWw0YUJrajZ5dmpNUzNR?oc=5) - 조선일보 (2026\-12\-28); headline only
- **NEW** [Is Apple's profit turning into cash for NASDAQ:AAPL by chanceuponatrade \- TradingView](https://news.google.com/rss/articles/CBMijAFBVV95cUxNRzFBTkxyQlJJcThOclprV1lLSVU3azYwOWw3UVk1VTlkekZfQUdFLUZZaks2ZUd2QlRfb2MyOEg4OW93YTJYZ3NEMzctWldiYnpKUGlnSDBxTjFySU4wZGtOREhCdFdKMzRJZHo2c2x2bC05Qjg1ZE5UaXBsUnhRVUN1X1pneXVsR3FyQw?oc=5) - TradingView (2026\-12\-28); headline only

### Energy

**XOM** Exxon Mobil
- [Exxon Looks to Ditch New Jersey Incorporation for Texas Homecoming \- EnergyNow\.com](https://news.google.com/rss/articles/CBMingFBVV95cUxPeEhYRE5hV0NUcG94WE5zaWZoU011OUpqNEI5TWFlM2gyVWpBSzdKMzdUOXBhcnFUbXFiR1Z0aVg1dTI2U0tuRy1TaGJqSENTdDJyd2NRMUQzeXVkMGxsSXdQdlpTTG5oVUUtZlVYSnJuZDJIZDRTTXN6YXRldk9fbGZWMWFpalhneUJHWnRQTWhWdW5wYk9fSm1mcjhUUQ?oc=5) - EnergyNow\.com (2026\-12\-27); headline only

### Healthcare

**LLY** Eli Lilly
- [What Does Eli Lilly \(LLY\) See In Its $18 Billion Genetic Medicine Bet? \- Yahoo Finance](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOZWE1VXBJZjIxNUZHT1JoQ0JXYmV5cGJwbDFNUk04aVJiUWRoQ25vVHZlMU5hODlWZ3ByN0J1QmV6VWNXLWx2bzlwMzJPQWVaSDZGckQxUTQzMXVENjBBZzZ1NmxOREVJQy00TWJ0UXdnVE5CUHluS2RHbjhnTkxGV2llMGRxcVFNTUNr?oc=5) - Yahoo Finance (2026\-12\-28); headline only
- [Eli Lilly Earnings Date 2027: No Date Yet; Was Feb\. 4 \- FourWeekMBA](https://news.google.com/rss/articles/CBMiY0FVX3lxTE5SLTNwLW4tLTdVdl9pUnBfbmtQSmRMV3lxZUVXRDRZdWdUTl9odnNxR3dtYm1OOUlzYTdNQ1VpU29CbS1sanF6MExCX1EyUG0xMmJuRDFzM2Y0SFotUG5xNC14QQ?oc=5) - FourWeekMBA (2026\-12\-27); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet hisseleri gece işlemlerinde yüzde 0,89 düştü \- Borsatek](https://news.google.com/rss/articles/CBMidEFVX3lxTFBoaDA2bkxCRk9sTTJVRUZFcDlpRjFnNXJSWTZJcVZfVE04UjRGdFBLUVJhYmd2Rnc0RDVMa3VxWi1zcjgxX0pPa1Vfa1NEUXJ5bDB1ai1ESU9Ld3M2YTYxQ2ZpLU05cV8tZjh0OW9QMlVOdklk?oc=5) - Borsatek (2026\-12\-28); headline only
- [Alphabet gives investors about $102 of indirect exposure to SpaceX and Anthropic per $1,000 invested, the author says\. \- Pluang](https://news.google.com/rss/articles/CBMifEFVX3lxTE5tVnVKTFE3Z0p2dzBrdS10a2hHcG4zYmk0OGFMaHh2LVE4NzhqSGNqSGFqSmFpSC1UeTl4SGY4a3BKQ0xTQUdxNlp3cFg1TmNrM3U5dmR0aUxaVkRTTXQ2X2ZEbUpvMkI4RDBDcDI0d0JoN1VQeEZRMGxpS2o?oc=5) - Pluang (2026\-12\-27); headline only

**META** Meta
- **NEW** [Meta Lawsuit Reveals Employee Concerns Over AI's Impact on Publishers \- Gadgets 360](https://www.gadgets360.com/ai/news/meta-employees-knew-ai-could-affect-publisher-revenue-filing-shows-report-12520092) - Gadgets 360 (2026\-12\-28); headline only
- **NEW** [Amsterdam judges slam the shutters on Meta’s smart glasses \- Indian Television Dot Com](https://news.google.com/rss/articles/CBMilgFBVV95cUxNT1ZTb2lnQXl0UUw3Y1dYd05pc3ktalh0S3hKcXdZejZETENDcFp5VDJ6dG9LY1l0QkxXdnd6cldpMlhQVkVUSUUzcGJncDNEZXRkUUgtTEVtX0ZtYV9kWDNuWVdybHJTVi1NX05QVFhDNlI2UXVpVmpwNnlmemFOM3FwWXRVaFhfSTg2dnpCX3RhOFZ0N0E?oc=5) - Indian Television Dot Com (2026\-12\-28); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [\(AMZN\) Rein Security Hacks Amazon Health AI, Exposing Risks \- GuruFocus](https://www.gurufocus.com/news/9272828/amzn-rein-security-hacks-amazon-health-ai-exposing-risks) - GuruFocus (2026\-12\-28); headline only
- **NEW** [Amazon lets software order ad studies\. The measurer may be Amazon itself \- PPC Land](https://news.google.com/rss/articles/CBMikwFBVV95cUxQXzkxM1VCMm1HTGIxVEhsSnNsMEpCUVNCZHJ2dXZkdDI5SVdiMENMcGN3RUJNbWR3WEFqRWhkSjJZVC0zVTRhMUl4MHFPYWtUcU1BT09SRUp5azZzNlJJQVVIdExDbHVXWEJqRzVSbTJQRmhLWXpIUVFhT1NBUTRXOVRVTDdxcGRndDRFbGh0al9aNk0?oc=5) - PPC Land (2026\-12\-28); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Nvidia EUV Capacity: 6\-9% of World Supply, Epoch AI \- shattered\.io](https://shattered.io/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-estimate-dec-28/) - shattered\.io (2026\-12\-28); article read
- **NEW** [Singapore prosecutors charge Megaspeed in case linked to Nvidia chips \- Yahoo\! Finance Canada](https://ca.finance.yahoo.com/news/singapore-prosecutors-charge-megaspeed-case-061513987.html) - Yahoo\! Finance Canada (2026\-12\-28); article read

### Software

**MSFT** Microsoft
- **NEW** [Microsoft CEO Satya Nadella Questions Whether AI Is Actually Making People’s Lives Better – Warns ‘Golden Ages’ Need Agency \- Yahoo Finance](https://news.google.com/rss/articles/CBMiowFBVV95cUxQbHFXX3RnMFpxU1Zxa1hVS3h1NWd3b1BLTmZiNDZ0OXZpZ08yOXBOVHFVTFp4QjFZSXBkT1hVWm10U25kenc5LXpGMzVOUXpVVkNZQ0hZODRUWnUtSE9RTUx4bFlYOVUwdGJON0doOGw2SXBid0d4MVZ1cFNTT0prVE1MQjliak5OQ2ZhbUhqNC05Z3VzNXY5Rjl0aURsaTlSUEtF?oc=5) - Yahoo Finance (2026\-12\-28); headline only
- **NEW** [Citi Cuts Microsoft Corporation \(MSFT\.US\) TP to USD650, Maintains Buy Rating \- AASTOCKS\.com](https://news.google.com/rss/articles/CBMilgFBVV95cUxOSTdIZy1WVlk1MXA0Um11Q1FqLXpBNnJpOFZhNGt3UXpZLVBCc1lGcE1fRGxOMW5lX3hmWHZlV0FyRGJOZ2RkZlNtMDRsbFBET0Vwa0dmMVZCYmZqelY1XzFoSFhVOXQybk8zc0lUdG53ZnQ5NjRtbTE4RTBrejBOaW5JZTg0eW43dlhGLWkwSS1MOWdrUHc?oc=5) - AASTOCKS\.com (2026\-12\-28); headline only

Company watch: 10 companies, 18 stories, 13 new since the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 177 model calls and 2504 seconds over 78 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 115
- The model provider could not answer: 56
- Question date contradicts the resolution date: 6

Gates that have not fired yet: Model answer unusable; Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; and 13 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-28 06:43 UTC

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
