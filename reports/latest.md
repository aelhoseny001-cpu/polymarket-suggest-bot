# Polymarket suggestions

Updated: 2026-12-30 08:07 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 71 multi-outcome sets.
- Markets: 2,079 open markets listed, 61 passed the hard filters (29 distinct events after collapsing 32 duplicate markets of the same event), 12 reached the full analysis.
- Companies: 10 watched companies, 20 stories, 17 new stories since the last check.
- Closest call: Will FC Barcelona win on 2027\-01\-02? (stopped because the model had no usable view).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 56.5 minutes over the last 23 intervals, and the delay is priced at 60 minutes, the cron's interval (the floor skips any pass within 360 minutes of the last one). Across 12 markets it looked at, and 3,063 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 37 of 3,063 (1.2%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 2.2 to 34.1 hours of it here, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 71 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-30 07:59 UTC
- Previous completed run: 2026-12-30 01:17 UTC (402 minutes before this one)
- Telegram: sent.
- Open markets listed: 2079
- Markets passing the hard filters: 61
- Market feed health: ok (2079 of 2079 markets well formed)
- Duplicate markets of the same event: 32
- Markets screened without a model call: 29
- Markets that reached the full analysis: 12
- Model calls spent: 58 (ceiling 560)
- Markets that reached the model: 12 (ceiling 110)
- Picks taken: 0
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 52/450, fallback-2 51/450, fallback-3 50/450, fallback-4 50/450, fallback-5 50/450

