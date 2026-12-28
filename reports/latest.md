# Polymarket suggestions

Updated: 2026-12-28 14:23 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided books and 85 multi-outcome sets.
- Markets: 2,089 open markets listed, 122 passed the hard filters (59 distinct events after collapsing 63 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 20 stories, 20 new since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 57 minutes over the last 23 intervals (the workflow asks for 30). Across 12 markets it looked at, and 3,261 57-minute windows in their price paths, the YES price moved a median of 0.5 points in 57 minutes, and moved at least the 6 points it needs as a minimum edge in 154 of 3,261 (4.7%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 8 two-sided books and 85 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-28 14:22 UTC
- Previous completed run: 2026-12-28 12:33 UTC (109 minutes before this one). The workflow asks for a run every 30 minutes, so about 2 scheduled runs did not reach this record in between. GitHub drops scheduled runs under load, and a run whose commit failed leaves no trace here either. A missing report is the schedule or a failed commit, not a quiet market.
- Open markets listed: 2089
- Markets passing the hard filters: 122
- Market feed health: ok (2088 of 2089 markets well formed)
- Duplicate markets of the same event: 63
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 1 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 32, Geopolitics 11, Crypto 9, Politics & Elections 3, Economy & Fed 2, Sports 2

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. It is asked again at 2026-12-28 14:52 UTC, 30 minutes after the last real check.

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

Run notes:
- Santiment: cached from 2026\-12\-28 04:18 UTC \(10 hours old\); no call made this run\.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

Checked 2026-12-28 14:23 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla \(TSLA\) needs 483,900 Q4 deliveries to match its 2023 record \- Electrek](https://electrek.co/2026/12/28/tesla-q4-2026-deliveries-483900-record/) - Electrek (2026\-12\-28); article read
- **NEW** [TSLA: Tesla\-SpaceX Merger Paused, Revival Paths Emerge \- GuruFocus](https://news.google.com/rss/articles/CBMilAFBVV95cUxPMURUdEx1akdlY19lZmZqNnZ6Yk8yYWFWZUNma29OLUxGYTUtNWJIVXRITlZ2YVJYUDd2bS0wcDFkLUo4NFZERTd4YjhfR1g5UmstdkU3ZGVpSTRIcEMxbC1zcDJLdkpGOVJnY0RZN1RRbTlIaU1YeERVckJzTHBSQkdIS2taT0ZHQzZVcnZLQVFwTmY4?oc=5) - GuruFocus (2026\-12\-28); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [Could JPMorgan Chase \(JPM\) Feel The Squeeze From A 10% Card Rate Cap? \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxPMVBPWDFaUEFTOWM3QU02UF95R2JDZGlBTVpGYWxwYU5FN1h6UFlqUWpIdzZMREEwUk01OUkycnk0SDZjNUJBOHl5QlBVYnByeW9PR3VCN2JFbEJhaGU0TGRpSTZEZlB3TkxoQy02RV9TTWFJSHd4SnhRQzBxQUxudEo5MVRGVEFvdUhqRmx5VzRWaEw2Q1FyUUlR?oc=5) - Yahoo Finance (2026\-12\-28); headline only
- **NEW** [37 ETFs Add to JPMorgan Chase \(JPM\) on Dec\. 24 \- GuruFocus](https://news.google.com/rss/articles/CBMiigFBVV95cUxOZ1pmWXBIUU5wMW44bmVRZmlfemlHeUlJZVNwUFZNazZUS1VCemtNSEw2cW80RWY1Y2ptNzNYcnhRMEctaTBZTnNCcldtX3VJVXBEakczc2VLVHF2eW9icVRkOXdGajg3LWt3UmpDOFlQQldnM3FxRU8zRXkza0Z4ZmxaSGVfX1NJWnc?oc=5) - GuruFocus (2026\-12\-28); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Micron Just Landed Apple—Why 2027 Earnings Power Still Re\-Rates It \- 24/7 Wall St\.](https://247wallst.com/investing/2026/12/28/micron-just-landed-apple-why-2027-earnings-power-still-re-rates-it/) - 24/7 Wall St\. (2026\-12\-28); article read
- **NEW** [For Apple Stock, Memory Costs Matter More Than Demand \- Trefis](https://news.google.com/rss/articles/CBMiswFBVV95cUxQSmE5SkkxbklaVEdWZ2M5a3F0YjFJUWhnTjBGMDJwSWF0cEduQVF6WXRmamNMdDNNOHBiMEE0dmxBRG9oQjhTS1Z2cjlhVHlqN1o4bkFnSWVMLVE1OElKUGZOM0xsZkJJcVlMMmFLalNjZ0ZDZ0VfajlJU2ZURUJ3Z3FOazUzdEdSSEVMcFNwNWFuS3dsNVhROGF3VnozN3dQUHhnSk9CUkpVUmh5MnpPaVNObw?oc=5) - Trefis (2026\-12\-28); headline only

### Energy

**XOM** Exxon Mobil
- **NEW** [Cuba Attack: Who Benefits? Exxon Demands One Billion \- AktienCheck\.de](https://news.google.com/rss/articles/CBMic0FVX3lxTE01MC05RFZlN2NIRXQyS0pud2Rib2g5UEpfX0VWNFVUYlhUZnhvZlJ5cmlCVFB6ZWhBaVBPa0xqVU1zc3Q3M0pXWTRHOXN4bFJ3R2dnaExPUmM3NGpQM3hFWkdERnNsSThGdWtVYzlTei1FSVE?oc=5) - AktienCheck\.de (2026\-12\-28); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [Eli Lilly is Up 25%, With 25 Buys and 2 Sells, and a $1,530\+ Consensus Target \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMitgFBVV95cUxQZ3NsNUZob0hMWkViSFE5SlpoamdWalBxdnRDUzF3Mk80ai1felpXYS00bEJMNWVYdjRlUG1QRzBoaExVak5FMTg4cDhTZ2Z3b3I3SERqMERvYVVtQ3JiSGFpUzZEaUVHSTZyNlZwRUJMRnFJRjJzZ0xwV1VpWHRvN0c0TkdkTG9QdDdZR2haLWFxSVExNDlnaTVSbmlUWjR3N25yU0tpTmdrY0F3SWJFMnhwa05KQQ?oc=5) - 24/7 Wall St\. (2026\-12\-28); headline only
- **NEW** [Weight\-Loss Wars Heat Up Ahead Of 2027 — NVO, LLY, GPCR, ABBV And AMGN Lead Biotech’s Year\-End Watchlist \- TradingView](https://news.google.com/rss/articles/CBMi8gFBVV95cUxQY2d2b0JUWnlsNzl3M2F2NXpvTUZvZXlaVjdMeU02NlpLOUJMeTF1TW1mSHZlNGdWX2NZaHpKT200TnF0TDF4eGJEVFdaak5WYUZPX0RSVDlBYjU0dF96dnZUM0JpRkNjNFRFZ2JPYjI5cGdHLWNOX0YxQ0NKcHZCZHdVOEJBUjFtd05yUEJuLWdYd2FOLWtMdG9kYldOTVVubU9PUGdNRXd2eFBnOVpUOE9Lb2pHYi13Vk5LdVJYclhfYk9sSTRLOWVhaU5IVmFnQ0FEY1V4Q2RCWWlxSjMyMkQxV1g4SHR1bExFeldtUzRvZw?oc=5) - TradingView (2026\-12\-28); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet: Why Google the best Magnificent Seven stock for 2027 \- Invezz](https://news.google.com/rss/articles/CBMiogFBVV95cUxPV1N6MGg3VkNBVWhEcDM4eFB1ZjBnX1dNSElyWDFGMEV1MGRmVEN4TUdQMV9fYnNjNDl2X05aXzVxNXFyeE9VY3BOQkJJRmRPVmlyWGQxVVJYUGYxcVRodjV6UDJ4RFFWYjVmVWNBTHVMWUlqYTV2NjhQSUNBVW8xMHE2dFNPMENJMlNGMkUtb29ZY1gzd1daT2Y3OGtQWjdsVVE?oc=5) - Invezz (2026\-12\-28); headline only

**META** Meta
- **NEW** [Muse Spark vs Llama: Which Meta AI Model Is Better in 2026? \- Emergent](https://emergent.sh/learn/muse-spark-vs-llama) - Emergent (2026\-12\-28); article read
- **NEW** [MeitY tells Meta to “fix” automated systems on removal/blocking of posts \- BusinessLine](https://news.google.com/rss/articles/CBMiywFBVV95cUxNbmo4NC1POXJXVm9lLUFFVGdnMmRxeTlLSWQxUGFWUWpPWDFJUUw2aG5NQ3IwYkNjMDJIYzFKX2JycmhOdktnZmJSallzNUZIWmFsV2ZnZkp6V2tKV0dOeUt2YUI5b0JCSHZUWnpPdnhwOWRRVFFuMk1IYnNjb3MzeHhISHhMeWNhb1hVdHdzR1lXYUdnbDFyMUJJdkh2TWpyUlpBNnBQOWlpYld4YUlkMmZraXpZdWJxTXhFUXdvYTA4aW9OaVhGT3Fzc9IB0gFBVV95cUxQNVVPaDZWV3pvdVJBZWowd2JqcThTekxGTGprVDd4Z0pWS0d6ZFFtOUZLTjJFdkg2aHg1OTRheWFad1dKcllKVGVMb2cydWpDWlBaQ2hvVlcxamdReTgtdXk3N3ZQb0M0YVdtWVJ1R256LTJ4Tmp4b1c3Ny0wRFo2aVYzT1hiTlczckFHVzdKaF9XRkUtZTFxbE5ydVJKakNIM1BSYV9URDRxb3BsWndGaFlEUUdXVmNVYVNWVm9WbzJPYzctbzJ4aU9IR1lBNDZMUlE?oc=5) - BusinessLine (2026\-12\-28); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon plans to sell Trainium chips outside AWS in late 2027 as it expands its AI chip business\. \- Pluang](https://news.google.com/rss/articles/CBMidkFVX3lxTE5hZkh0ckNMYk1VQmJkcUJ4S0pDaEhKVXg3Q2YtVUhpVlhLRWNBZXFMWGtNNGZwQ2RjZ2t1OFdFdjI1RzNxMHBrRHBJNkpYODVlRG04M3ctUFVORHFDTUtycVdvRy12eEtKd0pyOVVmRU5raUoyc2c?oc=5) - Pluang (2026\-12\-28); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Nvidia slides as Trump clears way for China chip curbs; rare earth stocks rally \- PrimeXBT](https://news.google.com/rss/articles/CBMiqAFBVV95cUxNOTVkZU56WFgtcndwc0x1a1ZEc0NaNXA1OGJweEk0cnh1Y194YWQ1cXdfOWNFQzlrX3FRRVdNcU5PMG1qSDB5cl8xVENDb29JS3pCekF1cExPSDdmWkVLSDFLNGp0RUVGeGsweGhhamRjbUFTdXBzWXByLVpRYmhqMlBtaUpRR2doSVQ5dWN1aEdYZnplZERCamRERkxYdkpDUzNDZ1hnZTM?oc=5) - PrimeXBT (2026\-12\-28); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft Provides Mitigations for Windows SMB Flaw \- Petri IT Knowledgebase](https://petri.com/microsoft-windows-smb-flaw-mitigations/) - Petri IT Knowledgebase (2026\-12\-28); article read
- **NEW** [Burn $33\.5B in Cash or Bank $18\.6B? Amazon vs\. Microsoft Just Exposed Who’s Actually Paying for AI \- AOL\.com](https://news.google.com/rss/articles/CBMickFVX3lxTE42WVNsUnQwcDJNNkplQ2k3MmduN1lvSzJPVk9iWktaeDNkdEtuVERzZHc4WW9CNEdYWV9DeWxOSEczMnF0aG9YQVhPeEJic0tsU1RHUDZTcjBvb2MyTlJRY2VBX2JwV3dGSjNVdkpBUnJfdw?oc=5) - AOL\.com (2026\-12\-28); headline only

Company watch: 10 companies, 20 stories, 20 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 179 model calls and 2608 seconds over 84 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 86
- The model provider could not answer: 44
- Question date contradicts the resolution date: 1

Gates that have not fired yet: Model answer unusable; Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; and 13 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-28 14:23 UTC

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
