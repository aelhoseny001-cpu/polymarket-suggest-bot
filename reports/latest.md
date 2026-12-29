# Polymarket suggestions

Updated: 2026-12-29 00:34 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided pairs and 83 multi-outcome sets.
- Markets: 2,077 open markets listed, 119 passed the hard filters (58 distinct events after collapsing 61 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 19 stories, 19 new since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 60 minutes over the last 23 intervals (the workflow asks for 15). Across 12 markets it looked at, and 2,905 hour-long windows in their price paths, the YES price moved a median of 0.9 points in an hour, and moved at least the 6 points it needs as a minimum edge in 283 of 2,905 (9.7%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 8 two-sided pairs (8 order books fetched, 8 second legs skipped as already too expensive) and 83 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-29 00:34 UTC
- Previous completed run: 2026-12-28 23:40 UTC (53 minutes before this one). Over the last 23 intervals the record shows a run every 60 minutes against this 15-minute schedule: about 75% of the slots the cron asks for produced no run. GitHub drops scheduled runs under load, so a quiet report here can be the schedule rather than the market.
- Open markets listed: 2077
- Markets passing the hard filters: 119
- Market feed health: ok (2077 of 2077 markets well formed)
- Duplicate markets of the same event: 61
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 1 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 29, Geopolitics 13, Crypto 8, Politics & Elections 3, Economy & Fed 2, Companies & Earnings 2, Sports 1

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. It is asked again at 2026-12-29 05:40 UTC, 6 hours after the last real check. The wait stretches while it stays down, so a week-long pause costs a handful of probes instead of one every half hour.

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

Run notes:
- Santiment: cached from 2026\-12\-28 04:18 UTC \(20 hours old\); no call made this run\.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

Checked 2026-12-29 00:34 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla \(TSLA\) Falls 1\.9%, GF Value Says Overvalued \- GuruFocus](https://www.gurufocus.com/news/9273651/tesla-tsla-falls-19-gf-value-says-overvalued) - GuruFocus (2026\-12\-29); headline only
- **NEW** [TSLA: Court Closes Musk Tesla SEC Settlement Fund \- GuruFocus](https://news.google.com/rss/articles/CBMikAFBVV95cUxQV0h1UHZrUU1FVmZqVzloTHZuOHRsS2R5Zi1WWU5BSktpZ3RyMjRKd2RvaHZjSTRidXVBY2tVc1FkbVBSRlFCTU5kRW9NcURGZld0WkxqWE1zX0F5QUVjY3ZEaENLWHVtNXNPeDBxcmFwQVd0NE44V0pkTlRDNXZKamJsT2JYcldsa0FXNEd4N0U?oc=5) - GuruFocus (2026\-12\-29); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple \(AAPL\) Falls 0\.6%, GF Score 91/100 \- GuruFocus](https://news.google.com/rss/articles/CBMifkFVX3lxTE1QNDJJZllwSXM0UndndE5BbTJLMEJ4OGRodTlfb0lLeEVtTUt5LTNXWE5YMjZJdDVva3dta0l5RkVNNm1FZGlFQ045NkVvYnlJSUR0VnJuY09TLXE0WG1PWWV1U0VXakh1blpMaHltUzNJMzNsaHBOLThlSHEzdw?oc=5) - GuruFocus (2026\-12\-29); headline only
- **NEW** [AAPL Stock On Track To Be Top Gainer Among Mag7 In 2026; This Analyst Thinks Siri AI Could Decide Its 2027 Performance \- TradingView](https://news.google.com/rss/articles/CBMiigJBVV95cUxQVWwwWnUxdGNFUHljeGFQU2FxaXhZSldEdDFBT09oanhFTl9KUHE0bzdzckFQbnEydnl5c1ZiNGk3dm54b1NDbjM1SThxazV1S3R3Z3dveERqU0dNeFRwcDJkc1hzWUtRdHoyYlRONWhfc0JCVUtYWU9mMHhsVkdsNmJlYWpIQWVlMGFDaF9PaXo2c240N1l4SzNCSUc3SHVNNGt0R2dlR0FPc1U0cDJiMk1Zd1hjeHAzVWVVWnVVWkpCTGpOX0xwQWR5cktzcjZMaVd6WW1JZUhhdGJyNlV2Vjg3Smk0dU5oQWRKV3RiOTg3RF81QnVnUkh5ZmswQmw4TTF6UGZGLVh6Zw?oc=5) - TradingView (2026\-12\-28); headline only

### Energy

**XOM** Exxon Mobil
- **NEW** [ExxonMobil Stock Into 2027: Can XOM Grow if Brent Falls to $85? \- HK MoneyClub](https://news.google.com/rss/articles/CBMipgFBVV95cUxOVXpwMkJfOGNqTlVaRlc1aHZTQmZKbDJ2YnloY0w1OS1FQVdhWFJCdkVQaFZQUGlyaWthMTF1Z0JYNGU1a3Y1b1V3YnBZbzJwZFBERGxvYVcwTkVMTjZuRlYwei1JZU9MVVNZd2t0UHUxT3dHX216RHZpeE5jQ21XbnhuRk5ZdVRVY0lsQ2RRU3FGdldYNC1PZHZsTGliemFEM3dVUWdR?oc=5) - HK MoneyClub (2026\-12\-28); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [Eli Lilly and \(LLY\) Falls 0\.3%, GF Score 93/100 \- GuruFocus](https://news.google.com/rss/articles/CBMihwFBVV95cUxPNmd1dGxvaXYtNzYwSUlaZkozYkdRNnZ4RXpLSEtVNnNNbDBlTFJUektaUFlpZmlBMG9xWVc0S3YtaWIzUEFRLWctZGI5aVNuazBPTVlTTmtPVmI1VDd4clk4ZUc3bEFtQTJ0aU1KUTBIMkhyQ3R2ckUtdjVwX3pxUVNRZVNBOWM?oc=5) - GuruFocus (2026\-12\-29); headline only
- **NEW** [Eli Lilly Poised for a 10th Straight Winning Year: Here’s What Happened in Year 11 Last Time \- TradingView](https://news.google.com/rss/articles/CBMi5AFBVV95cUxQZFBtT2puZ0tEQjJ0Zjg5N3lJXzNBR1E3WDlneVZNVUZOeTB1M1BzUWJlRlptYjNfVmVTNXlINC1KbXBENWZkdmhma1doM1FLbUZOcjA1UVdiY25GMlRxWDV5VVRtQW5GcHBPcFJhQS12WVJUN2ZLYWxNOTlzUVpyQVVJYWFvN2JlSGFqQUw2Q0VvMnVIQjNpYnFmQzlER1Y1VkhSaFJVX0h2NXk1bHlMN1ZjblRCTmNRcC1KUkQ0eHRXNU4wZEhCNHZqeXE3b0FQY0xsN2VHaGY2aDczaHhKclBZV3k?oc=5) - TradingView (2026\-12\-28); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet \(GOOGL\) Down 0\.9% but Still Overvalued \- GuruFocus](https://news.google.com/rss/articles/CBMiigFBVV95cUxPSHJ3UWJkYXpSelhhR0tjUzRKR3lUUVl3U1Y3Q01MZF9aRldXYW5ablNXUWNhYVZCVVd3anFLQmlOOUJ1Ykd3a3I5ZUY3SFc5RDhYQW9VcXBadGszc25SLUlIZmNoM2lYUjhjRTlYdUx1a2xmYTI0VWJDMEx4d0VmYUU4azJSWHZIaGc?oc=5) - GuruFocus (2026\-12\-29); headline only

**META** Meta
- **NEW** [Is Meta Platforms \(META\) a Bargain After 1\.1% Drop? \- GuruFocus](https://www.gurufocus.com/news/9273649/is-meta-platforms-meta-a-bargain-after-11-drop) - GuruFocus (2026\-12\-29); headline only
- **NEW** [FILE PHOTO: An illustration shows OpenAI Dots and Meta Muse logos \- The Daily News \| Texas' Oldest Newspaper](https://news.google.com/rss/articles/CBMi8AFBVV95cUxNZ25tX3cxcUUzY2J4ZVphejdLbDZGSk9CelBpRnpiTzJIbE1ob1BPTlE5NXFjTzQ0ZHVZOEVjLXdjbmg1MmVxM0xpVWk4SmZudVFUQXRKRkRldkFpM2hYbmN3ckZ2XzJ3WFJ0cVFEcnlWUjAwelllakllWEZlZW8wcWtQT0ZXMEFuUkNrRjNNZzNxa3ZoNnNWYjI0M0dPdEd4clJkaVoyRW15a0RIbnh6SnA3dUcya2c5bXNKc0djdjBlWkJnSXVTQnlSLVZkbWRBYW0xaFpSQ1EtT1RDdFVqZTlEM0JJdlYzRk54TVMxNXc?oc=5) - The Daily News \| Texas' Oldest Newspaper (2026\-12\-29); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon\.com \(AMZN\) Down 0\.1%: GF Value $263\.69 vs $274\.04 \- GuruFocus](https://www.gurufocus.com/news/9273647/amazoncom-amzn-down-01-gf-value-26369-vs-27404) - GuruFocus (2026\-12\-29); headline only
- **NEW** [Amazon says Graviton commitments grew more than\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMihgFBVV95cUxOdkdvdkUwTzdmdFF1VVlOb19RQXBIWFE5WTJaZlAwZ1kzZFJiYk9VVkVoYjhTYnlDNk1va0MtMURkb2JuMmh3WlBCV183TWQ5aERRcDdOZGRoeUpWWkFlRy16LWFNNzk5Rnowb3ZZNjFCd2Q5dmhxTWtwUGlwaURZU0VTLTA4UQ?oc=5) - Pluang (2026\-12\-29); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [NVIDIA \(NVDA\) Up 0\.0% and Still Undervalued \- GuruFocus](https://news.google.com/rss/articles/CBMihAFBVV95cUxQc0NabmFFTzE4amJNR2Y1RG5YRmZLYUtkejRpUllUUlZnU1pJWnYtUFBzUFduMHFCQUJRZmh1N1FkTjBjakRJSFFKQmN1bWdmWEhyMDJ4dlNsSVBHQ21DdWZhY0R3aXo3cjlWMkFicWs4ejJmTkFUY2pOUjVmOGVRTTVvLXM?oc=5) - GuruFocus (2026\-12\-29); headline only
- **NEW** [Nvidia's share of HBM demand set to fall below 50% in 2027 \- digitimes](https://news.google.com/rss/articles/CBMiiAFBVV95cUxNN29pNjEzN1VyMkdNVUVWYndvaVc1WFZGeEZrdmU3NnRnVnVlaUZLX0VBQTRGb1BEWGpvcEZCM3RpZ2QzX2hsS09FQm9ISl95WEVXOHkzM0lsbFd3UHJjTUxXamZfZFNxczRiTGRwb1FLM0RuMjVCZzBDcy1nbEZfc2JIQmMxalkw?oc=5) - digitimes (2026\-12\-29); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft \(MSFT\) Down 0\.6%: GF Value $615\.94 vs $463\.73 \- GuruFocus](https://www.gurufocus.com/news/9273645/microsoft-msft-down-06-gf-value-61594-vs-46373) - GuruFocus (2026\-12\-29); headline only

Company watch: 10 companies, 19 stories, 19 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 182 model calls and 2772 seconds over 96 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 64

Not gates: the model provider could not answer 30. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Question date contradicts the resolution date; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; and 13 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-29 00:34 UTC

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
