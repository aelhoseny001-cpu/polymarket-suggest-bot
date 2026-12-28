# Polymarket suggestions

Updated: 2026-12-28 18:13 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided pairs and 88 multi-outcome sets.
- Markets: 2,089 open markets listed, 104 passed the hard filters (53 distinct events after collapsing 51 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 12 stories, 11 new since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 61 minutes over the last 23 intervals (the workflow asks for 30). Across 12 markets it looked at, and 2,884 61-minute windows in their price paths, the YES price moved a median of 0.2 points in 61 minutes, and moved at least the 6 points it needs as a minimum edge in 117 of 2,884 (4.1%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 8 two-sided pairs (8 order books fetched, 8 second legs skipped as already too expensive) and 88 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-28 18:12 UTC
- Previous completed run: 2026-12-28 17:21 UTC (50 minutes before this one). Over the last 23 intervals the record shows a run every 61.4 minutes against this 30-minute schedule: about 51% of the slots the cron asks for produced no run. GitHub drops scheduled runs under load, so a quiet report here can be the schedule rather than the market.
- Open markets listed: 2089
- Markets passing the hard filters: 104
- Market feed health: ok (2088 of 2089 markets well formed)
- Duplicate markets of the same event: 51
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 1 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 31, Geopolitics 8, Crypto 7, Economy & Fed 2, Politics & Elections 2, Sports 2, Companies & Earnings 1

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. It is asked again at 2026-12-28 18:42 UTC, 30 minutes after the last real check.

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

Run notes:
- Santiment: cached from 2026\-12\-28 04:18 UTC \(14 hours old\); no call made this run\.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

Checked 2026-12-28 18:12 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Longtime Tesla Bear Whitney Tilson Recommends the Stock After a Cybercab Ride \- GuruFocus](https://www.gurufocus.com/news/9273120/longtime-tesla-bear-whitney-tilson-recommends-the-stock-after-a-cybercab-ride?utm_source) - GuruFocus (2026\-12\-28); headline only
- **NEW** [Wall Street Is Divided on Tesla Stock\. Here’s What Could Settle the Debate\. \- 24/7 Wall St\.](https://247wallst.com/investing/2026/12/28/wall-street-is-divided-on-tesla-stock-heres-what-could-settle-the-debate/) - 24/7 Wall St\. (2026\-12\-28); article read

### Banks

**JPM** JPMorgan Chase
- **NEW** [JPM: SEC Form FWP filed by JP Morgan Chase & Co\. \- Quantisnow](https://www.quantisnow.com/insight/sec-form-fwp-filed-by-jp-morgan-chase-co-6841098) - Quantisnow (2026\-12\-28); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [What's Going On With Apple Stock Monday? \- TradingView](https://news.google.com/rss/articles/CBMinwFBVV95cUxNcmJkbWdYOEFlMldyS2s2Ynp1NnFWbnpZbDhkTk1BT3pXNVA0OHp4MXFZbVA3d0pndHptNEh0ZmdtLU0wNDFfb2Y0Y1NSd1hLbHVjYzBPNDNfbWlRRVFMNm1EYldDMW5Dd3VDVFh2WXpCbkYzcTFSVHNYSkE4NEY1bUxCaFB0NUx2a1VDTF9OcnEyMkJIM3ZjTHVQRWIyN3c?oc=5) - TradingView (2026\-12\-28); headline only
- **NEW** [Apple led the Magnificent Seven with a 27\.6% ga\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMijgFBVV95cUxOanRwMFRHbGpiSUxURlJRUWtqeXdMVVBpQUQ3NVpabllVSVlXZ0hSdGNfLWJDUWp4WEFkLVFIMUhIWWh2T2gxY3o5VXp1T05YOWxzbG9UZ1dEY3luYmZSYWtFV3JLelBGMlMzMzhGNmZOcm1Tc3JXWUk1alhyZldSQndxLUxMLWt4ME9pbmh3?oc=5) - Pluang (2026\-12\-28); headline only

### Energy

**XOM** Exxon Mobil
- [Cuba Attack: Who Benefits? Exxon Demands One Billion \- AktienCheck\.de](https://news.google.com/rss/articles/CBMic0FVX3lxTE01MC05RFZlN2NIRXQyS0pud2Rib2g5UEpfX0VWNFVUYlhUZnhvZlJ5cmlCVFB6ZWhBaVBPa0xqVU1zc3Q3M0pXWTRHOXN4bFJ3R2dnaExPUmM3NGpQM3hFWkdERnNsSThGdWtVYzlTei1FSVE?oc=5) - AktienCheck\.de (2026\-12\-28); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet Stock Has Plenty of Wall Street Support\. But There’s a Catch\. \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMisAFBVV95cUxQSzdvMjhkYVlRMy15TUZKeUdMWEdfNzh6ZmlTZ0FnaS1UblE4Z1pQUExJMDhYSUxtOVpXT2Rma3lsZXk1M09FRl9Ga0FRVWFjblZQdUswUmlaYUk0WnhiUWtETlFPd0VtUUt4OFdhVkREWXNqV3NDWmVaaUtacXFDeGo2MEYzMk82WmJKUDI2ZjRvM200MlNxWjV4dnlyMkpkYk5zMlRiT0RFY3pIN1ZqVw?oc=5) - 24/7 Wall St\. (2026\-12\-28); headline only
- **NEW** [Alphabet Share Price Up 1\.2% but 27% Below Its May Peak \- JournalArta](https://news.google.com/rss/articles/CBMipgFBVV95cUxNMnhxa2JFMUR3bXppcGRUV2xGWWNLZ1M4c0x0OVdnWlVXWkRuSTA2ekc2YmY4RXZVV3lqQkRXQVU0aDBxNV9vWU1IWHI0c0FLX3NFRFNFSlk5T2NHU3Qxc1JScFgyeUpFbXY3clU2MlNJSTBLeV9EZXAtaVNkNHUtODFkUjZLVDJaRTMxcl9HUnJCWlRwRkpPOWdwbXo4WTNOS01YWmlR?oc=5) - JournalArta (2026\-12\-28); headline only

**META** Meta
- **NEW** [Higgsfield Launches Meta Muse Video 2: AI Video With Native Audio, Directed by Image, Video and Audio References \- PR Newswire](https://www.prnewswire.com/news-releases/higgsfield-launches-meta-muse-video-2-ai-video-with-native-audio-directed-by-image-video-and-audio-references-302975414.html) - PR Newswire (2026\-12\-28); article read
- **NEW** [Pearle and GrandOptical remove Meta glasses after Dutch court ban \- NL Times](https://news.google.com/rss/articles/CBMijgFBVV95cUxQeEJLamIwOGR6QXg2cll0XzFDZDlKS01qdWRoVTZOaFhQQzV2MDJ5NkxNQko4N3RWel95RVphUlcyTEdNelZ5UHp0cWNBSnZoeXRwbjdHT1VnRHY5REN1cHhHVkIyUElFcDltUVdaTzFBRWdZTnZTNU8zMG5XT01HYTlLY0tIa0Y0d0EyV2Vn?oc=5) - NL Times (2026\-12\-28); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Thousands of Amazon Prime customers could get nearly half their subscription fees back following lawsuit \- UNILAD Tech](https://news.google.com/rss/articles/CBMinAFBVV95cUxPZ2gyME5hTzFVRi1yOGFJckhiTmR0VWo3Z2h2eDlMU2FLWWJQa3ROUDFzSG42eUdnOEU5ZFItZmZyNTlJa1B1SFNpa2gwVzF5MWVPcjhjN1I3Ui1JeWRkWGtKRDlQdGp0ckxVS1ZISWJwa08wVFNRa2I4ZmVsOGdtdUpVV2tEeHlwWlM3aXFQM1RHUk5aeGRwWUNwaUU?oc=5) - UNILAD Tech (2026\-12\-28); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft and Amazon are highlighted as the Mag\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMilgFBVV95cUxPb0NaMzQ3TU15ckNJT1FwRkluNHFuWktCczlwaE5mN1ltZWtXcnM1QU5XeTBtNWI3YWNwN0dVeTh3a1E0WmRwSHJhbXBES2tWaTVBWmZoZXB3OHdPQ3VmVHpkRmJtTFM1MHZRTlBrcVo0UGFnOUtUaVB6YUQ4em1DUi03dEQ3Ykc4dXh3b2tOQ2tyTVVwZlE?oc=5) - Pluang (2026\-12\-28); headline only

Company watch: 10 companies, 12 stories, 11 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 180 model calls and 2660 seconds over 88 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 76
- The model provider could not answer: 38

Gates that have not fired yet: Model answer unusable; Order book could not be read; Question date contradicts the resolution date; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; and 14 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-28 18:13 UTC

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
