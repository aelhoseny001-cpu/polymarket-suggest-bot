# Polymarket suggestions

Updated: 2026-12-28 00:21 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided books and 74 multi-outcome sets.
- Markets: 2,056 open markets listed, 108 passed the hard filters (58 distinct events after collapsing 50 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 15 stories, unchanged since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 12 markets it looked at, and 3,231 hour-long windows in their price paths, the YES price moved a median of 0.7 points in an hour, and moved at least the 6 points it needs as a minimum edge in 139 of 3,231 (4.3%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 8 two-sided books and 74 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-28 00:21 UTC
- Previous completed run: 2026-12-27 23:46 UTC (34 minutes before this one)
- Open markets listed: 2056
- Markets passing the hard filters: 108
- Market feed health: ok (2055 of 2056 markets well formed)
- Duplicate markets of the same event: 50
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 0 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: not asked this run (unavailable at the last check)

Markets passing the filters, by category: Other 31, Geopolitics 11, Crypto 7, Economy & Fed 3, Companies & Earnings 2, Politics & Elections 2, Sports 2

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. The next run asks the provider again.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

(unchanged since 2026-12-27 23:47 UTC, 34 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-27 23:47 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla Stock Forecast: Can Record Vehicle Deliveries Fuel a January Rally? \- Coinpaper](https://news.google.com/rss/articles/CBMioAFBVV95cUxNTHA4RG12cjItaWswT3hTZEQ4cUFwcTZjbER0ZWpFd2dtUHV4LW1qUFMwWHpRWW9QY1BhQjhWdVJDTU5VLUIxYWZwTm1VSWVXRk5vM3hMQWMtWkRpaGZCclJyLXVkaXFrUkNKOC1zMG9Vb21hTUFZVWJoT0pLVlBqeWhGMEc2a2V0ZWtjSGlhNUlLT0gzY0ZSeENrWjRzRXBh?oc=5) - Coinpaper (2026\-12\-27); headline only
- **NEW** [Tesla Stock Has Started 3 Years in a Row With a Double\-Digit Drop\. History Says How the Year Usually Ends\. \- Nasdaq](https://news.google.com/rss/articles/CBMivAFBVV95cUxPY195UDJHSWNHM0ZWUnREWEtXWExWWEd1U2JCNURROVZTOGZwUFZybkc1aXdLUWRLWnB5NnVVcWZxd0lSMkZCNWxKNmkxLXRJb09uQjR0RzhRcUlVRTZRMTk4Z0dVN3JaZlh2bENUbldQMGViVXRaYTJvZGRKWVc1bjAtQXk0VTV0T01mUDJnbXhRak9NTmVxUFlfUll6Y3l4X1Znem02Njd1akduUV9kNjhSZ2o2VG9WdjI5Tw?oc=5) - Nasdaq (2026\-12\-27); headline only

### Banks

**JPM** JPMorgan Chase
- [JPMorgan Increases Bet on World's Largest Bitcoin Treasury Firm by 50% \- Cryptonews\.net](https://news.google.com/rss/articles/CBMiWEFVX3lxTE1yenFmZHhXcG8zdk1hN1lJaXJBWndOeEVfcEtDRVdma0hpQU1BdGxIcnN4UmowWndtbW5ScEF6bERGcDJXeDljSHpid0k2eTNhRjhTZFVWdzc?oc=5) - Cryptonews\.net (2026\-12\-27); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [Eli Lilly Earnings Date 2027: No Date Yet; Was Feb\. 4 \- FourWeekMBA](https://news.google.com/rss/articles/CBMiY0FVX3lxTE5SLTNwLW4tLTdVdl9pUnBfbmtQSmRMV3lxZUVXRDRZdWdUTl9odnNxR3dtYm1OOUlzYTdNQ1VpU29CbS1sanF6MExCX1EyUG0xMmJuRDFzM2Y0SFotUG5xNC14QQ?oc=5) - FourWeekMBA (2026\-12\-27); headline only
- [Alphabet, Eli Lilly and UnitedHealth: 2027 opportunities and risks \- Azat TV](https://news.google.com/rss/articles/CBMihAFBVV95cUxPdWRXZTVZN2tXcDJSbFpKYnRjNlk4RjJjSTJNTVVwaUJlR1lYdC1nekU5VlFMZ2NkT2VLRDh5VWFEZXoyeDB5akl1MXFZRGN6bmFDc0phZ2U3UmRveXNUNDB2SXRqYjNXYWg0blY2QWNCanFmTk5nZk5xVzEzOXVPaERRaTQ?oc=5) - Azat TV (2026\-12\-27); headline only

### Internet and advertising

**GOOGL** Alphabet
- [Alphabet gives investors about $102 of indirect exposure to SpaceX and Anthropic per $1,000 invested, the author says\. \- Pluang](https://news.google.com/rss/articles/CBMifEFVX3lxTE5tVnVKTFE3Z0p2dzBrdS10a2hHcG4zYmk0OGFMaHh2LVE4NzhqSGNqSGFqSmFpSC1UeTl4SGY4a3BKQ0xTQUdxNlp3cFg1TmNrM3U5dmR0aUxaVkRTTXQ2X2ZEbUpvMkI4RDBDcDI0d0JoN1VQeEZRMGxpS2o?oc=5) - Pluang (2026\-12\-27); headline only
- **NEW** [I Own Alphabet Stock\. Do I Really Need to Buy SpaceX and Anthropic in 2027? \- Nasdaq](https://news.google.com/rss/articles/CBMioAFBVV95cUxPalE4Q3I1Mzc1SUJsRXNKc3FRSFFtcDdFVlo2dHFpcWNESGFOYVNRM3dwVFl0emtyNVVaS3lOSXdSOTV4a0ltekRhejVYOTdYR1BhN3RSV2lZXzdkU2hNUVBnWG9aSmZjQTV6bGI1T2xqbnFfVzVXZ0RQekc3UDJwLVN0TVlSZlBHSkhwbXg5aWVYLVVqUlMxZ0lVWHNJbkhp?oc=5) - Nasdaq (2026\-12\-27); headline only

**META** Meta
- **NEW** [Oracle, Meta, Nvidia CDS Hit Records as AI Hedging Jumps Sixfold \- AI Weekly](https://aiweekly.co/alerts/oracle-meta-nvidia-cds-hit-records-as-ai-hedging-jumps-sixfold) - AI Weekly (2026\-12\-27); article read
- **NEW** [AI Debt Insurance Hits Record on Oracle, Meta, Nvidia Bonds as CDS Trading Grows 6x in 2026 \- AI Weekly](https://aiweekly.co/alerts/ai-debt-insurance-hits-record-on-oracle-meta-nvidia-bonds-as-cds-trading-grows) - AI Weekly (2026\-12\-27); article read

### Retail and cloud

**AMZN** Amazon
- **NEW** [Thousands of Amazon Prime customers owed refunds over 'secret slowdown' \- see if your neighborhood qualifies \- The Sun](https://news.google.com/rss/articles/CBMigAFBVV95cUxPdGxKcF9JN0VtLUlXbVcwcUJNcUl0YzV4RHgtQjQwTWxyZHE4SnUwY0FubU1ibHQ2LWR0RDc5UjdrRElyN0I4N1RxT1ZvZGJJRzVtYzZuYXNBM3ZfTHNlWFhzLWIyMExhallTa05vZ2NEOUhBWENsQUE1ek1IMWExcQ?oc=5) - The Sun (2026\-12\-27); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Nvidia Stock Forecast: Could NVDA Become a $5T Company Again? \- Coinpaper](https://coinpaper.com/41442/nvidia-stock-forecast-could-nvda-become-a-5-t-company-again) - Coinpaper (2026\-12\-27); article read
- **NEW** [NVIDIA \(NVDA\.US\) is set to enter the frontier AI model arena\! Competing alongside its largest customer could bring new opportunities for ASIC manufacturers\. \- Moomoo](https://www.moomoo.com/news/post/1008611748/nvidia-nvdaus-is-set-to-enter-the-frontier-ai-model) - Moomoo (2026\-12\-27); headline only

### Software

**MSFT** Microsoft
- **NEW** [Steve Ballmer Paid a Record $2 Billion for the Clippers in 2014 and Said It 'Doesn't Look Like the Craziest Thing I've Ever Acquired\.' The NBA Just Sold a Las Vegas Team for $10\.5 Billion\. The Same $2 Billion in Microsoft Stock Would Be Worth $21 Billion \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMi0gJBVV95cUxOSnhsZk5uUlF5WnZFT2t5OGJsNkV3d2R0ajBLTHdQa2UtVVVITWViZDQyV2xQMUxTaHVBSGFHMGJocjFUdFRWemE3eWRHQXJ2SkozVFZVUS1xZG43R2d0NGdTV2U3cjluUlNQSUQxMkZES2dZcjNGejJ1WHlabWF4bDVhR1E1Y3dSNVBpRTRrWVFuN1RWQlpDUXBBdHRxci1RNE5wdjMwZmJUQkRmMFZEMVJPeGtjZENQVUJPYngtRnJ5WERZcnlwRXlyaGxMeU1yZnNhNF9QUWpfZnBtWXhwWDR1UlF5aVZNdzZXdFR0clFHU3hCNWl2T0VLeVlObnZDLVJYdnpQaTlza0p2RmZDX0RiSl82SjhqVWJveVR6Wk54VnBtMWhFLVN2RXNXZEJTRUptTGNfd252QUp6U0F0T3QzbHVLS0pyRmJybUhzb0F6QQ?oc=5) - 24/7 Wall St\. (2026\-12\-27); headline only

Company watch: 10 companies, 15 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 167 model calls and 2360 seconds over 73 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 130
- The model provider could not answer: 56
- Question date contradicts the resolution date: 9
- Model answer unusable: 4
- No article could be read: 2

Gates that have not fired yet: Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; No model key was configured; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-28 00:21 UTC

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
