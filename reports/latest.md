# Polymarket suggestions

Updated: 2026-12-29 14:22 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 62 multi-outcome sets.
- Markets: 2,088 open markets listed, 112 passed the hard filters (55 distinct events after collapsing 57 duplicate markets of the same event), 8 reached the full analysis.
- Companies: 10 watched companies, 18 stories, unchanged since the last check.
- Closest call: Israel x Iran ceasefire continues through January 31, 2027? (stopped because the model had no usable view).

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 56 minutes over the last 23 intervals (the workflow asks for 30). Across 8 markets it looked at, and 2,208 56-minute windows in their price paths, the YES price moved a median of 0.0 points in 56 minutes, and moved at least the 6 points it needs as a minimum edge in 47 of 2,208 (2.1%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 8

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 62 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-29 14:21 UTC
- Previous completed run: 2026-12-29 12:33 UTC (108 minutes before this one). The workflow asks for a run every 30 minutes, so about 2 scheduled runs did not reach this record in between. GitHub drops scheduled runs under load, and a run whose commit failed leaves no trace here either. A missing report is the schedule or a failed commit, not a quiet market.
- Open markets listed: 2088
- Markets passing the hard filters: 112
- Market feed health: ok (2088 of 2088 markets well formed)
- Duplicate markets of the same event: 57
- Markets screened without a model call: 12
- Markets that reached the full analysis: 8
- Model calls spent: 5 (ceiling 8)
- Markets that reached the model: 2 (ceiling 2)
- Suggestions: 0
- Model provider: fallback (gemini-3.5-flash-lite), because the primary refused

Markets passing the filters, by category: Other 28, Geopolitics 11, Crypto 8, Sports 3, Economy & Fed 2, Politics & Elections 2, Companies & Earnings 1

Where the others went:
- Rules could not settle the question: 1
- No usable news: 0
- News search failed: 0
- News already priced in: 3
- No article could be read: 0
- Model had no view: 2
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 0

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-29 05:00 UTC \(9 hours old\); no call made this run\.

## Closest call this run

Israel x Iran ceasefire continues through January 31, 2027? (Geopolitics) stopped here: model had no view. That is the furthest any market got this run.

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2026-12-29 12:33 UTC, 2 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-29 12:33 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [NHTSA widens Tesla door handle probe to 3\.7 million vehicles \- qz\.com](https://qz.com/tesla-door-handle-probe-nhtsa-widens-3-7-million-vehicles-122926) - qz\.com (2026\-12\-29); article read

### Banks

**JPM** JPMorgan Chase
- **NEW** [Could Credit Card Rate Cap Derail JPMorgan's NII Growth? \- Yahoo Finance](https://news.google.com/rss/articles/CBMilgFBVV95cUxQdDBWTzRaMXJwMnlmM2pjM0t2Rk85aGtCMTZmNkhYcVd0Tk9PUDg5R3RaalQ4SmdJT1RrQVZSa09UX2M0czJkRDlFV0FJcWc1czV4SkdQeG8xVi1DcldaOEE1Mmtxcl91R2ZqblFLU2FaZ3FnTmRrM2thb1AzM3I4Nndwcy1qemEwMDNEQTVTRVJwcUJJYWc?oc=5) - Yahoo Finance (2026\-12\-29); headline only
- **NEW** [Market Chatter: JPMorgan Facilitates $747 Million Zain Payment to Syria \- Moomoo](https://news.google.com/rss/articles/CBMiswFBVV95cUxPWjhpTGRha2U0YTFFR3lrRnhZR0ljZ3ZJanpBLVRrQkFlbGUwbmctZG4tZXdzUFFfay1PNEFMOHpmTkRCaE56cENORFlsYUVMb3RBUURjcEU3cmZVcW50RVMxR1BLSFhrVERrWFY5ZmttT0gwdjRweWhybEdkSjZhc2hONDVQY0szS2QxUkdSY1hCcDQ5SnM5cW9oMjFGajdSbko1X2FCOXh3elZlN0ZIa3IwZw?oc=5) - Moomoo (2026\-12\-29); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple posts guidance as to how to return its products without a receipt \- O’Grady’s PowerPage](https://news.google.com/rss/articles/CBMinwFBVV95cUxQM0x6ek9fMlgtNXdNS1NkYnQzZHoyLWJ6a2NKeHNqNmF0MDVsM2s2cVNlT3cyVmNNTXJYZ3lRUUR5aEM2RzM2cUpkRmY1MmxNb0dyYjRyTTdwd2RUN2RNQ2RlRzF2ckVPYnNud1QwTW8xbXB3N3B5czZiUUVaRXAzZnhEcE9fb1doSUNJQk03OHdFZEp6RkdzVV9EcnRUZTg?oc=5) - O’Grady’s PowerPage (2026\-12\-29); headline only

### Energy

**XOM** Exxon Mobil
- **NEW** [An 8\-Day Winning Streak Has Exxon Mobil Stock Up 10% \- Trefis](https://news.google.com/rss/articles/CBMisAFBVV95cUxNMXROd0ZsWmZ6WHdGbGtIUG5ZYmNER0pJX2ViQXhsNXRKUC1GbzNRRkNrZjc4VG5LekZ6NHNUWEh0VHVITExXbUtmZm5CSE1KNWFsd09xcVBOUHhBU3VQWjQyRUxmZHlaUXE5UU1YbE1id1JsQkFVVVZ6LWZXSHY0eF9nZ29xQ3Nqa2RDM1YxVWEtVlFUTksyb3N1YjdXdnE5N1FPZ1E1S3BHVi1GbF83Sg?oc=5) - Trefis (2026\-12\-29); headline only
- [Exxon Mobil için kritik vergi oylaması yapılacak \- Borsatek](https://news.google.com/rss/articles/CBMid0FVX3lxTFBUV0NTbWJiSUhDaVFPTFMtekcxSmJES3ZOR2tzVDJfaTF4WGNVUFlMdmFUT2ZtSDFKOUlDVkFWMG5GZFpPbUo2V05uQ3Fzampaa2dFZk9yQ2tPSWt0Ry1GNTh0YV9ndzNFaUdicWh6eFAxM0pqNzZz?oc=5) - Borsatek (2026\-12\-29); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [Lilly says retatrutide outperformed Zepbound in a trial and plans to seek FDA approval in early 2027\. \- Pluang](https://pluang.com/en/news-feed/eli-lilly-prospek-obat-penurun-berat-retatrutide-2027) - Pluang (2026\-12\-29); headline only
- **NEW** [$10,000 In Eli Lilly Became $79,700\. In Peloton, It Became $382\. \- Yahoo Finance](https://news.google.com/rss/articles/CBMikgFBVV95cUxOR1AwQVBWUXZGZGpjUlZTVm5jZzZDa0VFMEhhcFhldHdVUEVSUVlqOVVlRnFlcjA2bGowQ1E1Zm9VYjh3Mkl6YVhMN2FuWHcwWXlIdW9CUjdGSzl0UVEtMENXeVA5VnBHVmx0NUpnOTI2RjJ5bHluSjlFWTJFWGZDeTNUWVpmWnBrYk9YVUtxQ3c5UQ?oc=5) - Yahoo Finance (2026\-12\-29); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Google \(Alphabet\) Earnings Date 2027: No Date Found Yet \- FourWeekMBA](https://news.google.com/rss/articles/CBMiWEFVX3lxTE5NOFM1QzFiTVd2bVFzMjZRbGoxcTBGMklodThlcVJnZEc3dmI4bEJxRVJhanhmdVhLOE5XZmx6S1pEeTZKMms0UndWbENoNHc4eGhjT0tBbDA?oc=5) - FourWeekMBA (2026\-12\-29); headline only

**META** Meta
- **NEW** [OpenAI, Anthropic, and Meta Face Court Bid to Suspend Advanced AI Models \- CoinCodex](https://news.google.com/rss/articles/CBMiqwFBVV95cUxNN1RUUzFjcVg4XzNfSXhhZUswdUFFWkltbGkwVnp6UkZGSWR3blBFbWFYT2UzRUhYOXRsUW4xZlZzS3ZzQTUzY2F6ZUJTWmUxd1R4c2tFLXhqTnNHSUhEVEhaWlJ5TnhGRWk4TVZYMWI3RDZTTkliOTIxbjRobGxyamVvTEVTTHdwcHRtZjBUMXJwdmtpZ25NYm9WSHdyMU1VMUhXeGpvMzVnalk?oc=5) - CoinCodex (2026\-12\-29); headline only
- **NEW** [Kingdom Holding sells $2 billion of stakes in Citigroup, Meta, Uber \- Quartz](https://news.google.com/rss/articles/CBMihgFBVV95cUxPYzRIZmt1S0xPTF8xZTc5V3VUNG9ETFZxblRaUVg2cDJFVWIyZS1oWEtyR1dMdVlqUTYxdUQ4YVJtZEpXVkQ1VXEzc3BrMjRYNXJBSUQ4bTB4c2xWZ2pBd0t2Z0g4VG9DYjI4czFtTW8wdWVOYmtuNlBtOXhJU2dFeC1JaXhWZw?oc=5) - Quartz (2026\-12\-29); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon patches Health AI after researchers say they exposed its code \- Quartz](https://qz.com/amazon-health-ai-assistant-researchers-code-patch-122926) - Quartz (2026\-12\-29); article read
- **NEW** [How I'd Split $3,000 Between Amazon, Apple, and Coca\-Cola \- Nasdaq](https://news.google.com/rss/articles/CBMijAFBVV95cUxOX3pJeG44M1VmQlA1QW85bkxYYlZ6WlA0OFJSVlV4YWN1b1RvUUs1OVdkd3lRbGNqTjROWnpZbGJ0ZFZPVU9MMDdKTXNDZ0RWWG5KbVppN0F1ZmpJQ3ZCNkF1MTV2c0FpM2E5R1R4V0g2T3FuQ0V1NjdRMXhkdnVrUFdrTVR3eWdlT2dQOQ?oc=5) - Nasdaq (2026\-12\-29); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Nvidia shares slide sharply as Jensen Huang scandal and federal probes rattle investors \- Crypto Briefing](https://news.google.com/rss/articles/CBMid0FVX3lxTE8yRWJTaVBiZVAwOURKenlQcXhLV083eG81aTVrWDkwbmhacF8yaFpZM2dmR2duWlpEOUJHZU1jOW9GSU40aFNvMFhaem5Xc2JkZmtieWM0aTZnR3o2aU1IZGxHaU9VNlFfQXlqVHBOMFd0dWFFN3V3?oc=5) - Crypto Briefing (2026\-12\-29); headline only

### Software

**MSFT** Microsoft
- **NEW** [MSFT Stock Dips 0\.62% After White House Offshoring Memo \- JournalArta](https://journalarta.com/en/2026/12/29/microsoft-stock-slips-0-62-after-white-house-memo-targets-contractor-offshoring/) - JournalArta (2026\-12\-29); article read
- **NEW** [Microsoft Fell By 10% In 3 Months: Wells Fargo Expects 60% Growth From Here \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMitwFBVV95cUxOdGpUdV9hVjk5YlcwV2J3akhESkRzOXFBMmhxU2w5UktrRFgtTDgwSXZBX1BkbVBodWljaE5jSFJCa2pOV3RGSEJiMXFrNi1tN3pFaDkyWWlJNVlCX01aTF9SanI4aGhmN3FDQzlQUmwtQ09ObXNWN2s5b1lPMDU5anBtamF3ME0zcFRUeUZNMFEyZFFlSFZpWkRJeTJNdjBYendBbXhTYmRyNjJ5ZmRTbFh0d01LZTg?oc=5) - 24/7 Wall St\. (2026\-12\-29); headline only

Company watch: 10 companies, 18 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 190 model calls and 2965 seconds over 106 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 50
- Model had no view: 2
- Question date contradicts the resolution date: 1

Not gates: the model provider could not answer 20. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-29 14:22 UTC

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
