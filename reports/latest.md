# Polymarket suggestions

Updated: 2026-12-31 06:24 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 82 multi-outcome sets.
- Markets: 2,099 open markets listed, 65 passed the hard filters (29 distinct events after collapsing 36 duplicate markets of the same event), 15 reached the full analysis.
- Companies: 10 watched companies, 19 stories, unchanged since the last check.
- Closest call: Houthis capture Taiz city by January 31, 2027? (stopped because no reason was given for the market being wrong).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 87.5 minutes over the last 23 intervals, and the delay is priced at 88 minutes, the 720-minute ceiling the record prices at (the floor skips any pass within 360 minutes of the last one). Across 12 markets it looked at, and 3,252 88-minute windows in their price paths, the YES price moved a median of 0.0 points in 88 minutes, and moved at least the 6 points it needs as a minimum edge in 0 of 3,252 (0.0%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 24.6 to 56.4 hours of it here, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 82 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-31 06:15 UTC
- Previous completed run: 2026-12-31 05:48 UTC (27 minutes before this one)
- Telegram: sent.
- Open markets listed: 2099
- Markets passing the hard filters: 65
- Market feed health: ok (2097 of 2099 markets well formed)
- Duplicate markets of the same event: 36
- Markets screened without a model call: 29
- Markets that reached the full analysis: 15
- Model calls spent: 62 (ceiling 560)
- Markets that reached the model: 15 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 4 sides priced, 4 inside the 15-85 band, 1 at the 6-point gap, 1 at the 6-point edge, 0 recorded
- Distance from the price: the batch stage 16.8 points on average, the deep stage 16.4, over 5 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 10 markets, 14.6 points on average; Geopolitics 8 markets, 22.6 points on average; Other 4 markets, 21.0 points on average; Companies & Earnings 2 markets, 13.0 points on average
- Estimate stability since the last pass: batch 654 markets, median 5.0 points (worst 80.0); deep 3 markets, median 0.0 points (worst 15.0)
- Files attached: markets-en.csv, markets-ar.csv
- Deep prompt fingerprint: f9000b4c819e
- Model provider: fallback-4 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 48/450, fallback-2 48/450, fallback-3 46/450, fallback-4 47/450, fallback-5 46/450

Markets passing the filters, by category: Sports 10, Geopolitics 6, Crypto 5, Other 5, Companies & Earnings 2, Politics & Elections 1 (Other 5 of 29, 17%)
Whole feed, by category: Other 759, Sports 458, Geopolitics 309, Crypto 220, Politics & Elections 147, Companies & Earnings 117, Economy & Fed 89 (Other 759 of 2099, 36%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 14
- No article could be read: 0
- Model had no view: 7
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 3
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 0
- Too far from the market to recommend: 1
- The reason says the market has already resolved: 0
- The estimate moved 25 points or more since the last pass: 0
- The seven repeats did not support the pick: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 1
- Adversary defeated the thesis: 0
- Edge too small after fees: 0
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 3
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 0

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-30 07:59 UTC \(22 hours old\); no call made this run\.
- Batch estimates: 720 of 720 markets came back with a number in 29 batches \(largest 25, 292s of model time, 0 unanswered, 0 ids not asked for\)\.
- The estimate prompts carried no price this run: the model was asked blind, and the price was compared to the answer in code afterwards\.
- 1 market where both readers agreed at least 15 points from the price\. Two readers who agree that far from the price are one model with one bias until the record says otherwise, not two confirmations\.
- Left out of markets\-ar\.csv: 0xbe942473b2f7300cd456ccc94fe4876c3d12e69b4420ff25f16d8e625410b5e2 \- Houthis capture Taiz city by January 31, 2027? \- no Arabic for the question, no Arabic for the reason
- Left out of markets\-ar\.csv: 0x01752d91a9077d8c863b648856e417a705000000000000000000000000000000 \- Military action against Crimean Bridge by January 31, 2027? \- no Arabic for the question

## Closest call this run

Houthis capture Taiz city by January 31, 2027? (Geopolitics) stopped here: no reason given for the market being wrong. That is the furthest any market got this run.

## Markets that reached the high tier

1 market reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will ACF Fiorentina win on 2027-01-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-fio) | YES | 27% | 30% | +3 | +2.0 | $0.14 | Edge too thin to size a stake |

## Held back: recorded, not recommended

1 market cleared every other gate and stopped here: the bot's own estimate sat more than 25 points from the price, or its reason said the market has already resolved. Each one is in the measurement record and is scored when it settles. None of them is a suggestion.

| Market | Side | Price | Bot | Distance | Held back because | The reason it gave |
| --- | --- | --- | --- | --- | --- | --- |
| [Military action against Crimean Bridge by January 31, 2027?](https://polymarket.com/market/military-action-against-crimean-bridge-by-january-31-2027) | NO | 32% | 65% | 33 points | Too far from the market to recommend | Source 1 indicates that work and planning regarding the Crimean Bridge extend into the broader goals for 2027 rather than guaranteeing an immediate strike withi |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2026-12-31 03:52 UTC, 3 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-31 03:52 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: nothing material (no story cited)
- **NEW** [Collapsed SpaceX Merger And AI Pivot Leave Tesla \(NASDAQ: TSLA\) Facing Worst Stock Year Since 2022 \- Foreign Policy Journal](https://news.google.com/rss/articles/CBMi3AFBVV95cUxQZ3RPbkRSb2pnZl85VGNpeld2WnZpZk1CMjI1LXp2Nl9jUkkwanRETERWa3U2cndzQ2JQaGxkVGJzYm9rMUVtMy1NN2R5ZEhHNGFFWmprUlQydVZocUpOd3dTM19RRlpTQVRMMnYtcmZBdXFvOHhoZGpvV051dVVZY3pBeF9lYjlSb1VoQW9OOWNxUEhHdFdPaC05RldCOWJ6cWJRNXhqamhXVGVEbHU4ZUZLMVJ6YURKcDUyN19tWUFBemtVMjN3WHlDMVh4NGtVLVpZa3B4Vk00YXJT?oc=5) - Foreign Policy Journal (2026\-12\-31); headline only
- **NEW** [Tesla Stock \(TSLA\) Rises 0\.9% to $387\.54 \(Dec 30\) \- Gotrade](https://news.google.com/rss/articles/CBMif0FVX3lxTE9SN1JFSEc3elBvQ2xqRWVpaTBybnRLQzcyc3VJTWxsME5XLVVRQXg2ekJJMkJIaXU0YzlmQ1c4MVpOTkc1Q3FjY1V5ckVxbWJiYzU1RXVGS1ZGWVkxUGl5WHFBYUlINTMzZmh4NElmVkFzcjhuS0VFenpHeWNpS28?oc=5) - Gotrade (2026\-12\-31); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- **NEW** [Stars' finance guru killed herself after losing bitter 'client\-poaching' feud with JPMorgan \- Daily Mail](https://news.google.com/rss/articles/CBMivgFBVV95cUxPQmNnR1FjUThrRlVmeC1ZV2NaVnphWWV0Z1o1U2xkNUQwQ3U0WjlpU2o2c3NlWXpRbFZBRnJ4U3h3ODZSRnRBMXUxWi0ya090cUNsSE9ueTExVm5tcHBCbHVxc1VrTlJCMzJmc1dOZ0VFN2ZNX1RCZEdsVUtVOGxsQS1TaEhaaWh6SXhLamo2MXhOVllmOTVQVXFBSlItV1BmVnVHUXFGMk50dG1QNFhUZ0dHNjEwSDdnalFJYkhR?oc=5) - Daily Mail (2026\-12\-30); headline only
- **NEW** [JPM: SEC Form FWP filed by JP Morgan Chase & Co\. \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxNT25zT1h4eUl2cUFVVVpRSkFSRkpVOTJfV1dlSldwbEFBeXFrMjZ1bDZvZktuc2EyYUdRLTBVbG4wa1IyZXdEVGNBRHQ2MmxfLTNRYjBkNTF4X2JCZnAwUnJ4NVM2U3hMVEs4TGhveUpaLTVWVUpNQVh5cHJ0MGxsTnZGQ3ktVUpvOV9B?oc=5) - Quantisnow (2026\-12\-30); headline only

### Consumer hardware

**AAPL** Apple
- What it means: nothing material (no story cited)
- **NEW** [US markets today: Nvidia, Apple to Meta \- How Magnificent Seven stocks reacted to Wall Street's latest sell\-off? \- Livemint](https://news.google.com/rss/articles/CBMihgJBVV95cUxQZ2s0Qkc1WUd3M3ZJTEhmTlh4YkhXZnJaSDJhdldURVAyNE5hUjZsRTMyRkFBRVcyZVdxMDVBaXNsVjBoSWJOVnRRZkNuSGljLVJaNGRjSTkzUHVtV0d1RVM4b2xSeWpscGYxOWdPMll2TjE4a0pqdEdZYUllMmJyS1dnZWc4aDVyRFllVGhXMGRJRmZaZGpDa3FPLVFmUzBsWURQUE16aW83a0dlV2JrdGt2TENfd283endBVG1GS1Fnb290b05UamUxS3VTbkJFZlVEQnNac3FmWTduLWsyU0dPb3hLcFpfQ2o0TC1Sa1NzWDB3TERKZnR0M0RZb1I2NGtWcW1B0gGLAkFVX3lxTE9qeUNEVGtPcGNoUFNPU2tkalJSTnZ1WEF5LVk4WG5oVHpZem5uUlZZaFZkNzhNNVI1M0ZtT0Y0QlhMSEN2NFdkNTFfVkN0UjdCZzVaM0ZwbG4yckVTZGk0bmlUWTM3NXQ1eXp1Y2RSTDBWM185SmJGQ3lqRWxGcDFrM0lJSXdsRFlpNkpXVHhzNE9ib2lScnc1N1BxbTBRcDgwR1Z4ZFpibWRuRjRaUmxnNkdTVWJQazRBaHZlMV9ldjZxclM5Yi0wQk1vRlRBc0d2bkZOX2FKcEJGMTYxdVdrRzc4UE1BMzUzWnY0bDJSMkstc0ZYMHBnMHFrckpxTC1jX0pqbDVpd2xPWQ?oc=5) - Livemint (2026\-12\-31); headline only
- **NEW** [Apple \(AAPL\) SVP Jennifer Newstead Sells 2,480 Shares \- GuruFocus](https://news.google.com/rss/articles/CBMikwFBVV95cUxOV0phRXM3b2U2NmZMdVplRlU3MG90c053dDdKQjlpajRJY2thcFludm05bDV6MExpX2FhTk1oTDhMcWtPSTlUdDJMeXN3eUVfVEVmdkZOWDZKc3ZPYzRSSWNIcnJhX1l2eUVhdFRSb1hwLVlJOWdhU3RGN1dDVHc0RW9PX2hYSUJURlFKSmpnNEVwUjg?oc=5) - GuruFocus (2026\-12\-31); headline only

### Energy

**XOM** Exxon Mobil
- What it means: Hedge funds show interest in Guyana and Permian growth, contrasting with historical comparisons in Venezuela\. (from story 2)
- **NEW** [Chevron Stayed in Venezuela When Exxon Walked Away\. History Shows How That Strategy Plays Out\. \- The Globe and Mail](https://news.google.com/rss/articles/CBMihgJBVV95cUxPcE1seFlJWEVMTmdCdXF4UHhhLUNVSVJVVGU5M2oxLUJXeEJSeGZGZlBpRkxHdjRtNmJmLUJRT2VZdzBpb0VYNkNCZlRXVzFMWlpOa3NnWDZ5U0RoWFppenA1MDREVlJMaFViMVNpSEJKekwtZnVCc1lvNnhqWDEzeDNJekc2aDZfU1VpbnIxMjV1U2c0MVNPV29xWlQ4QnhnMVpnYTlveHJzQnhaY0J5SHk4YjM0Tlk0WGwwMGZKLVFiUEVYRkNVQUs3LVpVVmRRcmZJWmtIR1g4V0M3TXNKRkk0UHV4dHh6eUpGVnFYd2lSbGVNdWhlbkUxWnd5SWhvU05CVHpB?oc=5) - The Globe and Mail (2026\-12\-30); headline only
- [Exxon Mobil’s \(XOM\) Guyana Expansion and Permian Growth Are Drawing Hedge Fund Interest \- Yahoo Finance](https://news.google.com/rss/articles/CBMikwFBVV95cUxOVDh4eDdZQmUyT2NXVFdmZlc1SVNoNm5tNWZtVUdnTkotdGk0NXpoRTBZM2U4M3VzRktDRDFIdXFSWWZwdXJUZ0JNVi15b3pWT1RDZVcyNFlQSmlJR1BCVnFnMEZmNjd3UF9GZXpGWFNxZUV6Z1hueEpTbVpjVFFCX2cyVTJtU2tib2NweG1JZF9OUms?oc=5) - Yahoo Finance (2026\-12\-30); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: nothing material (no story cited)
- **NEW** [Nvidia, Microsoft and Alphabet Just Got Major Vote of Confidence From Options Traders \- TradingView](https://news.google.com/rss/articles/CBMi3AFBVV95cUxQZG1fejlXUEdIaW1XZ2JLWkxubVBmZHFkMmlmWFBpYVBwMk5vYU5kZ0NFd3lhVlZlSGE4cXp5SU8xN0FCczRQSm5CR0g5ZEpVaDBfemNwd2prQmNwV1c1NndWa2FnMUZuWWZCVlJ1bXdYN1BEbDNjTnRBdlNzai13OWpycVVXOXh1NzM4NTU1TVpTYjFRRDJ5cXZ0dDhVVUZiU1dDdDN0akdKMC1HaW84cm91QUwzNTc4c1lxeUx6SmxOOVA2ZEdRXzJiQkV5c0ZUbmszdkZpc2hZaTJt?oc=5) - TradingView (2026\-12\-30); headline only
- **NEW** [Alphabet \(GOOGL\) Has $46 a Share in Signed Orders; 99% Cloud \- FourWeekMBA](https://news.google.com/rss/articles/CBMiiAFBVV95cUxQd29adUY3WmlQcVJFeG4tZnVPUU95eWo4cUFvMHVsVkduTjZMdnlqdkl5R3BpWXBDekYxUFpBLUl4MkJBUXlqWEFWLU5JTHpha1JNRm9YdWJ3M3lRaWpvUUVBbHFDbFVKVGp6ZGpfWFR5TGpObkRsUHIyenhyWEd3OW1VUldzSzJV?oc=5) - FourWeekMBA (2026\-12\-30); headline only

**META** Meta
- What it means: A court rejected tech companies' bid to block California's youth social media law, and leaked remarks surfaced from an AI chief\. (from story 2)
- **NEW** [Meta AI Chief's Leaked Remarks Clash with Pitch \- Briefs Finance](https://www.briefs.co/news/meta-s-ai-chief-s-leaked-comments-clash-with-company-pitch-o/) - Briefs Finance (2026\-12\-31); article read
- **NEW** [Judge rejects Google, Meta, TikTok bid to block California youth social media law \- Reuters](https://www.reuters.com/world/judge-rejects-google-meta-tiktok-bid-block-california-youth-social-media-law-2026-12-30/) - Reuters (2026\-12\-31); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: nothing material (no story cited)
- **NEW** [Why Is Amazon Stock Down? AMZN Falls 0\.8% to $271\.84 \(Dec 30\) \- Gotrade](https://news.google.com/rss/articles/CBMigAFBVV95cUxQMHNpOUt4a1pCMWE5Y0JveXVralpodzZILV9WYjYxSHhXQ1ZTSmdLMlNVUzIxQVN1N3Q0WF91T1RaczI3enNady1TZU4xMkx3d3A2eDdZa3B0OHUyS0lBX3c3UGlISDNsOWNwWjRYSjVoQTlPRW1ZdGMzb055UHlBQw?oc=5) - Gotrade (2026\-12\-31); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: An employee is accused in a lawsuit of taking bribes to allow advanced AI chip smuggling into China\. (from story 1)
- **NEW** [Nvidia Employee Allegedly Paid to Overlook Chip Smuggling to China: Report \- Open Magazine](https://openthemagazine.com/world/nvidia-employee-allegedly-paid-to-overlook-chip-smuggling-to-china-report) - Open Magazine (2026\-12\-31); article read
- **NEW** [Is Nvidia the Best "Magnificent Seven" Stock to Buy Heading Into 2027? \- The Globe and Mail](https://www.theglobeandmail.com/investing/markets/stocks/NVDA-Q/pressreleases/9487749/is-nvidia-the-best-magnificent-seven-stock-to-buy-heading-into-2027/) - The Globe and Mail (2026\-12\-31); headline only

### Software

**MSFT** Microsoft
- What it means: nothing material (no story cited)
- **NEW** [Why Is Microsoft Stock Up? MSFT Rises 0\.1% to $462\.17 \(Dec 30\) \- Gotrade](https://news.google.com/rss/articles/CBMihAFBVV95cUxQUERuM2xSTFZ0QWY0Tk53ZWpJNDhlcW5LS1N1UTVPbjJIdm4tVU9ORGRaeHpPR3FiUDU5WE44Z2lmempVQkx6bXdXOWVjSm5aVnZnUWczVlR0UlhGTUlPRzVscHpPc2tvUW80V2ZYRGNEbExCZjNSOG9DRlRPWHk4RncwUmU?oc=5) - Gotrade (2026\-12\-31); headline only
- **NEW** [What Is Microsoft \(MSFT\) Signaling With Mustafa Suleyman’s 15 AI Predictions? \- Yahoo Finance](https://news.google.com/rss/articles/CBMiqAFBVV95cUxNbE1IbXdzdmQwUXFUVE9aMGFiTW9ka2JKdTlMTWliUmFqc0hYUDc4UUE2RHFoOEpMUnp0R0xSM2ItTnN1NndScmZMUU5WTlhvYTlvWlp1YkU5YzM5aFVCTE05d3E2V3VfTVVIZmpOODVtYTRaMV93U1NraGFhTVRYc2U4T0k5aDRMaF9RR3ltUmhYMjJsVnM2eEdFMmNDT2ZUM2xuWFphMkk?oc=5) - Yahoo Finance (2026\-12\-31); headline only

Company watch: 10 companies, 19 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 996 model calls and 7846 seconds over 120 runs for 3 findings - 332.0 calls and 2615.2 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 39. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded at $5 a market whether or not his bankroll could size it. This is how the edge gets measured before anything can be placed, and none of it is a suggestion: his message and the page read the picks only.

7 entries: 7 open, 0 settled.
- 2 markets where the bot changed sides since it was recorded. Each is still one measurement, and the entry keeps the side and probability it held before.
Of those entries, 1 could have been placed at the $20 bankroll (1 still open); the rest are measurement only.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 204
- Model had no view: 81
- Edge too thin to size a stake: 39
- No reason given for the market being wrong: 16
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 8
- Adversary defeated the thesis: 7
- Edge too small after fees: 6
- Stake below the market's minimum order: 5
- Blind estimate with no dated reason: 3
- No article could be read: 1
- No news found: 1
- Spread too wide: 1
- Too far from the market to recommend: 1
- Picks made: 3

Not gates: the model provider could not answer 10. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; The news search failed (rate limit or network); and 10 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-31 06:24 UTC

Picks made: 3
Resolved: 0
Still open: 3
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
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15,