Markets passing the filters, by category: Geopolitics 11, Crypto 6, Sports 5, Other 4, Companies & Earnings 3 (Other 4 of 29, 14%)
Whole feed, by category: Other 848, Sports 468, Geopolitics 266, Crypto 187, Companies & Earnings 118, Politics & Elections 117, Economy & Fed 75 (Other 848 of 2079, 41%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 1
- News search failed: 0
- News already priced in: 15
- No article could be read: 0
- Model had no view: 8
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
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 4
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 0

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: refreshed bitcoin, ethereum, solana, xrp at 2026\-12\-30 07:59 UTC \(call 1 of 2 today\)\.
- Batch estimates: 731 of 731 markets came back with a number in 30 batches \(largest 25, 254s of model time, 0 unanswered, 0 ids not asked for\)\.

## Closest call this run

Will FC Barcelona win on 2027\-01\-02? (Sports) stopped here: model had no view. That is the furthest any market got this run.

## Markets that reached the high tier

1 market reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Mirra Andreeva win the 2027 Women's Australian Open?](https://polymarket.com/event/2027-womens-australian-open-winner) | NO | 81% | 81% | +0 | -0.9 | $0.00 | Edge too thin to size a stake |

## Result

Nothing worth taking today.

## Companies and sectors

Checked 2026-12-30 08:07 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: Tesla achieved a milestone with its Cybercab sale while federal regulators widened a door handle safety probe to 3\.7 million vehicles\. (from story 2, story 3)
- **NEW** [Tesla Stock At $384: Does Selling More Cars Pay You? \- Trefis](https://news.google.com/rss/articles/CBMirwFBVV95cUxOb1hvYVlOTDVzQkotamU1YjNxOEExbDhoS1dMNkRoVmVyQzRzU1hzTkdaUUE4OWJIR3lySlM3YkdaR2tnWUVlUEtyMXZyejFyOFozR1Y4Z2YyeGNnLW16c2xxRlpwODFaM01xNk13X1ozZER6OTVVRzNKSzBHaFlHN2RINEh5Rm5EVVNYbXBmQXJxRkw2Rl94eGt3VlhGVm45VUVORGxfeE0tY1Z2Zzg0?oc=5) - Trefis (2026\-12\-30); headline only
- **NEW** [Tesla \(TSLA\) Cybercab Sale Is a Milestone, Ex\-Ford CEO Says \- Gotrade](https://news.google.com/rss/articles/CBMilwFBVV95cUxQc0haby1DS0JfejRZZzh3ckppdlJxaFZaSEpsd1YyMDZJNzEzOTRrQzNfVTBSd2x0bFlBd0ZkNWhoMVFpMHlqTDRSaEUxUGJwVFdTSWdqQU83OTBkb0dkdWpTbGxWekExTVliNC1RQmRJX2VtODdZLXVTb2l0VVV2TmVraTNSTzlLNGpuZnlTODZjNzJ0dVQ0?oc=5) - Gotrade (2026\-12\-30); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- **NEW** [JPMorgan Chase hissesinde korunma talebi arttı \- Borsatek](https://news.google.com/rss/articles/CBMiakFVX3lxTE9EbTRsNW54Qk1YcTlFVWRpT29hNFVXcjlidUFLRHk4WDViWVdpQVBrcnp0UHBvSXV2bExYOGZiS0RGWTFQYlRNNTYxSVVhYzNPcndwRzVmYXJfOUU1QXBJb3d1cXAxTmxaWnc?oc=5) - Borsatek (2026\-12\-30); headline only
- [JPMorgan Chase \(JPM\) Down 0\.1%: GF Value $336\.09 vs $311\.19 \- GuruFocus](https://news.google.com/rss/articles/CBMikwFBVV95cUxNR2pVamNyOGtZR082U0NENWs3Y2Q4UVVZVjdBd1dZZmVVRlNtdUR1M3RZRWJJbFBCcmZYTXVRdUZ3VG5jYUZtM0d6VS1WRmVZU2RRekR2RW02TVN3TVczaENKeVFvRUJtNTlZQWY5dHNyeE1hcXh1dmYySnJYNEFaeTUxMV9nZ1RXNWd2SlpVY1pJNWs?oc=5) - GuruFocus (2026\-12\-30); headline only

### Consumer hardware

**AAPL** Apple
- What it means: Apple faces potential margin pressure from rising memory costs while maintaining a conservative approach to artificial intelligence spending compared to rivals\. (from story 1, story 2)
- **NEW** [Can Apple Sustain Its Gross Margin Expansion Amid Rising Memory Costs? \- The Globe and Mail](https://news.google.com/rss/articles/CBMi6wFBVV95cUxQbjB2UUQzR1B3V0JISHU5UEVYY1YyWkFMWjQzblJSbzdRRkEyVERQQ3hyaDZDcTZSQWlxbV8xdVIwb3VuYmJ3eGl5NGlFVUNIRXluSGdNc2MzQmpScThLb2g4aHdiV25wb29UREZUVnJJaTdWWFlaQ0R1cmRkUnMwcFlWWU1RVF8tU05LRm15N1pFYmFkSk1zWG1qSWZFRlExYmF4QVNWU2hiYlVlTmUtb2VyLVdmYnNnY1FHRzVNRjBQZDMwMGNhZWgxMFBQU09ZMHl5MzZqcF9KZWRidi1GRnhpakZiUS1GTjl3?oc=5) - The Globe and Mail (2026\-12\-30); headline only
- **NEW** [Apple Spends Far Less on AI Than Rivals: Could This Be Its Biggest Advantage? \- Coinpaper](https://news.google.com/rss/articles/CBMipgFBVV95cUxPb1hBeFpJTEVzME9POW1IbHpLTFFYekdPNVpObkl3NHJ1UEVJeldoUWV5YWhGNTRHTDI0WFRBZmZ0ZWxFdFVBUzhSNkxKNWJ4NGxWbmpGWXNZNzc0bnVVekM5M0xjUVh1b0RzX1hVZkVWQ3IwY0tnRTVrdXhZY2Jwcy1ReHVwanBfSGFwcXN5UVhneFBWX09QVUpMTlBybGZRdWxCUVp3?oc=5) - Coinpaper (2026\-12\-30); headline only

### Energy

**XOM** Exxon Mobil
- What it means: nothing material (no story cited)
- **NEW** [John D\. Rockefeller Told a Priest to 'Buy Standard Oil' When the Supreme Court Broke Up His Company\. A Quarter of Exxon Mobil's Dividend Is Now More Than $4 Billion a Year\. Here's What 1,000 Shares Pay a 70\-Year\-Old \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMi0AJBVV95cUxPbGFFRU02bnVuY28zeWt6Y0dUMV9yeVFtTE5DdnUtUS1zZ3p6aXVqVTdPaTY2a013QVlsSmNZQUkxSExSLUNERWRYb0VEbGJPRHA1S2FLM0Jid3dWMUVwZjdWRkF4bEIwVnJsUnJlbE9BQU5rMjFWcmljVmJlWWZqYklSTHJrWXlrQzdRSUdIeEFVVnVsdEJid19UcVRXZlptUER3QmZRaEpUWUstQ0IzWVIwUnhRby1HaHdndXE1aDJ4c2tqTnp3ZERQQTNlWDFocFd2QXNFd0NoM2prQnlQTUNrX0UxbVVLTGR1Tm5SWEE3MGN5RGZiYUFZM1Z0VVdTNGZMb3RyT2NhTjBvcjFhT0RkdkEtV05BLUxLTmEwMWJYYnpSSnBiSHQtbjdVWVRYaHFGd0I4T05DN2VBSTkxM18zOWZ3QnlHelg0cl9qc2s?oc=5) - 24/7 Wall St\. (2026\-12\-30); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: nothing material (no story cited)
- [Eli Lilly and \(LLY\) Up 0\.3%: GF Value $1671\.27 vs $1350\.39 \- GuruFocus](https://news.google.com/rss/articles/CBMikgFBVV95cUxQU0JVcGZOaDZwSS1EU3A4Q2t4b0pwQVhfZmRwTFdmQVZ2ZEFZMlpiQlZiZFdvd0VGUFQ2YzMtbmEybEdjYjhrSGtOclpESURtWEtIYTJxTzZsa1M5MHctcmZjV1Z5cWZXSlJTS1ViS2V5YWZYSE1ZTHBoeFYxZy1ydVZrSjFlaFZGY1hrMk1yYmNzZw?oc=5) - GuruFocus (2026\-12\-30); headline only
- [What Are Eli Lilly Stock Holders Overlooking? \- Trefis](https://news.google.com/rss/articles/CBMipwFBVV95cUxNSTlmdTFVU1lMWnkxd25FSklkWmw5cF9kcmh5UVk0SFVJZU9mc3VqcW5hS09oSFdZMGpkWFYxVzhyNEthZXRYMThncGJtZmdtZUNiaU9NSWdYQjVMR3VvOTgxNE9pOUw4eWd4aWk4VHZvc28xM3lBUHltM2dNZmpLU3BpYkhIdjFEWUNZdVVubXI3UU16UFhrc2ZZMzhSaEE3b1dHY0xkOA?oc=5) - Trefis (2026\-12\-29); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: Alphabet shares slipped after hackers stole Gemini artificial intelligence source code from the company\. (from story 1)
- **NEW** [GOOGL: Alphabet Stock Sheds 1\.6% After Hacker Steals Gemini AI Code \- TradingView](https://news.google.com/rss/articles/CBMixgFBVV95cUxOSmpDNjN3TFJrUmJfVmpiVUtTWVRFWU1IT2NpUmJxNDI1TzZsUHh0WFBHeWpSei0zVnRlOTl4WkpVWUR1WEg3QzhnQ0w0aVk2dk5QeEZpUkotTUhhc1FuS290b0ZKejJfTVRhWk9qOUkzcW1SeUtVZ3plZ09ncWVPUmZTRmVsVzhEbV9RMjJEd3gwSl9UejhGZ0Z6SHhBWUNRUl8wcWs2RkdJVW45VW9nNjFaZ2hjWVVlOXozT1hTMXp1cVlQeGc?oc=5) - TradingView (2026\-12\-30); headline only
- **NEW** [Will Alphabet Reach a $5 Trillion Valuation in 2027? \- Yahoo Finance](https://news.google.com/rss/articles/CBMiogFBVV95cUxNWUIzSkdDaHNLbTZINnFEM085eUZkTi1rNWtKMC12VklweGlzZEZ5cnZfZTJpb2FReS13UGQyMnVzUW9qWUdaM2FRenY4ckNjTlRadUFIZThLdFg2Z1lMQmRDdnRqeUZ4bHZ1NlVsSEgyd3NXM1FkZzFIRWRrUy1fNk9JNHV4MGo2bFpMZGFFR1lua2NkMy1rVEVZQlFMbmJTYWc?oc=5) - Yahoo Finance (2026\-12\-30); headline only

**META** Meta
- What it means: Meta faces a German regulatory challenge over AI agent user consent terms and an apology from its AI chief\. (from story 1, story 2)
- **NEW** [Meta Muse terms challenged in Germany: What users should know \- Notebookcheck](https://www.notebookcheck.net/Meta-Muse-terms-challenged-in-Germany-What-users-should-know.1491864.0.html) - Notebookcheck (2026\-12\-30); article read
- **NEW** [Meta AI chief Alexandr Wang apologises over offensive remarks about humans \- The Statesman](https://www.thestatesman.com/world/meta-ai-chief-alexandr-wang-apologises-over-offensive-remarks-about-humans-1503680362.html) - The Statesman (2026\-12\-30); article read

### Retail and cloud

**AMZN** Amazon
- What it means: Heavy artificial intelligence spending has pushed Amazon past major telecom companies in US corporate debt rankings\. (from story 1)
- **NEW** [AMZN, VZ, T Lead US Companies’ Debt Ranking — AI Spending Pushes Amazon Past Telecom Giants \- Yahoo Finance](https://news.google.com/rss/articles/CBMiigFBVV95cUxQV05NblVEZndXX3pRcEtoaTBTU1k3OHFxS0YwUUJYbWF4WDRqMV93SENZWHRLQ19tcmhYeVJkSTVfUVR3V2xPU0dtWUQ0TlA3Qms1WFRlNFRGNGxnWVNadk5WTXg2UVRJNnVtTUlqMVpHTklGYnA0Y0hHRjdPbDFseUpnRmVabE8yc2c?oc=5) - Yahoo Finance (2026\-12\-30); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: Nvidia faces executive scandal scrutiny and growing market fears regarding a potential slowdown in artificial intelligence demand\. (from story 1, story 2)
- **NEW** [Nvidia \(NVDA\) CEO Huang's Affair Linked to Megaspeed Chip Deals \- GuruFocus](https://www.gurufocus.com/news/9275271/nvidia-nvda-ceo-huangs-affair-linked-to-megaspeed-chip-deals) - GuruFocus (2026\-12\-30); headline only
- **NEW** [Nvidia shares have plunged 40% since October\. Should I invest now? \- Yahoo Finance UK](https://uk.finance.yahoo.com/news/nvidia-shares-plunged-40-since-072100140.html) - Yahoo Finance UK (2026\-12\-30); article read

### Software

**MSFT** Microsoft
- What it means: Microsoft leaders express internal AI concerns, and its AI CEO advocates for an outright ban on self\-sustaining artificial intelligence agents\. (from story 1, story 2)
- **NEW** [Microsoft's Own Leaders Are Worried About AI\. Should Stock Investors Be? \- BeInCrypto](https://news.google.com/rss/articles/CBMib0FVX3lxTE95blhvT2M3QVkwZ2ZIdHR2aU5EWVpTbHlwNTN1R09wSlgtYmtMbk9SRTAxVUdKdXFEaWhlZW51M0JDdXVEaUZIc0NhNjRpVVZ3cTB0eFh6TTZDYllNYTJnR1NkZzBoekRfcTRCQVowTQ?oc=5) - BeInCrypto (2026\-12\-30); headline only
- **NEW** [Microsoft AI CEO calls for ‘outright ban’ on self\-sustaining AI agents \- TradingView](https://news.google.com/rss/articles/CBMizAFBVV95cUxPNHgwOEJBczJsam84S1hBcXpRV1ZKcXdQRXAwSExFVy1uQjhzS1JpNGpNeWNaalRsMGg3c2NXTzJfV0RWQmVBS29fak1LVGh5bnhZN2J6V3FMdXBCWGd2Vi05dG1FcDZYVXpMYXAtV3l4dlNTRHVSbkx0WjZ5YnZ4M3Z1NnhVWmFzYXllRzA1MmlUaVRhQTg2Unl3UUVaUmd2cGxvSFZFRWYwV2hPX2QzNzQ5c0ZSSnF0aTVwZy1iSmp5YU5rM1J0SG13dHU?oc=5) - TradingView (2026\-12\-30); headline only

Company watch: 10 companies, 20 stories, 17 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 650 model calls and 5291 seconds over 114 runs for 2 findings - 325.0 calls and 2645.7 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 22. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 123
- Model had no view: 41
- Edge too thin to size a stake: 29
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 8
- Edge too small after fees: 6
- No reason given for the market being wrong: 3
- Adversary defeated the thesis: 3
- No article could be read: 1
- No news found: 1
- Spread too wide: 1
- Picks made: 2

Not gates: the model provider could not answer 12. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The news search failed (rate limit or network); No order book; and 8 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-30 08:07 UTC

Picks made: 2
Resolved: 0
Still open: 2
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

Nothing has resolved yet, so there is no score. That is not
evidence either way. Come back after a few weeks.

### Paper stake: base size

0 resolved suggestions so far, which is too few to size the paper stake on. It stays at the base until 8 have resolved.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.

### The baseline

The price on the same kind of market: 0.8501 Brier over 1 resolved market the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-29  YES Next Russia-Ukraine senior diplomatic meeting by December 31
