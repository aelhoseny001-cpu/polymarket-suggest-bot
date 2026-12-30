# Polymarket suggestions

Updated: 2026-12-30 01:17 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 60 multi-outcome sets.
- Markets: 2,080 open markets listed, 55 passed the hard filters (29 distinct events after collapsing 26 duplicate markets of the same event), 17 reached the full analysis.
- Companies: 10 watched companies, 17 stories, 14 new stories since the last check.
- Closest call: Military action against Crimean Bridge by January 31, 2027? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 60 minutes over the last 23 intervals (the bot runs at most once every 360 minutes on a 60-minute cron). Across 11 markets it looked at, and 3,056 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 218 of 3,056 (7.1%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 11

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 60 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-30 01:12 UTC
- Previous completed run: 2026-12-30 00:57 UTC (14 minutes before this one)
- Open markets listed: 2080
- Markets passing the hard filters: 55
- Market feed health: ok (2080 of 2080 markets well formed)
- Duplicate markets of the same event: 26
- Markets screened without a model call: 29
- Markets that reached the full analysis: 17
- Model calls spent: 70 (ceiling 560)
- Markets that reached the model: 17 (ceiling 110)
- Picks taken: 0
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 40/450, fallback-2 40/450, fallback-3 39/450, fallback-4 38/450, fallback-5 38/450

Markets passing the filters, by category: Geopolitics 12, Crypto 6, Sports 5, Other 3, Companies & Earnings 3 (Other 3 of 29, 10%)
Whole feed, by category: Sports 753, Other 654, Geopolitics 244, Crypto 173, Companies & Earnings 102, Politics & Elections 91, Economy & Fed 63 (Other 654 of 2080, 31%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 12
- No article could be read: 0
- Model had no view: 6
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 1
- Edge too small after fees: 0
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 10
- No bankroll left for this pick: 0
- Stake below the market's minimum order: 0

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-29 05:00 UTC \(20 hours old\); no call made this run\.
- Batch estimates: 628 of 628 markets came back with a number in 26 batches \(largest 25, 60s of model time, 0 unanswered, 0 ids not asked for\)\.

## Closest call this run

Military action against Crimean Bridge by January 31, 2027? (Geopolitics) stopped here: adversary defeated the thesis. That is the furthest any market got this run.

## Markets that reached the high tier

2 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | Kelly | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Magnus Carlsen win the 2026 FIDE World Blitz Open Championship?](https://polymarket.com/event/2026-fide-world-blitz-championship-winner) | no side | 46% | 39% | -6 | - | - | Edge too thin to size a stake |
| [Will San Francisco 49ers win the 2027 NFL NFC Championship?](https://polymarket.com/event/pro-football-2027-nfc-champion) | no side | 46% | 35% | -12 | - | - | Edge too thin to size a stake |

## Result

Nothing worth taking today.

## Companies and sectors

Checked 2026-12-30 01:16 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: nothing material (no story cited)
- **NEW** [TSLA: Whitney Tilson Turns Bullish on Tesla After Cybercab \- GuruFocus](https://www.gurufocus.com/news/9274854/tsla-whitney-tilson-turns-bullish-on-tesla-after-cybercab) - GuruFocus (2026\-12\-30); headline only
- **NEW** [Tesla Stock Forecast 2027: What Would It Take for TSLA to Reach $500? \- Coinpaper](https://news.google.com/rss/articles/CBMimgFBVV95cUxQbzUzNGktNzA2V09tRHd5Z3ZPM1otVDNRamM1X0RFLW9SWkVWR2dBTXFtOHFBTFFxaWFUZjZ5eVRja3NLVGFyd0NCYVl4ajRuUW9pakM5WWZMdTRhTzctN3pmLU9IdGYyUEE1dXA3V0FjYjJlMHNjTkpmclc0TTJTRV9DaFgzbE5vLXVybTRqNnlOOThEbUExN3dB?oc=5) - Coinpaper (2026\-12\-30); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- **NEW** [JPMorgan Chase \(JPM\) Down 0\.1%: GF Value $336\.09 vs $311\.19 \- GuruFocus](https://news.google.com/rss/articles/CBMikwFBVV95cUxNR2pVamNyOGtZR082U0NENWs3Y2Q4UVVZVjdBd1dZZmVVRlNtdUR1M3RZRWJJbFBCcmZYTXVRdUZ3VG5jYUZtM0d6VS1WRmVZU2RRekR2RW02TVN3TVczaENKeVFvRUJtNTlZQWY5dHNyeE1hcXh1dmYySnJYNEFaeTUxMV9nZ1RXNWd2SlpVY1pJNWs?oc=5) - GuruFocus (2026\-12\-30); headline only
- [JP Morgan Chase & \(JPM\): Auto\-callable notes tied to lowest of S&P 500, Nasdaq\-100, AMZN \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOZU5UYUdNYk5QMklQVmlocTRlVGFnNUtfbUhrMjB2MjJtOEVQMnRhSTNGY25iOGpnc3pjbVJ5ZnFPRHhDRG92Z2FvTW1FZzZtTXM3TGlrLTdRbE1TUU1jYW1RUDdYbUtMa20xa2g1cFpEY2ZSUVk4SVNhSHo5MWpwUlBseWQwZ3V3MHNj?oc=5) - Quantisnow (2026\-12\-29); headline only

### Consumer hardware

**AAPL** Apple
- What it means: Apple rolled out age confirmation for new accounts in California to comply with regulations\. (from story 2)
- **NEW** [Apple \(AAPL\) Down 0\.1%: GF Value $302\.79 vs $343\.40 \- GuruFocus](https://news.google.com/rss/articles/CBMiiAFBVV95cUxQdEZmTTlSNkhZSWhJR0lleGR0TVNnMjBFSU1qVDZ6VF9kRmN3bThSRzN1ZE53NloxOEhuaFNNUjBvYU9tdGMzanFNWkJlcm1FaXhtTHNBa3p5YkVKYUt0c29mT0Q0LXFJSUhkdkhKeGFKWFlueFdVSEJpc25RUm10X0lrNFVpb29y?oc=5) - GuruFocus (2026\-12\-30); headline only
- **NEW** [Apple rolls out age confirmation for new Apple Accounts in California \- 9to5Mac](https://news.google.com/rss/articles/CBMifEFVX3lxTE5rRG1PM0djaS1YclBELVo1RjBXdk9KWHVTTDFWcXFkZGRrUHA1UXBEdUJDZk96cl8xdDBJdTBZWXFxU1hCbElsU2tsQlFKR2xBMi1rbUZXVWhfWF9sNXktaExNSlRBTHJNd1N4WFpYbjFLQUthQ3Znb1cxeXQ?oc=5) - 9to5Mac (2026\-12\-30); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: nothing material (no story cited)
- **NEW** [Eli Lilly and \(LLY\) Up 0\.3%: GF Value $1671\.27 vs $1350\.39 \- GuruFocus](https://news.google.com/rss/articles/CBMikgFBVV95cUxQU0JVcGZOaDZwSS1EU3A4Q2t4b0pwQVhfZmRwTFdmQVZ2ZEFZMlpiQlZiZFdvd0VGUFQ2YzMtbmEybEdjYjhrSGtOclpESURtWEtIYTJxTzZsa1M5MHctcmZjV1Z5cWZXSlJTS1ViS2V5YWZYSE1ZTHBoeFYxZy1ydVZrSjFlaFZGY1hrMk1yYmNzZw?oc=5) - GuruFocus (2026\-12\-30); headline only
- [What Are Eli Lilly Stock Holders Overlooking? \- Trefis](https://news.google.com/rss/articles/CBMipwFBVV95cUxNSTlmdTFVU1lMWnkxd25FSklkWmw5cF9kcmh5UVk0SFVJZU9mc3VqcW5hS09oSFdZMGpkWFYxVzhyNEthZXRYMThncGJtZmdtZUNiaU9NSWdYQjVMR3VvOTgxNE9pOUw4eWd4aWk4VHZvc28xM3lBUHltM2dNZmpLU3BpYkhIdjFEWUNZdVVubXI3UU16UFhrc2ZZMzhSaEE3b1dHY0xkOA?oc=5) - Trefis (2026\-12\-29); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: Alphabet shares slipped following news of a Gemini hack impacting cybersecurity sentiment\. (from story 1)
- **NEW** [Why did Alphabet stock fall after the Gemini hack? Shares slid 1\.6% as cybersecurity stocks rose \- Nacionale](https://news.google.com/rss/articles/CBMiwgFBVV95cUxOZFV6blJHZG45N1FfN1lxbzViX3hWOGRrc2VKbE43UFhsV1h2YWVWUnZ1UklwYlpWbGF4bDVFUWdlTUVzcDF5aF9SSlZqcjViTmZuSnRMdEljZU5CRFA3MkdMUzE2cFVPbi03TGJGVGJjZ2cxYVU5VVlnaXR5eVpMZTJCMThQRkVGekRTLTdWY2Nld1hXWVVVVi1BV3kwaGFQLXhBTi1QOW44QzIyVzNtM3NuVnE5MGNKaHpaNGR1Q0VaUQ?oc=5) - Nacionale (2026\-12\-30); headline only
- **NEW** [Alphabet \(GOOGL\) Down 1\.6% but Still Overvalued \- GuruFocus](https://news.google.com/rss/articles/CBMiigFBVV95cUxOYzdjMlk4d3BWNUk5dGNRdy1EOFZBemVsWWZVd0xVQ1pMMXFQcVBnSUJJemRqbXloSlBjOTBXQzBCSjV3N2YyNk5zang2QVBlbHdvYXpvdTBQR3RCbm5DVmVMSXVoUDNtMmEtWTZRWmtxWHEwbWpjVGQ5MDQyZkpPNy1TRV9RTDRTWUE?oc=5) - GuruFocus (2026\-12\-30); headline only

**META** Meta
- What it means: Meta's chief AI officer apologized for offensive remarks made about humans at a retreat\. (from story 1)
- **NEW** [Meta AI Chief Apologizes for Calling Humans ‘R\-tards’ and ‘Stupid’ at Tech Retreat \- TheWrap](https://www.thewrap.com/industry-news/tech/meta-ai-chief-alexandr-wang-apologizes-for-calling-humans-slur-stupid-at-tech-retreat/) - TheWrap (2026\-12\-30); article read
- **NEW** [Dow Jones Futures: S&P 500 Tests Key Support; SpaceX, Amazon, Meta Near Buy Points \- Investor's Business Daily](https://news.google.com/rss/articles/CBMisgFBVV95cUxQdnVGWWdoZ3VDRDY0S2tEU1pqeW56QjNUN1hmQl9USjBDdGN2S19zWnZ0Nkk5YWRzUXQxbEwzRTQ0X3Qtb3p2RUhlNlNYUmpkeHBYdTctRERTdEFiS1pZbFFKcUQ5ZE5pdHR3bi1PN0QzZGt5bDl5Sjl1MHE0U3RTeUJLd185SXVIdFk1SFpXZ282QzFhZnZjM3F0STRHYTh0ZmhseGhaVVdoWGZHTEx5UW5n?oc=5) - Investor's Business Daily (2026\-12\-30); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: nothing material (no story cited)
- **NEW** [Amazon\.com \(AMZN\) Falls 0\.0%, GF Value Says Overvalued \- GuruFocus](https://news.google.com/rss/articles/CBMikAFBVV95cUxOZUlWUFVwZGdCX2E4enQzUXcwWGZBNXRmTU1TY0c1TGdyMlJaM3AtNVFISEdiV0FORmlOQTM1Q25uN0ExWXBtYV83LWZ5RnpZbW9BV0lma1Z4TFFfLW80X3EtLUNTNktmak5SMGxsUkdRamNldUN3V0Z5TTNhODQ0SWliTllGWGZGcXIwWllZVDQ?oc=5) - GuruFocus (2026\-12\-30); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: Nvidia guidance suggests approximately $423\.7 billion in fiscal 2027 revenue\. (from story 1)
- **NEW** [Nvidia Stock Forecast 2027: Can NVDA Return to $250? \- Coinpaper](https://coinpaper.com/41553/nvidia-stock-forecast-2027-can-nvda-return-to-250) - Coinpaper (2026\-12\-30); article read

### Software

**MSFT** Microsoft
- What it means: Microsoft's Azure cloud lead over Google Cloud narrowed to $2\.5 billion\. (from story 2)
- **NEW** [Microsoft \(MSFT\) Down 0\.4%: GF Value $616\.25 vs $461\.84 \- GuruFocus](https://news.google.com/rss/articles/CBMijgFBVV95cUxPOW91VTRET21fOUhENXRIaTJuNHhQS2VVZ29QZnRzdUlCQmd4emdVYUdNTlBfNlVlS0lLT2hDc25KQm9kZFlBVGdLWU1FbWpOa1Y5cWtuTm9VSEhHR3RSWFhnQ09WbVhEM1NlNW9iUHJXYzBreGdtSjYwdUNEbnJETjZ6OG1TX2dvV0Z6TVN3?oc=5) - GuruFocus (2026\-12\-30); headline only
- [Microsoft Stock: Azure's Lead Over Google Cloud Shrinks to $2\.5 Billion \- TradingView](https://news.google.com/rss/articles/CBMiyAFBVV95cUxNZlVpNGp1UG5tMlhFbjEtWVVoNjhtc3VoMmV0czNKVWNscG1ScEw2ZUp0dGlrUS1CckpQOVE4RHZwN1RhV3dJaGNuSXkxVDV4Z3BPYTFMV2V1SlRveHFvZlpJQUZoSDRvbS1wemtXODc0bWVtZXZtazkxcDBzdnVfT1RsSWFrRWxBZldIMlJ4XzRIWFBuX0cyRHlnZHpZRUNCeXRGQjB1b0Jwc2NsaHZSR0VoWUtTbThQNFJIaFRiekFhQUFhVkdPZw?oc=5) - TradingView (2026\-12\-29); headline only

Company watch: 10 companies, 17 stories, 14 new since the last check, 1 model call.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 592 model calls and 4839 seconds over 113 runs for 2 findings - 296.0 calls and 2419.6 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 22. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 112
- Model had no view: 33
- Edge too thin to size a stake: 25
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 8
- Edge too small after fees: 6
- No reason given for the market being wrong: 3
- Adversary defeated the thesis: 3
- No article could be read: 1
- Picks made: 2

Not gates: the model provider could not answer 14. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The news search failed (rate limit or network); No order book; and 10 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-30 01:17 UTC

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
