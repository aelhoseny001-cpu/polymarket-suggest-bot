# Polymarket suggestions

Updated: 2026-12-27 15:16 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided books and 68 multi-outcome sets.
- Markets: 2,085 open markets listed, 95 passed the hard filters (43 distinct events after collapsing 52 duplicate markets of the same event), 8 reached the full analysis.
- Companies: 10 watched, 15 stories, unchanged since the last check.
- Closest call: Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (stopped because the model provider could not answer).

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 8 markets it looked at, and 2,014 hour-long windows in their price paths, the YES price moved a median of 0.4 points in an hour, and moved at least the 6 points it needs as a minimum edge in 17 of 2,014 (0.8%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 8

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 8 two-sided books and 68 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-27 15:16 UTC
- Previous completed run: 2026-12-27 14:19 UTC (56 minutes before this one)
- Open markets listed: 2085
- Markets passing the hard filters: 95
- Market feed health: ok (2085 of 2085 markets well formed)
- Duplicate markets of the same event: 52
- Markets screened without a model call: 12
- Markets that reached the full analysis: 8
- Model calls spent: 3 (ceiling 8)
- Markets that reached the model: 2 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 26, Geopolitics 10, Crypto 5, Economy & Fed 2

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 4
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

## Closest call this run

Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (Economy & Fed) stopped here: the model provider could not answer. That is the furthest any market got this run.

## Result

Nothing to report: no market could be evaluated, because the model provider did not answer. That is not a quiet market.

## Companies and sectors

(unchanged since 2026-12-27 13:33 UTC, 2 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-27 13:33 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [The Week Ahead: Fed December Minutes Due, Tesla Deliveries Poised for Record as US Stocks Wrap Up Year \- TradingKey](https://news.google.com/rss/articles/CBMi5gFBVV95cUxQT0RSbUtmZTN4al9JdEdIYS1QakxlNVVqck41TnJEMjBkSDMyQm5kcmhPc3g0ck5jU1RyLWo5Tm1PODBwYmVFTF9BME1yQTRZb1k3ZnVlUnZlSGpsRW9IMnR5akd2TGNVVWpHMzJ3dFRjWV82LTBuM3NyOGZKcHB6cTlrVHVaQjJXdW9NQnA5cTFoVkJfbkxocFJURm5Id2p2bkdTWUppSk5wVlM4anFqRG4zSjZDdnoyNXNBVE9obmlldnc2X1NYSWFJdG1KTHozWlExQi1QQXdxa1lKNzZNRmdxY3pSdw?oc=5) - TradingKey (2026\-12\-27); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [Wall Street Goes Open Source: 11 Free Quantitative Finance Tools From Goldman Sachs, JPMorgan And Bloomberg \- SMBtech](https://news.google.com/rss/articles/CBMiygFBVV95cUxOSnRyOFdzTXUxMmVkZ3VteUxqdm13dDFhcUJKeTYtd0wyT3JiWEwzOHR2MjNWSjZfVjktblZYUW9WQm11amw1QnctTUQ2VTBJaGdvME5CQ3M3aU5RSGhCYTBHYS1GT3lXVDBTOWcxM19ERDU0dW5LS0syZVNRWE9icUlzbk9wUHV5S1dkUzczOXJyaHJLNjY4ZDhQX3c4Y21HVC1lUE14TVNzd3hWWHVsZV81Q0NNUFhvVFZZNFlXaGlyYU5maWU2Q25B?oc=5) - SMBtech (2026\-12\-27); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple Stock Into 2027: Can Memory Costs Stall AAPL's Mag 7 Lead? \- TradingKey](https://www.tradingkey.com/analysis/stocks/us-stocks/262361372-apple-stock-into-2027-memory-costs-aapl-mag-7-lead-gross-margin-45-46-percent-trendline-bounce-340-10-pivot-360-04-resistance-december-27-2026-tradingkey) - TradingKey (2026\-12\-27); article read

### Healthcare

**LLY** Eli Lilly
- **NEW** [Keith Speights predicts Alphabet, Eli Lilly and UnitedHealth will outperform the S&P 500 in 2027\. \- Pluang](https://news.google.com/rss/articles/CBMiigFBVV95cUxOLVZqdVdrODRnb0pHd1BMYlpTWE1JdHZfZnlyeFBTYVZrcXBUNzk1TldGbHRPcFZfTWxlTElTSGp3RlJoMmdwcHhuUEdvV1FDWHZTbXBWWUpJR1hJcVI0V0dsakJWUXZZUUNyUEVOUE5JVVN6T0NybkY0TFVBMGhvcnBlU04tYm9XNUE?oc=5) - Pluang (2026\-12\-27); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Is It a Good Idea to Buy Alphabet Stock Before 2027? Yes and No\. \- Nasdaq](https://www.nasdaq.com/articles/it-good-idea-buy-alphabet-stock-2027-yes-and-no) - Nasdaq (2026\-12\-27); headline only
- **NEW** [Alphabet’s AI growth potential faces scrutiny o\.\.\. \- Pluang](https://pluang.com/en/news-feed/layakkah-beli-saham-alphabet-sebelum-2027) - Pluang (2026\-12\-27); headline only

**META** Meta
- **NEW** [Govt Summons Meta Representatives to Discuss Blocking and Takedown of Social Media Posts \- TheWire\.in](https://news.google.com/rss/articles/CBMisgFBVV95cUxPOXZJNGZ3WnJCWkRBUHFpZ1ZHSXg1cjRDOEFSdlZMdGxoXzhjTkd2UU96QlFBU2Q2aVBYdm0xcWExeE9QaVlaWElTY2U5dGZBSkx0REp2djZfUmczNmFIb3BxQ2xiZ3dxTWdrUDA3R29DU1kxTWZoWUYxbHh4V1oyeE5Ib2RtN0hrYXZ3OVFneDRYVUg4bVhHeTJmZmhGUWljeXpsdG1WYnI0eGs2b0N3eDln0gG3AUFVX3lxTE9VX2lqd2FjUFhia3A5RG5TZDAyUklhX0RuWjZ5RkNERU1yaUVkVmpkeEozejE1UVBjOUUwaXZjU2xpdGFacmRhNGlTTzdGVThrU1R6S05VUU5WRWJaOXRZWjQzXzhfYVJwQ1l0ZUl4aXdkZ1JZMERuVmdnbEdUTEU5eFpod2V6bjkwVlZEUlAyVVpBYWhTeGI4NDF2cHRxenM2UXVDNERzRkFlS0hnVGZyUlJULW5hUQ?oc=5) - TheWire\.in (2026\-12\-27); headline only
- **NEW** [Amazon rethinks AI shopping strategy, opens platform to third\-party agents amid Meta and OpenAI talks \- Storyboard18](https://news.google.com/rss/articles/CBMi6AFBVV95cUxNamNrSmZNSTFkSTZMYXAzTExwOExKeFhidFJaZ3F3NjBiaUgwU3VkZUJmcUJHakpLV0pOa0xoYy1uRWhBMFFMQWxFZE10UlFhaTFoUmYtY0lXbDlGRE9udExta3I5MlhEak1hZFAtRHlld2ZXQ1ptT0JQZ1hjUF8zcXJfY2pTZTFoTDdtZWd1bTRVTFRBTDd1NlRxNmJUd0tiRVJYMXF6cDFvTHFfYjMtMGNQdnFwVEtQNi1sYy1hN2xpNFU1REh6V2dtaXJNOG9RM3k4blNCU3I1c0cxcFdFdF8tNjNrcWNf0gHuAUFVX3lxTE1Kb0QwU2YtWTJPSUtBcnRGLWlmaXZuNkRFUWdVcERiTGxaZHQ2dG95R2VzOEo5NHhkUUtrV2tjNHVCQlVqTEdoTk1sTll5eFNfSV9lLU5ycTFmU0pnUlhoS1h1NFR0aHYxZk5UNWU3NFdoUGNmajRmVDVQSE1xSkNnMUJ2bmFzN3d4OGtQREVHbWxBNkxqbk9EUWFDOEVSWVpMTHRoUE5BeEZFNTMxMkRQd1lmaHVXOW9xZE9Wd0F4d202dE04VU5Na3YtLVFESWotT2doaTg2bE5DSHQ0enMwQ0tRdmhMVTZPUzR2b2c?oc=5) - Storyboard18 (2026\-12\-27); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon Stock Tests $274\.71 a Fourth Time as AWS Targets 40% Growth \- TradingKey](https://news.google.com/rss/articles/CBMisAJBVV95cUxQNWkwUXkxcmc3a3RhRk1kRmQ0WUcweWpreGY0cnlraE4wcVFBQzVEWU1KaEN4UzFWUnRNM2JmdjR2T2J4TFVIX2E1a1llZGNuaV9qbjlTVUpWMTRhV2R0Z0NJeUhpT1dPWVR3dkNqRVViam1SdkIyQmtkOGlMQkZSSmx3cnlZc1FDbzVQd3FMcjVxMWwwbzFXckxEUkNjTmw4aUQ5WXZBVTBWR1h1MGY5TXVsdEoyRzljQU4zcTNGX3NjSC1SdWdWdTNPRThtZzN6dlNxT0REUTJmczFwNkFLSjNzUkNIcDNtOHUyRDZfTnNoelNlUDJBel9oaUQyZ3ZqWEVXV2dvX25Ecm1tMmF5YTVpSjFKRkJrd3pISFFBQ1RHVkg1dmc4MlY4bzlvbnJm?oc=5) - TradingKey (2026\-12\-27); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [1 Artificial Intelligence \(AI\) Stock That Could Be Worth More Than Nvidia 5 Years From Now \- Nasdaq](https://www.nasdaq.com/articles/1-artificial-intelligence-ai-stock-could-be-worth-more-nvidia-5-years-now) - Nasdaq (2026\-12\-27); headline only
- **NEW** [Prediction: A $25,000 Investment in Nvidia Made Now Will Be Worth This Much by the End of 2027 \- Nasdaq](https://news.google.com/rss/articles/CBMipgFBVV95cUxNSnhwTUkycmpTblZLMzdreXd2ZDFzbUlmRm5ndWhVMk83OEdJenN5V1BXRVhhUDhkXzJpcXQ2YjhZZDZnUzJobWFESTg5TjBPTWtzMnJmMmpfbFRWd2xudVhTcnNqaHhNUktpSDNnZkk4Z3hYUklLc1ExbTh0SnNUT055M1JLbXFPSTlMYVhDU1lGbTd0SGhhTGdFdERYSVhsZ180WkRB?oc=5) - Nasdaq (2026\-12\-27); headline only

### Software

**MSFT** Microsoft
- **NEW** [2027 AI Investment Outlook: Microsoft and Hyperscalers Face Monetization Test as Azure Capacity Lags \- Windows Forum](https://news.google.com/rss/articles/CBMi2wFBVV95cUxPaW11M2RqbnJnZ1AzNmhJb0pHVVpTb0xNT0Z4bXNibmRNVDNIOW15ZXFjQkdBYnAyX2V4YWlsdmZESmVwTFBMd1FPV0ItZ05ldnZER3BHWjlZT2c3WkR1V2pfejdrZHdhVzlHYVpyc01zSkM5ZUVKSFQ3VEVkbGtXM0lCa2xLc3FDcXByb0s0R2pOUWRwRXVuT0tZNjRKYU03dkJVWHQwWm1MeGNXbDdhMi05M2hueHpQV04zODZzaDgxQWJ5QmM3UW5oUE1RY0hDeXJ4clVmREV4Vms?oc=5) - Windows Forum (2026\-12\-27); headline only
- [Google Ranks Gold First in India, Microsoft Tracks Health \- JournalArta](https://news.google.com/rss/articles/CBMikgFBVV95cUxNbG9GVE1KeXA3RS1abFZraFdxRFdLSTQ2V0tGMkF4QkNKM3kxT2FtdFFScWJsbnNTNlo1SWVlUXF5OUJ4Y1NaSGdkV2ZMSWZFSzlCSG9OMEJyNkpfY3JTUjNXbTBna0pZZGtOOXkwQlFaSGdnaHpvZXJJRlJLa1VtcHh5QjFSMVBDZF9jLTJFMXd5dw?oc=5) - JournalArta (2026\-12\-27); headline only

Company watch: 10 companies, 15 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 152 model calls and 2099 seconds over 62 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 182
- The model provider could not answer: 57
- Question date contradicts the resolution date: 21
- Model answer unusable: 15
- No article could be read: 2

Gates that have not fired yet: Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; No model key was configured; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-27 15:16 UTC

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
