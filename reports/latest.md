# Polymarket suggestions

Updated: 2026-12-29 08:55 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided pairs and 70 multi-outcome sets.
- Markets: 2,084 open markets listed, 121 passed the hard filters (61 distinct events after collapsing 60 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 19 stories, 17 new since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 60 minutes over the last 23 intervals (the workflow asks for 15). Across 12 markets it looked at, and 3,079 hour-long windows in their price paths, the YES price moved a median of 1.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 193 of 3,079 (6.3%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 8 two-sided pairs (8 order books fetched, 8 second legs skipped as already too expensive) and 70 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-29 08:55 UTC
- Previous completed run: 2026-12-29 07:51 UTC (63 minutes before this one). Over the last 23 intervals the record shows a run every 60.6 minutes against this 15-minute schedule: about 75% of the slots the cron asks for produced no run. GitHub drops scheduled runs under load, so a quiet report here can be the schedule rather than the market.
- Open markets listed: 2084
- Markets passing the hard filters: 121
- Market feed health: ok (2084 of 2084 markets well formed)
- Duplicate markets of the same event: 60
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 1 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 32, Geopolitics 12, Crypto 7, Sports 4, Economy & Fed 2, Companies & Earnings 2, Politics & Elections 2

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. It is asked again at 2026-12-29 12:27 UTC, 6 hours after the last real check. The wait stretches while it stays down, so a week-long pause costs a handful of probes instead of one every half hour.

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

Run notes:
- Santiment: cached from 2026\-12\-29 05:00 UTC \(4 hours old\); no call made this run\.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

Checked 2026-12-29 08:55 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [China Ships 50,000 Humanoid Robots But Bubble Fears Mount As Tesla \(NASDAQ: TSLA\) Optimus Remains Years From Public Sales \- Foreign Policy Journal](https://www.foreignpolicyjournal.com/2026/12/29/china-ships-50000-humanoid-robots-but-bubble-fears-mount-as-tesla-nasdaq-tsla-optimus-remains-years-from-public-sales/) - Foreign Policy Journal (2026\-12\-29); article read
- **NEW** [Tesla \(TSLA\) Musk Tweet Fund Shut After $41\.5M Payout \- GuruFocus](https://news.google.com/rss/articles/CBMikgFBVV95cUxNWU5xLTB6QWVaY29xUXJkWDQ0dHZ0eGNaUE9HSHJhbjEwUG9DR2FsdEJzWHdGVjBLUzdSb2JZWEluZTkzZ19HWVRYM1VGc1pwYmswXzJRZ0FSS2t0WFk4TDRPOHVrU2pHdkVveFc2UlkzQ1RydF9NcW1vamlwZGdGMGhrcmVmWWozVlZZY0JlX0QwZw?oc=5) - GuruFocus (2026\-12\-29); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [JPMorgan Facilitates $747 Million Zain Payment to Syria \- marketscreener\.com](https://www.marketscreener.com/news/jpmorgan-facilitates-747-million-zain-payment-to-syria-ce7959d8d88ff025) - marketscreener\.com (2026\-12\-29); headline only
- **NEW** [JPMorgan’s Hexagon Composites Holding Crosses 5% Threshold on Dec\. 23 \- The Globe and Mail](https://news.google.com/rss/articles/CBMi4AFBVV95cUxQRkNKOWZVV0lqV0RtUHVJQ2FvdUtzdm5ENW9LU3J0Sl83aEZQYVFvRVhPUHM0cGZRVzhjUkVEQ1dBX042ajliZ2s1S0ttUl8zMWNuMEZ0bXBVb01lczRqMHN0SzhVSnpjZE5wZHktbVRFOFZUZGFIeUNtWW9zZS1XTVRsQzAzN1BBemFQRkZFSXpQMWs2SS1YclFuRHp5bzZXaTRWc3BQd2ZtUU1PcldCT29hSUV6NmNSZHlUM0docW05NWwxbnBFQkJIenhOZUFaNmJ5eGt0RDFZU0lJR0J4SA?oc=5) - The Globe and Mail (2026\-12\-29); headline only

### Energy

**XOM** Exxon Mobil
- **NEW** [Exxon Mobil için kritik vergi oylaması yapılacak \- Borsatek](https://news.google.com/rss/articles/CBMid0FVX3lxTFBUV0NTbWJiSUhDaVFPTFMtekcxSmJES3ZOR2tzVDJfaTF4WGNVUFlMdmFUT2ZtSDFKOUlDVkFWMG5GZFpPbUo2V05uQ3Fzampaa2dFZk9yQ2tPSWt0Ry1GNTh0YV9ndzNFaUdicWh6eFAxM0pqNzZz?oc=5) - Borsatek (2026\-12\-29); headline only
- **NEW** [Exxon Mobil rekor kâra yaklaşmaya hazırlanıyor \- Borsatek](https://news.google.com/rss/articles/CBMibEFVX3lxTE5QaWtTUmhiZHhSZmRZNzh1OFFXamZMUDQzdU1fblZrTkdDTWhoalJaOWpnX3BBYk9kNjdMQnU0OFhpdnBGZWZSLUoyd0xMODh0UzZRY0VpZUNaN0w3RmxQSE5zRnZFTlZhcE1iVw?oc=5) - Borsatek (2026\-12\-29); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [Key facts: Eli Lilly tirzepatide earns $16\.1 billion; targets rise; two drug prices cut \- TradingView](https://news.google.com/rss/articles/CBMi3gFBVV95cUxOb2xKbUtwM2xzcC1iVWNQeHZhb0FMellsOGo2QjU4T2E4bnRGNzhoWnc0dmVKeHJ4dWJMdUZjZXBVWGJhMmNSeUtfS2lfbTVLcEZ1aGJtWnRUeWFTOW00RmsxZUg5UDBicWk1MXF4OFpWemJsOFBQeENEajdESmxMNnVOaVZKajdIQ2ZUVjVyRUZ6eHNXaG1DWW04LXdWVjVhamFCZzBOeW9zUUdMa1lBOE1HeElsMUZkaEhUaF9oSkhqd3BNZVZmeEhjaFUzMXNrQlZGWDBkZGhHaXA4SGc?oc=5) - TradingView (2026\-12\-29); headline only
- **NEW** [Eli Lilly \(LLY\) Stock May Be 23% Undervalued After Raised 2026 Guidance \- Yahoo Finance](https://news.google.com/rss/articles/CBMikgFBVV95cUxPZVI4WkVjZUZEdFVCSk1WRW5kcllGS09UNDdEbWZ2UllFM2NGWDROc3dtRFJSZTA2dUE2MFRTeVBMTTI5WFQ4bUlCRnU3THFWa0xUZlhiT1FXaFNvSTl2dkpLYy10MEZFNy1RNnhaY1N6MW1MeS10YTEyMHhXMTl0cGVYTzluOVNIVGRGU1g2Q3FsQQ?oc=5) - Yahoo Finance (2026\-12\-29); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet Stock: Why Google parent shares are under pressure \- The Economic Times](https://news.google.com/rss/articles/CBMingJBVV95cUxOcEhpdU0teHcweHJVVkFhOFpkQ1g0RGpPQ2xVMnZxSlZBSG82T2duZUdrbWhDSzFpZWU1Qno2YmxDOUVMTjVraXVUYjZQeVlTZTk3TEJ2NVlFMXJhSUV4NFc2OHdxWDJBSGx4R0l6aS1XRHlWYkVGNTUyai0yZC1ZcE9pcm1CYTF3cURVVjFHZTlpU0tOZzRXRlNsUjdVNlhPdmpXOUNXNWZuZnc3NnNRcFN2YjI1YXpKRFpiYi1rMEw0UnFFVkJGcmZUalNmWWdYMHJDYjQ1cndxc3J0dndEbkd6djBuS3R3dldmTzRMM2hjbkgwajNNdUthdFJzcWxkY1dDOWphNEM4SlJTNzNJaE1rOWE3Z3l6OFdXUWp3?oc=5) - The Economic Times (2026\-12\-29); headline only

**META** Meta
- **NEW** [Meta Glasses Recall: 5 Models Overheat in Australia \- shattered\.io](https://shattered.io/meta-smart-glasses-recall-australia-five-models-overheating-harvey-norman-jb-hi-fi-dec-29/) - shattered\.io (2026\-12\-29); article read
- **NEW** [Meta Platforms Inc\. CEDEAR Overview \(META\) \- Barron's](https://news.google.com/rss/articles/CBMibkFVX3lxTFA5bVdMMFVXYktfN2tDR1lmU0dZVVFyajJCeEhncTJ2OThOc1gwdHhCaXhocFlkMjNhdXZrS1J0em9Bbmg4UkhmeWkwWXFzTklDUV9NNnc0dHQ4UGloSUFIczh2S1NheEFscWdaU3ZB?oc=5) - Barron's (2026\-12\-29); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Key facts: AMZN books 28 Relativity, 120 Blue Origin launches; AI flaw fixed; satellite plan \- TradingView](https://news.google.com/rss/articles/CBMi5AFBVV95cUxNOEhGb0FZdXI2MUV4RFdJSE9TY3R3YUIyVlI5Um9RLTM2aWNVWUI1X3dnQWhYb3pUTFhZMFQ0eU9ZelIyX29fNmd6TXhRZ3hxTkdIVC1WNUh5a21NVnIxVG5BeVZ2bEhadGkzMHRiUjlfdFpUZFp5YTllcURnZFprSzdzYnpBVXp5cldNcTlfRTB1eS14RHNubHEzMl96dWMyR2x0MXNpRlRkVl91N2lrRGhEazE4TlVNV0NCNmFkWnltNWQ0RmFCZXBKMGxydi1kRFFLQTlCN3B0RkNJenVlejZvbUU?oc=5) - TradingView (2026\-12\-29); headline only
- [Why Is Amazon Stock Down? AMZN Falls 0\.1% to $274\.04 \(Dec 28\) \- Gotrade](https://news.google.com/rss/articles/CBMigAFBVV95cUxQSzBoMTVDeWZBeC04T2tYZng2OWFkVS1FWVd1OVQtanA1Uy1sUXUyMjVXOVhuQkFTVU5WT2JkWjNCWVpkdXNRY1RuT2w5bnk5Qm81RlpqQ01tYkJoSktDTnBudXhLVG1KdWJqeFdMamIxOEszUkVzbXpXTjVhQ1JNag?oc=5) - Gotrade (2026\-12\-29); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Michael Burry says AI bubble is busted, questions Nvidia's reliance on Jensen Huang \- TradingView](https://www.tradingview.com/news/seekingalpha:610cc174b094b:0-michael-burry-says-ai-bubble-is-busted-questions-nvidia-s-reliance-on-jensen-huang/) - TradingView (2026\-12\-29); article read
- **NEW** [Jensen Huang And His Wife Lori Huang Just Gave Away $132 Million In Nvidia Shares To Charity \- Mashable India](https://news.google.com/rss/articles/CBMixgFBVV95cUxNVlluU2RjTjRVUHFPdk5lcmxSZEU1cW5KRDNqV2JlS0NTS2JFbEswRzl5N0ZfOWpXY0Utc21VeXFuSDV2MEluTU16UGVXY2JHU2VWc3JaY2ZnbldiaV9xQXEwUFFMRnNSckkyUElOemFMTGhGWXJUMmllX0Y2Rjhmc3NEWHFtVnJGVUk1Wk53bHQ3ME0waDZDTjh4eVRjYVFDUnQtODdUaUxFT0lOUUItVXppekk3SW5KeTc5b0w3RnQ4ZWVtQkE?oc=5) - Mashable India (2026\-12\-29); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft, DHL\-backed delivery software firm FarEye Technologies files IPO papers with Sebi \- The Economic Times](https://news.google.com/rss/articles/CBMi9AFBVV95cUxPVTQ0TjFna1NVWFZJRlZNTDRzeDFqUkhhdi1qQlBsdzdraloySURidHdOS01DTW1GQ1FtVXl4WkZoUURkQ1otWThqMzE0TDBhY0ROT1hnNGhGdHlVYmhGYlRENlliZ0JnRmh2NVUyS0gybEx5OTN0NVhqc241a2ZwaUFTakVhclFrQ3hiOVhnZXo2UzRlQkxCWnBuOEVBU1Y3VXRhNms2RlNBSEdMaUc4OWtxQWhmemhPTy15aFhQYjl5czhJWk1fLUJUSHpYSFVBNzFfaVp0WmVBQTJuWFFpa2pOS3lueTdSWFFLZktRVnU0SFV60gH6AUFVX3lxTE9Dem1ySG5xenY4QU0wMi1JNE1KaUN0YlF1dHctMlA2cDRtNFJmbmRwdTJpOS1JNlhWT1gxRThhQVVBaVlSZW5yVkw4dzFTdU5UNV9PbG50dUlzWFJXcXl5UXByWUZlOFpOaWJOc2J5Rk9OZk5LT3JBYVZsaWZhc3ZkbFpfLXdBd0FwajNCcXpTQ2RJQzJleFhWczM1dHlxSW9RSzZQTy1ZaUVUY2kyZmg2LXktTEQyNGFpN1h1T2MyR2hSdEs1QjdyN2pvVENqOGZ2QUxldm5Mck14ckd2VnYtV2xDTGRoUmd5cmV1NTVqTk5haHRSTllKcnc?oc=5) - The Economic Times (2026\-12\-29); headline only

Company watch: 10 companies, 19 stories, 17 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 184 model calls and 2850 seconds over 101 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 59

Not gates: the model provider could not answer 26. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Question date contradicts the resolution date; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; and 13 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-29 08:55 UTC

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
