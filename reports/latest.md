# Polymarket suggestions

Updated: 2026-12-28 04:19 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided books and 86 multi-outcome sets.
- Markets: 2,091 open markets listed, 108 passed the hard filters (62 distinct events after collapsing 46 duplicate markets of the same event), 8 reached the full analysis.
- Companies: 10 watched, 16 stories, unchanged since the last check.
- Closest call: Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (stopped because the model provider could not answer).

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 8 markets it looked at, and 2,178 hour-long windows in their price paths, the YES price moved a median of 0.5 points in an hour, and moved at least the 6 points it needs as a minimum edge in 76 of 2,178 (3.5%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 8

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 8 two-sided books and 86 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-28 04:18 UTC
- Previous completed run: 2026-12-28 03:05 UTC (73 minutes before this one)
- Open markets listed: 2091
- Markets passing the hard filters: 108
- Market feed health: ok (2090 of 2091 markets well formed)
- Duplicate markets of the same event: 46
- Markets screened without a model call: 12
- Markets that reached the full analysis: 8
- Model calls spent: 3 (ceiling 8)
- Markets that reached the model: 2 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 32, Geopolitics 14, Crypto 8, Economy & Fed 3, Politics & Elections 2, Sports 2, Companies & Earnings 1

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

Run notes:
- Santiment: refreshed bitcoin, ethereum, solana, xrp at 2026\-12\-28 04:18 UTC \(call 1 of 2 today\)\.

## Closest call this run

Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (Economy & Fed) stopped here: the model provider could not answer. That is the furthest any market got this run.

## Result

Nothing to report: no market could be evaluated, because the model provider did not answer. That is not a quiet market.

## Companies and sectors

(unchanged since 2026-12-28 03:05 UTC, 73 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-28 03:05 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- [Tesla Stock Forecast: Can Record Vehicle Deliveries Fuel a January Rally? \- Coinpaper](https://news.google.com/rss/articles/CBMioAFBVV95cUxNTHA4RG12cjItaWswT3hTZEQ4cUFwcTZjbER0ZWpFd2dtUHV4LW1qUFMwWHpRWW9QY1BhQjhWdVJDTU5VLUIxYWZwTm1VSWVXRk5vM3hMQWMtWkRpaGZCclJyLXVkaXFrUkNKOC1zMG9Vb21hTUFZVWJoT0pLVlBqeWhGMEc2a2V0ZWtjSGlhNUlLT0gzY0ZSeENrWjRzRXBh?oc=5) - Coinpaper (2026\-12\-27); headline only
- [Tesla Stock Has Started 3 Years in a Row With a Double\-Digit Drop\. History Says How the Year Usually Ends\. \- Nasdaq](https://news.google.com/rss/articles/CBMivAFBVV95cUxPY195UDJHSWNHM0ZWUnREWEtXWExWWEd1U2JCNURROVZTOGZwUFZybkc1aXdLUWRLWnB5NnVVcWZxd0lSMkZCNWxKNmkxLXRJb09uQjR0RzhRcUlVRTZRMTk4Z0dVN3JaZlh2bENUbldQMGViVXRaYTJvZGRKWVc1bjAtQXk0VTV0T01mUDJnbXhRak9NTmVxUFlfUll6Y3l4X1Znem02Njd1akduUV9kNjhSZ2o2VG9WdjI5Tw?oc=5) - Nasdaq (2026\-12\-27); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [JPMorgan Chase: AI Giants Face $930B Cash Flow Black Hole — Could SpaceX Be the Unexpected Solution to Plug This Massive Gap? \- 36Kr](https://news.google.com/rss/articles/CBMiU0FVX3lxTFBvLVg5VW1zeTBIS3J1NnpTbkd4ejlkbTVfSVF0YUo3ZWRmd0JrQ3g2TUxIbWlTYWNvWXRJWXBtbUwwQi16cU5lZDlNT2tsVzgtTlV3?oc=5) - 36Kr (2026\-12\-28); headline only
- [JPMorgan Increases Bet on World's Largest Bitcoin Treasury Firm by 50% \- Cryptonews\.net](https://news.google.com/rss/articles/CBMiWEFVX3lxTE1yenFmZHhXcG8zdk1hN1lJaXJBWndOeEVfcEtDRVdma0hpQU1BdGxIcnN4UmowWndtbW5ScEF6bERGcDJXeDljSHpid0k2eTNhRjhTZFVWdzc?oc=5) - Cryptonews\.net (2026\-12\-27); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [What Does Eli Lilly \(LLY\) See In Its $18 Billion Genetic Medicine Bet? \- Yahoo Finance](https://finance.yahoo.com/healthcare/articles/does-eli-lilly-lly-see-010437501.html) - Yahoo Finance (2026\-12\-28); article read, partial
- [Eli Lilly Earnings Date 2027: No Date Yet; Was Feb\. 4 \- FourWeekMBA](https://news.google.com/rss/articles/CBMiY0FVX3lxTE5SLTNwLW4tLTdVdl9pUnBfbmtQSmRMV3lxZUVXRDRZdWdUTl9odnNxR3dtYm1OOUlzYTdNQ1VpU29CbS1sanF6MExCX1EyUG0xMmJuRDFzM2Y0SFotUG5xNC14QQ?oc=5) - FourWeekMBA (2026\-12\-27); headline only

### Internet and advertising

**GOOGL** Alphabet
- [Alphabet gives investors about $102 of indirect exposure to SpaceX and Anthropic per $1,000 invested, the author says\. \- Pluang](https://news.google.com/rss/articles/CBMifEFVX3lxTE5tVnVKTFE3Z0p2dzBrdS10a2hHcG4zYmk0OGFMaHh2LVE4NzhqSGNqSGFqSmFpSC1UeTl4SGY4a3BKQ0xTQUdxNlp3cFg1TmNrM3U5dmR0aUxaVkRTTXQ2X2ZEbUpvMkI4RDBDcDI0d0JoN1VQeEZRMGxpS2o?oc=5) - Pluang (2026\-12\-27); headline only
- **NEW** [I Own Alphabet Stock\. Do I Really Need to Buy SpaceX and Anthropic in 2027? \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxOazZsb09qMG5DWHFHcWN0MEdnamRjMi1Fa1dEejNpUmxJU1BOejFNWXBEUmdyY3kwNTJCTG1YeFlxenZOYlJuTU50dkxhVzg4NkhySjg2aFZRa2ZtM3BSanZQLWFELS1GVURoQld4UG1FU2U4NW80VEVUMlVlc1VLNjFZdERxbGVGWERDZl9yelNPVDZ1TGYydk1R?oc=5) - Yahoo Finance (2026\-12\-27); headline only

**META** Meta
- **NEW** [As data centre protests spread in Massachusetts, report claims 'Chinese connection', Meta top exec Andy S \- The Times of India](https://timesofindia.indiatimes.com/technology/tech-news/as-data-centre-protests-spread-in-massachusetts-report-claims-chinese-connection-meta-top-exec-andy-stone-agrees-says-those-fighting-data-centers-may-have-acquired-some-strange-bedfellows/articleshow/137094850.cms) - The Times of India (2026\-12\-28); article read
- **NEW** [Business may be booming … but JEDD is being eyed to allow Middleton Twp\. to collect income tax at Meta site \- BG Independent News](https://news.google.com/rss/articles/CBMi0gFBVV95cUxORU9lYmhIaG81bEthX09rSHJrVUlmYkg5M0dNcWJzTnRxamhWZUV0bm9wU2NEY0xNWHhVUEdaYlpkTWZ2dUFmV1A4QjFGNmVjbXRmTVZHaWMyLU1ZcGdDc3FDbEsxM055dVM0RFlCckVScTA1REJzNU1GV3Frd2U5TjBjS19MaE8yRmI0NGRGRFBEcURDdXByVlZSVGJTY0dDNS1fUlhYWFhSaUZhanRoa0wyNG9vMGJPYmI4UTNFc2NrUDU3UFJxSTF1bDRxYUVLSVE?oc=5) - BG Independent News (2026\-12\-28); headline only

### Retail and cloud

**AMZN** Amazon
- [Thousands of Amazon Prime customers owed refunds over 'secret slowdown' \- see if your neighborhood qualifies \- The Sun](https://news.google.com/rss/articles/CBMigAFBVV95cUxPdGxKcF9JN0VtLUlXbVcwcUJNcUl0YzV4RHgtQjQwTWxyZHE4SnUwY0FubU1ibHQ2LWR0RDc5UjdrRElyN0I4N1RxT1ZvZGJJRzVtYzZuYXNBM3ZfTHNlWFhzLWIyMExhallTa05vZ2NEOUhBWENsQUE1ek1IMWExcQ?oc=5) - The Sun (2026\-12\-27); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Nvidia Faces a January 1 Chip Deadline After a Messy Holiday Week \- Money Morning](https://moneymorning.com/2026/12/28/monday-market-pulse-december-28-2026) - Money Morning (2026\-12\-28); article read
- **NEW** [Trump Says China Chip Bill Is ‘Bad And Dangerous’ But Will Let It Pass – NVDA, AMD, INTC Stocks Slip, While USAR, UUUU, MP Shares Gain \- TradingView](https://www.tradingview.com/news/stocktwits:4ca55d3ec094b:0-trump-says-china-chip-bill-is-bad-and-dangerous-but-will-let-it-pass-nvda-amd-intc-stocks-slip-while-usar-uuuu-mp-shares-gain/) - TradingView (2026\-12\-28); article read

### Software

**MSFT** Microsoft
- **NEW** [What Could Trump’s Offshoring Memo Mean For Microsoft \(MSFT\) Stock? \- Yahoo Finance](https://news.google.com/rss/articles/CBMingFBVV95cUxPMldEQ3lBSU80d042QlJ3MHQ4aFFMWVdrWjduZVEwZTRWQkpYLS03YzNacXRWZ2dQOW1RcEYwbjU0b0tSV1laTkRTSmdtaDRyNWpiNDZHblk0dVI5b1dvVDNSc2tMMW9PRi1fNklYN1huUktNdmJvZi1kU2hzbl9YMGtiVUwteVpERVdkRzVSWktGaHJUM3ZLbG5RRE82QQ?oc=5) - Yahoo Finance (2026\-12\-28); headline only
- **NEW** [Microsoft’s $360 AI proposition faces an uncomfortable test \- TheStreet](https://news.google.com/rss/articles/CBMimAFBVV95cUxPbGd5VkU5SVdpWVFEMFBrOS10SEprb3hoV3JfQzJDM0g3bVd4OFBDNXhWQ3BmNnh3NTNOcjRSbFpqdkJFeE44aHpPVk5fVUowaXNFa1VDUzQwLXV4TURjeS1ubmpJLTV1OFFKc2NUdU9IMDJabHp0ZDJoekJrS0swOWVDUUJqX0Q3aEFIZTNmOHJpaDQ3OXRBUQ?oc=5) - TheStreet (2026\-12\-27); headline only

Company watch: 10 companies, 16 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 174 model calls and 2453 seconds over 76 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 119
- The model provider could not answer: 57
- Question date contradicts the resolution date: 8
- Model answer unusable: 1

Gates that have not fired yet: Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; No model key was configured; and 12 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-28 04:19 UTC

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
