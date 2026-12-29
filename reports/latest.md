# Polymarket suggestions

Updated: 2026-12-29 05:00 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided pairs and 83 multi-outcome sets.
- Markets: 2,099 open markets listed, 121 passed the hard filters (55 distinct events after collapsing 66 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 20 stories, 16 new since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 60 minutes over the last 23 intervals (the workflow asks for 15). Across 12 markets it looked at, and 3,083 hour-long windows in their price paths, the YES price moved a median of 0.9 points in an hour, and moved at least the 6 points it needs as a minimum edge in 308 of 3,083 (10.0%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 8 two-sided pairs (9 order books fetched, 7 second legs skipped as already too expensive) and 83 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-29 05:00 UTC
- Previous completed run: 2026-12-29 02:59 UTC (120 minutes before this one). The workflow asks for a run every 15 minutes, so about 7 scheduled runs did not reach this record in between. GitHub drops scheduled runs under load, and a run whose commit failed leaves no trace here either. A missing report is the schedule or a failed commit, not a quiet market.
- Open markets listed: 2099
- Markets passing the hard filters: 121
- Market feed health: ok (2099 of 2099 markets well formed)
- Duplicate markets of the same event: 66
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 1 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 28, Geopolitics 11, Crypto 8, Politics & Elections 3, Economy & Fed 2, Companies & Earnings 2, Sports 1

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. It is asked again at 2026-12-29 05:40 UTC, 6 hours after the last real check. The wait stretches while it stays down, so a week-long pause costs a handful of probes instead of one every half hour.

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

Run notes:
- Santiment: refreshed bitcoin, ethereum, solana, xrp at 2026\-12\-29 05:00 UTC \(call 1 of 2 today\)\.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

Checked 2026-12-29 05:00 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla \(NASDAQ: TSLA\) Cybercab Hits Austin Streets As FSD Subscribers Double And Q4 Delivery Test Looms \- Foreign Policy Journal](https://news.google.com/rss/articles/CBMi4gFBVV95cUxPYTc3ZlB3TWlEQ1dBc21SUjFZd1ZidGlsYVhZTHVDaHNPTHE2YUtFWGVNVFBUdVFZWUJhZjRNR0xTUVFLbTZJOFpYUmE2MlZqOUg4MXFsczR6NGVGaE5YYWVhUVFobUlhNVZWSnFPcTROZFZGRjVOU19HUWZnYWpvQUhJVGVJRklkZVJBOU5LSFBLZm44aW05TG1sN3JhWmdaRDlhQUE3TDhrYmZHM3ppWVZZYk5za1FHRGpkdEJUUWxDamRIMWRhLVhNdk91a1FPUW9JQ3cwWGNHb3dxRlh2c1d3?oc=5) - Foreign Policy Journal (2026\-12\-29); headline only
- **NEW** [Man Takes Tesla Cybercab In Miami\. Then Something Unprecedented Happens \- BroBible](https://news.google.com/rss/articles/CBMiggFBVV95cUxNR3VRV0ZoLWw4Y2ZJbzNpT0JFV09sMHR0RllxSC1XRUhVcHFmaDhpVWtpbXNCMVNITUhLV0NNRUdGNzRudVozWXBrVEFMSFF3dS1USGxEYWMyT0RYNlhEWWF6ZU4wbURuX1RGZ2pCajZpWVpwaWJIRlYtZHo3dHhDUUZ3?oc=5) - BroBible (2026\-12\-29); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [Is JPMorgan Chase \(JPM\) a Bargain After 0\.0% Drop? \- GuruFocus](https://news.google.com/rss/articles/CBMijAFBVV95cUxPakkyb3dreGVJSW5STFJhbE0wUUgyMFZBRDZsemVGeFMtZEl1ekNPbTduWGdYZXRIMHpFQmVJbXRwa0lxUVB4UlR4cWJueW90ZF9qUFJPYjUwZHJlZG41eG9rOXVlZElQenpTY0RTZzFqMThZYnM2YUJZZWNGbzRQc2pSZ3huY3M0Yk1mVQ?oc=5) - GuruFocus (2026\-12\-29); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple’s former retail chief says he had to rethink how Harvard Business School taught him to manage people \- Yahoo Finance UK](https://uk.finance.yahoo.com/news/apple-former-retail-chief-says-040051995.html) - Yahoo Finance UK (2026\-12\-29); article read
- **NEW** [How Apple Beat Its Rivals During a Turbulent Year in Tech \- WSJ](https://news.google.com/rss/articles/CBMilgFBVV95cUxQQmN2TWl1NU9IVElVS2xKMGJMMFg4R0ZRUnl3SjZBNGpFRFh0MHFsNHg4X1NxM1hsWTFrQjNiR182cmc2TFdQQTBkR0pzdXBMYUs0WDEwdzU0aWxqTVU0NXVsU25jRFBGR1RyMldBcU9lSEVPT0pSZ0tsMlpDUUxEWTVqN0NVNkxmN3UxeVB2c3dPTGw0YkE?oc=5) - WSJ (2026\-12\-29); headline only

### Energy

**XOM** Exxon Mobil
- [ExxonMobil Stock Into 2027: Can XOM Grow if Brent Falls to $85? \- HK MoneyClub](https://news.google.com/rss/articles/CBMipgFBVV95cUxOVXpwMkJfOGNqTlVaRlc1aHZTQmZKbDJ2YnloY0w1OS1FQVdhWFJCdkVQaFZQUGlyaWthMTF1Z0JYNGU1a3Y1b1V3YnBZbzJwZFBERGxvYVcwTkVMTjZuRlYwei1JZU9MVVNZd2t0UHUxT3dHX216RHZpeE5jQ21XbnhuRk5ZdVRVY0lsQ2RRU3FGdldYNC1PZHZsTGliemFEM3dVUWdR?oc=5) - HK MoneyClub (2026\-12\-28); headline only

### Healthcare

**LLY** Eli Lilly
- [Eli Lilly and \(LLY\) Falls 0\.3%, GF Score 93/100 \- GuruFocus](https://news.google.com/rss/articles/CBMihwFBVV95cUxPNmd1dGxvaXYtNzYwSUlaZkozYkdRNnZ4RXpLSEtVNnNNbDBlTFJUektaUFlpZmlBMG9xWVc0S3YtaWIzUEFRLWctZGI5aVNuazBPTVlTTmtPVmI1VDd4clk4ZUc3bEFtQTJ0aU1KUTBIMkhyQ3R2ckUtdjVwX3pxUVNRZVNBOWM?oc=5) - GuruFocus (2026\-12\-29); headline only
- [Eli Lilly Poised for a 10th Straight Winning Year: Here’s What Happened in Year 11 Last Time \- TradingView](https://news.google.com/rss/articles/CBMi5AFBVV95cUxQZFBtT2puZ0tEQjJ0Zjg5N3lJXzNBR1E3WDlneVZNVUZOeTB1M1BzUWJlRlptYjNfVmVTNXlINC1KbXBENWZkdmhma1doM1FLbUZOcjA1UVdiY25GMlRxWDV5VVRtQW5GcHBPcFJhQS12WVJUN2ZLYWxNOTlzUVpyQVVJYWFvN2JlSGFqQUw2Q0VvMnVIQjNpYnFmQzlER1Y1VkhSaFJVX0h2NXk1bHlMN1ZjblRCTmNRcC1KUkQ0eHRXNU4wZEhCNHZqeXE3b0FQY0xsN2VHaGY2aDczaHhKclBZV3k?oc=5) - TradingView (2026\-12\-28); headline only

### Internet and advertising

**GOOGL** Alphabet
- [Alphabet \(GOOGL\) Down 0\.9% but Still Overvalued \- GuruFocus](https://news.google.com/rss/articles/CBMiigFBVV95cUxPSHJ3UWJkYXpSelhhR0tjUzRKR3lUUVl3U1Y3Q01MZF9aRldXYW5ablNXUWNhYVZCVVd3anFLQmlOOUJ1Ykd3a3I5ZUY3SFc5RDhYQW9VcXBadGszc25SLUlIZmNoM2lYUjhjRTlYdUx1a2xmYTI0VWJDMEx4d0VmYUU4azJSWHZIaGc?oc=5) - GuruFocus (2026\-12\-29); headline only
- **NEW** [Alphabet faces U\.S\. inflation risk as traders watch Federal Reserve signals on future interest rates \- Traders Union](https://news.google.com/rss/articles/CBMijgFBVV95cUxNNWp1RG1FU2N4Sld2VnNLa0Z4YkdoSkRqOEdjVWVGcWhrc2EyUF8wN1lPQkcxZ1VmaFpmbXVfX3Y3MUNCYnRmMU9hTk9sQjFmbWJCQ0FISjljVmotYkYxM0RqR2tVY01wckNoNktfRklSdHBqSEN2TWtEUDFKVFNKLW1wZy1TOXFUZ2Z6dU53?oc=5) - Traders Union (2026\-12\-28); headline only

**META** Meta
- **NEW** [Label, don't delete: MeitY tells Meta to fix automated takedowns \- BMI](https://news.google.com/rss/articles/CBMiwgFBVV95cUxPMDFveFZRLUk0Z3poZHNvTjE1dHc4M0FuNVJLRlBCWmQ5bE9oUGF5YWFfNDFzX1F3c1FlYjdGSE9FaVZvc3lmU0V6TmpuTk5yZHFCUERkc0gzVG5XZFFJRW9FdXVxTExfTkZLQkpuQlZuRVVJMlRJQ3RWdFJoSjUwRkJsSHR0ZlBDZ2JoT1pQMnUzNHNxamZiN25jZU83OXUxVUpnSXVFSjhqTHY1YWdIYUV5UmhGTWJ4emFUMEpja2xQZ9IBwgFBVV95cUxPMDFveFZRLUk0Z3poZHNvTjE1dHc4M0FuNVJLRlBCWmQ5bE9oUGF5YWFfNDFzX1F3c1FlYjdGSE9FaVZvc3lmU0V6TmpuTk5yZHFCUERkc0gzVG5XZFFJRW9FdXVxTExfTkZLQkpuQlZuRVVJMlRJQ3RWdFJoSjUwRkJsSHR0ZlBDZ2JoT1pQMnUzNHNxamZiN25jZU83OXUxVUpnSXVFSjhqTHY1YWdIYUV5UmhGTWJ4emFUMEpja2xQZw?oc=5) - BMI (2026\-12\-29); headline only
- **NEW** ['Today's Your Last Working Day': 4 am Emails That Shook Oracle, Meta Staff \- NDTV](https://news.google.com/rss/articles/CBMixgFBVV95cUxPenI3aFpfeTd1MlhzTG90TUhxUkFHRFhWNm1rWnM2cDBzRGtiWi15QlNiUWp4QzZjVUhGOWJPa0k2a0ROREJGeXNDbUM1ejlIZlc2RHI0NEpxb05zdU14cllicExrN2h2Q0tfRU5QMm1BaU9scmV1V2plbG51bjJTa1VVVVR1SlRaeTcxWlV0NS1RT1V4bkFuUkVPTWJvcE9MQ1VZZHp4enQ4S0RKeGJYNG8yTWx4MTJURUdmT284T3BPTmJnY0HSAc4BQVVfeXFMUFVKQm85Um9nOWZjZG1NSldPNllaR1k0UlVsTlFxczdmWThkajJ1TVhZU2VtVUo2MnRSb1JJaUhUV3ZMVTAzY2R3UW54WjU3bENIN0QxMURDY25zWkFhY1Rjbk5OdUlsNHFEWUNENkNSMHRLN2tnTEJ0bkpvcFN6cUVnV05vanN3Tm5pSG5MRC1WM0tDbVQxN1p5eVQwcGphZm9QWVR6eFZkdXlNN1Rwa1VKcDVxeDdidEctSVVRZ2hra2hwMmFKZ2c4ckJLTkE?oc=5) - NDTV (2026\-12\-29); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Why Is Amazon Stock Down? AMZN Falls 0\.1% to $274\.04 \(Dec 28\) \- Gotrade](https://news.google.com/rss/articles/CBMigAFBVV95cUxQSzBoMTVDeWZBeC04T2tYZng2OWFkVS1FWVd1OVQtanA1Uy1sUXUyMjVXOVhuQkFTVU5WT2JkWjNCWVpkdXNRY1RuT2w5bnk5Qm81RlpqQ01tYkJoSktDTnBudXhLVG1KdWJqeFdMamIxOEszUkVzbXpXTjVhQ1JNag?oc=5) - Gotrade (2026\-12\-29); headline only
- **NEW** [Forget GPUs for a Moment\. Amazon Has Another Way to Profit From the AI Boom\. \- WEEX](https://news.google.com/rss/articles/CBMizAFBVV95cUxQWWc2MkNaOGNGOHBTY0JoUVdEWjFSdEJSczhQRlFqWjE5aGNxaU1QdGdBZUVPRmJldGdPWG9Bc2Z0QmdHOFNrTmNwUHRPYXUwaUhJZkNvM1Y4RThkbTNyM1FVT0pKenIxWGJYdzJuUEVsaWJ3ZXZudXBBY29mTWVwdkVSVWxMUnVkSzhCXzdnVTBxbnNieWlYTTgyaDdXTXB1ZzFzVU83T05RNTRWYkhLcDZMQTdrTFRsRE9icExnbXlUU1NpZnZJMDVfcTM?oc=5) - WEEX (2026\-12\-29); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Nvidia CEO Jensen Huang donates shares worth about $126 million to charity \- The Economic Times](https://news.google.com/rss/articles/CBMi2wFBVV95cUxOdHF4Z01WQk56S1kwTll5MHpXa3U3b3owbFBSYVJ3RzRWRHhPeXJzbnMzM3hfa18zdnFGcEZrQ0pXT3Y4ekVQNmIxUlQyWl9lZWNKLURfTlNDVWhrVWFUZHVmQzcwX1VLSy1YTmdFOE9NR19hSW9wRkxacGN0RElwcURkeUk5anRySFFkdGt5S09tNUpZdEpKQzhCMlhCYVM1UjladGo5RHk1MEoxRzM0NkswSnN6UEczVVZlU2RKY01qeGxiQXR6YWJZc2pLVFg5LUQwUTFfYnJNTVnSAeABQVVfeXFMTTIteTNpQnRlMHdZUDFvRU1xZ09kSUpObjI2WFgtZmhyYzl5b2hUVnpOcTZVckVqYVN6MUxHaGRQR21xdkptcHNJaFhqYWR6QzdpWE1uank0bFlaUEI2WG5ENTMtRGxjUGhhZVQ5LTFaY1BOVTJ3aUljaUNmbk1Ralo4V2ExOVVpQ1hMdld5Yk0tQlBkVVZiTFIwaXdsUTh3WFlacEJEMF92bFpwczhxTDZvakwxSlB3SDVzeXZ3c1BkQ21Jek9GRGI2ZU9rRkpPVFlEZjZPbUF6SlNBUTc5UVI?oc=5) - The Economic Times (2026\-12\-29); headline only
- **NEW** [Nvidia Is Down Over 20% for 2026\. The S&P 500 Is Up 8%\. Here's What $10,000 in Each Could Be Worth in 2030\. \- Nasdaq](https://news.google.com/rss/articles/CBMiqwFBVV95cUxNOG1fRlU2N3R4ZEtsNEZYd1B1RzZkMjZiMmgtTG15a0tVQWVQN0xpUDFybGxwZDZKUTJNeU9iTFdGTEhILU5ka3hVZi1PNHdtZVFKN3dRQkh6Y0tGQTUxNHdUOUtyU2VkYmZuZVhfdWNPLU9uSDZ1M0FkbWxRTm1SYlBfSWd4MlZURXlNNm1rbHVEYmVfNmNieGp6QkxkWEtHbEJoWUlJUlFXVkE?oc=5) - Nasdaq (2026\-12\-29); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft CEO pours cold water on Wall Street’s biggest bet \- TheStreet](https://www.thestreet.com/investing/stocks/microsoft-ceo-satya-nadella-cools-wall-street-ai-hype) - TheStreet (2026\-12\-29); headline only
- **NEW** [FarEye, backed by Microsoft and others, files IPO papers for 4\.81 crore shares \- FlipItMoney](https://flipit.money/flips/fareye-backed-by-microsoft-and-others-files-ipo-papers-for-481-crore-shares) - FlipItMoney (2026\-12\-29); headline only

Company watch: 10 companies, 20 stories, 16 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 183 model calls and 2805 seconds over 98 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 61

Not gates: the model provider could not answer 28. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Question date contradicts the resolution date; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; and 13 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-29 05:00 UTC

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
