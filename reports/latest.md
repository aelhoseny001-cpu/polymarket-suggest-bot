# Polymarket suggestions

Updated: 2026-12-27 20:54 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 8 two-sided books and 61 multi-outcome sets.
- Markets: 2,088 open markets listed, 102 passed the hard filters (52 distinct events after collapsing 50 duplicate markets of the same event), 0 reached the full analysis.
- Companies: 10 watched, 10 stories, unchanged since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 12 markets it looked at, and 3,083 hour-long windows in their price paths, the YES price moved a median of 0.5 points in an hour, and moved at least the 6 points it needs as a minimum edge in 76 of 3,083 (2.5%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 8 two-sided books and 61 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-27 20:54 UTC
- Previous completed run: 2026-12-27 20:14 UTC (39 minutes before this one)
- Open markets listed: 2088
- Markets passing the hard filters: 102
- Market feed health: ok (2088 of 2088 markets well formed)
- Duplicate markets of the same event: 50
- Markets screened without a model call: 0
- Markets that reached the full analysis: 0
- Model calls spent: 0 (ceiling 8)
- Markets that reached the model: 0 (ceiling 2)
- Suggestions: 0
- Model provider: not asked this run (unavailable at the last check)

Markets passing the filters, by category: Other 31, Geopolitics 9, Crypto 6, Economy & Fed 2, Sports 2, Companies & Earnings 1, Politics & Elections 1

No market was screened this run, so no gate fired.

The model provider was unavailable at the last check, so this run did not search for market news or ask it again: only the arithmetic scan and the company watch ran, and 12 markets were not screened. The next run asks the provider again.

## Result

Nothing to report: this run screened no market, because the model provider was unavailable at the last check. The arithmetic scan above is the part that ran.

## Companies and sectors

(unchanged since 2026-12-27 20:14 UTC, 39 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-27 20:14 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Fatal crash involving driver assistance technology leads to Tesla lawsuit \- WTRF](https://news.google.com/rss/articles/CBMiogFBVV95cUxNXzBBMUZtOVh0c25INGs0Z25kT0MxYkozd0lEYUhrYXpBSU9RVU1IRVplXzcyaHIxWEsxZC1sS1RxOFRVbHBMZ01lMnpFa2VwU3JSSmxJM3hnZzVVTFozalROOTEtSHZwUDV6MUkxVVVFT0gyN0R0TWxHZ2hEOW5PdERQdE5yRUhpTjFzVDM0bFBKTUczYV9ScHpzcGMxZzZaeEHSAacBQVVfeXFMTy0xUExqc1VqVTBDbEVubEh2X0NzbFVZTjRaWFhadjZUeDlkbWpkVlZtOUpFdkJkNHBHaFhFVEJUampzS2RNb2tRUmg3ZXc3SzNwc2VITHBmNE51YTJmUWN3b3pmeW1NN2lVWjBoMjdpUE5TT3JqMlVXUWNFSUU5WVNFRl9VMk9fbUhtUDdsaFQ1WmJzT0FFTWU2RUtnUnAxeU5EQVI0NEE?oc=5) - WTRF (2026\-12\-27); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [JPMorgan Increases Bet on World's Largest Bitcoin Treasury Firm by 50% \- Cryptonews\.net](https://news.google.com/rss/articles/CBMiWEFVX3lxTE1yenFmZHhXcG8zdk1hN1lJaXJBWndOeEVfcEtDRVdma0hpQU1BdGxIcnN4UmowWndtbW5ScEF6bERGcDJXeDljSHpid0k2eTNhRjhTZFVWdzc?oc=5) - Cryptonews\.net (2026\-12\-27); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet gives investors about $102 of indirect exposure to SpaceX and Anthropic per $1,000 invested, the author says\. \- Pluang](https://pluang.com/en/news-feed/paparan-alphabet-ke-spacex-dan-anthropic) - Pluang (2026\-12\-27); headline only
- **NEW** [I Own Alphabet Stock\. Do I Really Need to Buy SpaceX and Anthropic in 2027? \- The Globe and Mail](https://www.theglobeandmail.com/investing/markets/markets-news/motley/9447793/i-own-alphabet-stock-do-i-really-need-to-buy-spacex-and-anthropic-in-2027/) - The Globe and Mail (2026\-12\-27); headline only

**META** Meta
- **NEW** [Meta launches Muse Network to allow AI agents to work together on projects and plans \- BetaNews](https://betanews.com/article/meta-launches-muse-network-ai-agents-collaboration/) - BetaNews (2026\-12\-27); article read

### Retail and cloud

**AMZN** Amazon
- **NEW** [IRS Divorce Rule Carries Amazon Stock Taxes to Former Spouses \- cwibc\.co\.id](https://news.google.com/rss/articles/CBMiY0FVX3lxTFB6ZXlpRUhEQ0tJSXRQMi1vVUVROTB1cTJkTHZBdnB2U1Z1WDhkakVPY1NOT1BRWWpFeEVUN2NLZlNPSTRRTWU0Y0FVazBIWTg5a2ZiXzE5TWR4YVgydWZoaENvQQ?oc=5) - cwibc\.co\.id (2026\-12\-27); headline only
- **NEW** [Amazon Divorce Rule Leaves Retiree Facing 100000 Dollar Tax Bill \- Demokratis\.co\.id](https://news.google.com/rss/articles/CBMia0FVX3lxTE9XQXhPc3lyNVpOREh5OFBBWDdDOFNLbG9RNUZOenh4VkFJd2E4S0R1WkVVODNTaUktanFEZXJNelR4bThGY25yZlNJWDRxWTRsOUhINHk1U0V5QnVTRVlDRUZBSTJLS0wyaWNF?oc=5) - Demokratis\.co\.id (2026\-12\-27); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Nvidia stocks: Why January 2027 could be decisive for the AI giant and agriculture \- AgroLatam](https://www.agrolatam.com/usa/general-news/nvidia-stocks-why-january-2027-could-be-decisive-for-the-ai-giant-and-agriculture/) - AgroLatam (2026\-12\-27); headline only

### Software

**MSFT** Microsoft
- **NEW** [Jim Cramer: “The Domestic Users of Semiconductors Are the Winners\.” That’s Good News for Meta and Microsoft \- Yahoo Finance](https://news.google.com/rss/articles/CBMiowFBVV95cUxQdUowM29OUzZWemx2Wk1EQUtyMjdMWXVHMUs5dEE5SmxKamQ5ZC05c3hFM3JLQjBIcTRNRVg5ZG40MFlOTmllZnkzZURkSEUwTzJXWnNJS2tXeVJoQi1jNFp2WDdMT19VVU43YS1PQUhwc1E2bnFkU2dvVFhyMHB2dDdaSWFEU2dpOWdpNDlnOXV0Wm85SGNuNlczUEpHdmVqZ2pn?oc=5) - Yahoo Finance (2026\-12\-27); headline only

Company watch: 10 companies, 10 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 161 model calls and 2263 seconds over 69 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 147
- The model provider could not answer: 56
- Question date contradicts the resolution date: 13
- Model answer unusable: 8
- No article could be read: 2

Gates that have not fired yet: Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; No model key was configured; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-27 20:54 UTC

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
