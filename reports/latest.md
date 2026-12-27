# Polymarket suggestions

Updated: 2026-12-27 19:24 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided books and 68 multi-outcome sets.
- Markets: 2,096 open markets listed, 97 passed the hard filters (56 distinct events after collapsing 41 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 12 stories, unchanged since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 12 markets it looked at, and 3,167 hour-long windows in their price paths, the YES price moved a median of 0.5 points in an hour, and moved at least the 6 points it needs as a minimum edge in 76 of 3,167 (2.4%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 8 two-sided books and 68 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-27 19:24 UTC
- Previous completed run: 2026-12-27 18:18 UTC (65 minutes before this one)
- Open markets listed: 2096
- Markets passing the hard filters: 97
- Market feed health: ok (2096 of 2096 markets well formed)
- Duplicate markets of the same event: 41
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 0 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: not asked this run (unavailable at the last check)

Markets passing the filters, by category: Other 34, Geopolitics 11, Crypto 6, Economy & Fed 2, Politics & Elections 1, Culture 1, Sports 1

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. The next run asks the provider again.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

(unchanged since 2026-12-27 16:52 UTC, 3 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-27 16:52 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla Robotaxi in Plano: What Dallas\-Area Riders Should Know \- Tesla North](https://teslanorth.com/2026/12/27/tesla-cybercabs-plano-texas-robotaxi-dallas/) - Tesla North (2026\-12\-27); article read
- **NEW** [Tesla Autopilot Detected Truck 11 Seconds Before Crash but Failed to React, Lawsuit Claims \- Pakistan Matters](https://news.google.com/rss/articles/CBMiugFBVV95cUxQV1JPbmhRQ3U5SHUwVnJRd19zajdhSzNEWDJaeExUanBxNHd2MUMxZnYwdXZka0gtRmd6QzhLWmpVMHFZbWsxQ1B1WWN1UHlIMWZjbXg4RWVYSjlPSFQ1eFFZalFtYjlXYk5HemxWVy1FaXp4TjFZRlVPMENNY3dqTHNIZXFVSnpuWU1ndHRhcWk2N3ljYXI0ZmUyM3pwSlFWVEZsR0Itb1ZvYmM3SzdqUWxpQjZMS1hubUE?oc=5) - Pakistan Matters (2026\-12\-27); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [Torray Equity Income Fund's JPMorgan Chase & Co\(JPM\) Holding History \- GuruFocus](https://news.google.com/rss/articles/CBMiggFBVV95cUxONW04MVhqQ1VqcWtwTUcxZXRJeW5rNUxSSjlqWHlRRDVKejBqOUhVVE5kQmRXRGx3QlNhT1VfaTZpWjZFOEMzNklvSG5yREEyejNQN1E0X3QxbHIxamlxMkp5Z1V0bzRoazBLX2NUQmVTQjloMzkzM0FvNVNibEU4WktR?oc=5) - GuruFocus (2026\-12\-27); headline only
- [Wall Street Goes Open Source: 11 Free Quantitative Finance Tools From Goldman Sachs, JPMorgan And Bloomberg \- SMBtech](https://news.google.com/rss/articles/CBMiygFBVV95cUxOSnRyOFdzTXUxMmVkZ3VteUxqdm13dDFhcUJKeTYtd0wyT3JiWEwzOHR2MjNWSjZfVjktblZYUW9WQm11amw1QnctTUQ2VTBJaGdvME5CQ3M3aU5RSGhCYTBHYS1GT3lXVDBTOWcxM19ERDU0dW5LS0syZVNRWE9icUlzbk9wUHV5S1dkUzczOXJyaHJLNjY4ZDhQX3c4Y21HVC1lUE14TVNzd3hWWHVsZV81Q0NNUFhvVFZZNFlXaGlyYU5maWU2Q25B?oc=5) - SMBtech (2026\-12\-27); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple's $2 Billion Quarter: A Lean Spender With a Premium Price Tag \- AD HOC NEWS](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/apple-s-2-billion-quarter-a-lean-spender-with-a-premium-price-tag/70703403) - AD HOC NEWS (2026\-12\-27); article read
- **NEW** [Apple Martin Shares Rare Holiday Photo With Brother Moses Martin \- SSBCrack](https://news.ssbcrack.com/apple-martin-shares-rare-holiday-photo-with-brother-moses-martin/) - SSBCrack (2026\-12\-27); article read

### Healthcare

**LLY** Eli Lilly
- [Keith Speights predicts Alphabet, Eli Lilly and UnitedHealth will outperform the S&P 500 in 2027\. \- Pluang](https://news.google.com/rss/articles/CBMiigFBVV95cUxOLVZqdVdrODRnb0pHd1BMYlpTWE1JdHZfZnlyeFBTYVZrcXBUNzk1TldGbHRPcFZfTWxlTElTSGp3RlJoMmdwcHhuUEdvV1FDWHZTbXBWWUpJR1hJcVI0V0dsakJWUXZZUUNyUEVOUE5JVVN6T0NybkY0TFVBMGhvcnBlU04tYm9XNUE?oc=5) - Pluang (2026\-12\-27); headline only

### Internet and advertising

**GOOGL** Alphabet
- [Alphabet’s AI growth potential faces scrutiny o\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMifkFVX3lxTE5NLWhzRFoxU0ZtYlZtWjhtamotMzJuQWpPU1c3Z2sxY3hzTzBGYktIZS1KbDF0a1ctc0J2VF95bHpkeFI2eWNrY0FYbjV4UHpuT01jcS1fenpYc3IweDByREZKYU9zTkFXblBldW9KNHJFRzhHWWpSTTBMcjl1QQ?oc=5) - Pluang (2026\-12\-27); headline only

**META** Meta
- **NEW** [Meta’s Muse Charm Is a $299 Exercise in Redundancy \- HackerNoon](https://hackernoon.com/metas-muse-charm-is-a-%24299-exercise-in-redundancy) - HackerNoon (2026\-12\-27); article read

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon \(AMZN\) Trails Starlink in Satellite Internet Race \- GuruFocus](https://news.google.com/rss/articles/CBMimAFBVV95cUxOaGpZZ19aTnE5SVNDTzAtb2JpbWQ0MktqX0xFUnRLV1NOWmdBMlNraGFZSUltZnFvVzNTeTlkSDlCWFVjVDZtWXR0em9zRUhZSk1iQXBHdDhfZVU0R0czZHRDZnlRV2ZMbHVCblZTWFRrWXBJN3ZsSE51N1l1U1l3TEFPNVVQR3ZjRVJzcWxmbVZ4OFlOMHNleQ?oc=5) - GuruFocus (2026\-12\-27); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft, Nvidia And 4 Giants Earn $470 Billion More \- Trefis](https://news.google.com/rss/articles/CBMisgFBVV95cUxPckpIMlhXekxhdzNqSXMyV0Q0TW13eTNBYlRjVm93dnVmcWhXNXMyeU9ZZnBBU3BXYjFJNzM5ZjBJaDBWQlpiY1NUTmR0dnlfWUNIYUxMVDRlUzNvMWIxaGZhTlVPWmFwdHl5M0VlTWgyZGlQTGtkX19zM3FuX1N5SVpFVVRYZTFadVBqTG5RSC1IWWhXdTZkSFk1S2luWVNiUHFCaHZGYlo1RHFDOFoyRWtn?oc=5) - Trefis (2026\-12\-27); headline only

Company watch: 10 companies, 12 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 158 model calls and 2209 seconds over 67 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 157
- The model provider could not answer: 56
- Question date contradicts the resolution date: 15
- Model answer unusable: 10
- No article could be read: 2

Gates that have not fired yet: Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; No model key was configured; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-27 19:24 UTC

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
