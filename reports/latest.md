# Polymarket suggestions

Updated: 2026-12-28 10:37 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided books and 82 multi-outcome sets.
- Markets: 2,089 open markets listed, 106 passed the hard filters (55 distinct events after collapsing 51 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 17 stories, 16 new since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 12 markets it looked at, and 3,260 hour-long windows in their price paths, the YES price moved a median of 0.5 points in an hour, and moved at least the 6 points it needs as a minimum edge in 102 of 3,260 (3.1%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 8 two-sided books and 82 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-28 10:37 UTC
- Previous completed run: 2026-12-28 09:21 UTC (75 minutes before this one)
- Open markets listed: 2089
- Markets passing the hard filters: 106
- Market feed health: ok (2088 of 2089 markets well formed)
- Duplicate markets of the same event: 51
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 1 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 26, Geopolitics 11, Crypto 9, Sports 3, Economy & Fed 2, Companies & Earnings 2, Politics & Elections 2

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. It is asked again at 2026-12-28 11:07 UTC, 30 minutes after the last real check.

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

Run notes:
- Santiment: cached from 2026\-12\-28 04:18 UTC \(6 hours old\); no call made this run\.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

Checked 2026-12-28 10:37 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla sued over fatal Autopilot semi\-truck crash that killed US doctor \- Team\-BHP](https://news.google.com/rss/articles/CBMi1gFBVV95cUxPdXl5alcwNUloamJZcEhNNDBMcmxiU3VJX0V1Yl8xSVZPb3RiNnBGRHhhbFN0UUJEbm9QRDlsdlB3WlQtNm5ncHlXbGNjQzhvSU9Kb1NiUmNjdWQ3ZXEyT3J6czRoOGlhZklhaUxDbXBad05XOUdKOUFOcEdtcDlhRUFZbFJoeDdNRGhJcE9HbmFlRm9DZDlSeGJ6Ykh2VHp4RnZHeXJWTVBjNmdRN09LM20yQWd4WlQ0WU5wcENzTzNRdmdTRVgtdmtkdW9VR1IyOVA2Q2NB?oc=5) - Team\-BHP (2026\-12\-28); headline only
- **NEW** [Tesla Stock Forecast: TSLA Struggles Below $400 as FSD and Sales Improve \- FXLeaders](https://news.google.com/rss/articles/CBMiswFBVV95cUxPa0VBVkV6QWhYYXBUb1ZZTFNIeVc2YlpXNlRsMWdkOGQxWk81WTZneWZrWkptMkFwb0pvblNiRldWRC1nNWt6N1hrYktzYXRCSUtrQUtpV2ZXMHkzV1dXZEs3RWN4V1VjWFBnbHNwSDcwS0ZMU1VPejhpVFFROE5EaHZEWXZ3aVdUVUVmUUpQWllQdngtSTFzZGxQUVE2LWVLSEpqU09BY0ZhNkxWUG81UGVfbw?oc=5) - FXLeaders (2026\-12\-28); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [JPMorgan Chase stock at EUR 291\.43, up 1\.00% \- AD HOC NEWS](https://news.google.com/rss/articles/CBMirAFBVV95cUxPTUtpYmdZQnAwYXJCWG5hR1M4cHJIQVdoTnhCTlgyckh5MXR3VUtCUk1rdkY0Qk53dVVqTWI2WTk5SFByTGNWVGZsX1pSMUEtSFNPMnkwNnBabXlvQURrcjF3OWVlVi1rNzk3eHI2bVdjYU5rWnJ2SDlxcExONTFxbjR3MVJnVFdBSHVqN1V3OUFrcVlybEtkSDkzd05EbEpsRm1tYlMyVTJYd2p2?oc=5) - AD HOC NEWS (2026\-12\-28); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple Pay leads Google Pay in U\.S\. stores, whil\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMinAFBVV95cUxNdU02bG9KTFotYnkxaXlqZC0yWk14RDI1eTJTZmoxWFM0ZXlMUDVuXzlMMl9Ec1JRZF9SUGhUemVWNmFPeURQWU05ZmxkOTJsbWhmclZjb0pEQ1ZQVWdudUh0TVJsZzFSQzdkZTFvclJMdEZ5bzB4MWdNeWZEWFgxT2dCcFR2S194a21CMkhuTm5aS21yNm94YkF3bHI?oc=5) - Pluang (2026\-12\-28); headline only
- **NEW** [Apple Beats Nvidia In AI’s Biggest Year — Dan Niles Says AI Stocks Could Hit A ‘Rough’ Patch In Q1 2027 Before The Rebound \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxPM21hT193QllDR0ltUUQ3THFsN2RGZllyZ2R5UGUydi1wR04wSW1mZUpfS3VYYmhGMjhMX2NtbnRMb2JaUzctQS00Z3VjZ1NpWHFnNUhkemVLaVlwcFF2RUR2RGhrNzBwUkYyRkhzM3NiUnQyVnpTMUM1YVVMLWpJRXd1cmU3eU9vTFJxMVRFUmJ3ajJtX3lST0Fn?oc=5) - Yahoo Finance (2026\-12\-28); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [The Zacks Analyst Blog Highlights Eli Lilly, AbbVie, Amgen, Biogen and Gilead \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxPcnp5eWc4Smx0VzVhSW9hc2ZfR25iSHc0dDJlakJNREdyVGVLTmVENGFCY3FvTW5MY3d2Q0txcG9nV3lRQlN3U3ZRVmtkOVlsSFVjdHFIZkNYNWxpeDZmOXlYMmZOa1JHVFk0eWtsSTlzc1dMVmllR2E0emI5cHE1VTVVZmJ3djgtQ0VVOWl1eVdGTXladXNVdmp3?oc=5) - Yahoo Finance (2026\-12\-28); headline only
- [What Does Eli Lilly \(LLY\) See In Its $18 Billion Genetic Medicine Bet? \- Yahoo Finance](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOZWE1VXBJZjIxNUZHT1JoQ0JXYmV5cGJwbDFNUk04aVJiUWRoQ25vVHZlMU5hODlWZ3ByN0J1QmV6VWNXLWx2bzlwMzJPQWVaSDZGckQxUTQzMXVENjBBZzZ1NmxOREVJQy00TWJ0UXdnVE5CUHluS2RHbjhnTkxGV2llMGRxcVFNTUNr?oc=5) - Yahoo Finance (2026\-12\-28); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet may not regain its all\-time high in 20\.\.\. \- Pluang](https://pluang.com/en/news-feed/prospek-saham-alphabet-pertumbuhan-cloud-dan-pemulihan-2027) - Pluang (2026\-12\-28); headline only
- **NEW** [Alphabet's Spending Bill Meets a $1 Billion Settlement and a 27x Earnings Test \- AD HOC NEWS](https://news.google.com/rss/articles/CBMi4wFBVV95cUxOZTJxSWYxT3BnUEF3N3NyUUxJdnRXd3RTOUxWRlZZcHdnbzhKQXhObjJYTC1JU1RzYWtOWTYwaDdjWGczQ2cxTUotTDkyeXYyandBSllQbWIyZjk3bnNKc09xbUxsa0xscUpKS1NyY2w4cWlSODNsSVMtRzVFSk1wcGVVNDNHZ1liNXEwTG9TU3BDd0FfOUYyQi0wNk0yYUNWVGFwcm1QZUxnV2dDZVlOS1ZHSXFoQVY5S2VLcS05Yk16TnhwUGFsN21Jenc0V1Z4ckxaLXZycFJIX3M3R0s5dnQtWQ?oc=5) - AD HOC NEWS (2026\-12\-28); headline only

**META** Meta
- **NEW** [Meta Business Agent gives small business owners room to grow, one WhatsApp conversation at a time \- Social Samosa](https://www.socialsamosa.com/campaign-spot/meta-business-agent-gives-small-business-owners-room-to-grow-through-whatsapp-conversations-12956703) - Social Samosa (2026\-12\-28); article read
- **NEW** [This Country Became the First to Ban Meta's Smart Glasses \- PCMag Middle East](https://me.pcmag.com/en/smart-glasses/38925/this-country-became-the-first-to-ban-metas-smart-glasses) - PCMag Middle East (2026\-12\-28); article read

### Retail and cloud

**AMZN** Amazon
- **NEW** [Judge Amazon On Operating Profit, Not Anthropic Gains \- Trefis](https://news.google.com/rss/articles/CBMiswFBVV95cUxQcGVLNFd1TEpRMk16YmxjTHZXaWVxT0tTaGNYanRaTTgzRUNuTHktSUxvVzY3bXNLQzNNVmFaV1owSUx5cXRURnlJZHczdTNqVjQtSFRpblp4d2pSQWF5V0psUWFSVWxNeWlMWmctcUt6cnV1M1ZpZEh2aVhhdm9xemlxaHFDRnJzTExFOWRXLXlWbUVTZmEtNXlqaUhWS3FDNjU3N3ZZWU5RY2JoNnRkWlg0SQ?oc=5) - Trefis (2026\-12\-28); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [A Once\-in\-a\-Decade Investment Opportunity: How a $10,000 Investment in Nvidia Made Now Could Double Your Money by the End of 2027 \- Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/once-decade-investment-opportunity-10-102002984.html) - Yahoo Finance (2026\-12\-28); article read, partial
- **NEW** [Chips Crash Pre\-Market: Nvidia, AMD, Micron Slide Up To 5% As Trump Lets China Chip Curbs Become Law \- NDTV Profit](https://news.google.com/rss/articles/CBMi1wFBVV95cUxPMG5FMFg1UmlmeFB3NHBMZ0d1eUJESTdEQkxqRHZCN3JLME1Sd2N5UE5LaTJxQXF5VkpHZmpvV0tHWlliVFozc0dCczg5SXM3SGxDekRsX2ZZOC1ZSGVYbmNQTW5XazdGbXJ2VDZFcEZIa29zNktaNzhiVHBFbDBrcFpFRENjTGNHUVB4LTl0cXhlYU5zN2wxbVFLemR0aVM3NlFVQ21tc19fZlR6bXhwQWwwelo0eWdlY0IyTndnRjhHbldGRXhJcjNmc2FfeWxJUllMblpjQdIB3wFBVV95cUxPR0R4LWVQZ2NLc1AyZGd4RzB3US13Q2ZWalJtVFJFY05WalJOcnl5QklPLTZFc2haWndWX2NKTkRJWmVKUUxGRWhrWGJVcWU4YUdNT24xdU9tUUlyQUpnVWZOSDBjU3dnUjdxY1ZGX0FhZ05rY0J0UXowbWdxSnJadnV1Y215dVRGT2lkZ3RZOUNPbElfczd6SkNZdmJxT0p6a0tJazhxZGh5dnhSYWJ5RC1qT3h0OWRSblBVa1ozMldVWWdnUFJ0M0NmdE9MdGxad0tSeXFRak9CTV9HU0Jv?oc=5) - NDTV Profit (2026\-12\-28); headline only

### Software

**MSFT** Microsoft
- **NEW** [MSFT: Microsoft Copilot Chief Sees Shift to Proactive AI \- GuruFocus](https://news.google.com/rss/articles/CBMimgFBVV95cUxOaF9CYUVMM01pSEhveUNvNVk5anI0MnQ0djNYZnAyOThqU3F3VHlzekVYWFVQcm9oYjh4dDNTZnV3UDhDTHY3d3hQc2NvSzVLVkpkMXZFaXJuaWRlZDlTdzZzazk4MTRtZTBTamxhVlVkMWw1bXFsV19IVTZ0azZuQjFpY0dFVTE1dmVGcHREdFpiTk8xTmVJMGtB?oc=5) - GuruFocus (2026\-12\-28); headline only
- **NEW** [Microsoft \(MSFT\) CEO Doubts AI Will Truly Improve Lives \- GuruFocus](https://news.google.com/rss/articles/CBMilwFBVV95cUxOeGZNcmNCYkFLUnJsQkxrZXByVm5PU3lSejFydW16bkdqZ1VQX1NHaDhYbFJPaTBaZk94ZEJzX292Sll0T0ZhZVN3WDFnbWhxbXkzZmtRMmVTeFJNaFI3R1NEWXRjMV9wX1lUQm41NDVMZ0UxTU95LUhyRmJWVUVQREk3WWpoc2RYR2FaS2xhSy1YcnFGOEhZ?oc=5) - GuruFocus (2026\-12\-28); headline only

Company watch: 10 companies, 17 stories, 16 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 178 model calls and 2555 seconds over 81 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 98
- The model provider could not answer: 50
- Question date contradicts the resolution date: 4

Gates that have not fired yet: Model answer unusable; Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; and 13 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-28 10:37 UTC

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
