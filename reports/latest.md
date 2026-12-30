# Polymarket suggestions

Updated: 2026-12-30 01:00 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 61 multi-outcome sets.
- Markets: 2,072 open markets listed, 60 passed the hard filters (28 distinct events after collapsing 32 duplicate markets of the same event), 12 reached the full analysis.
- Companies: 10 watched companies, 16 stories, unchanged since the last check.
- Closest call: Next Grok Model \(4\.8\+\) released by January 15, 2027? (stopped because the edge was too small after fees).

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 60 minutes over the last 23 intervals (the bot runs at most once every 360 minutes on a 60-minute cron). Across 4 markets it looked at, and 1,112 hour-long windows in their price paths, the YES price moved a median of 0.5 points in an hour, and moved at least the 6 points it needs as a minimum edge in 17 of 1,112 (1.5%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 4

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 61 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-30 00:57 UTC
- Previous completed run: 2026-12-30 00:44 UTC (12 minutes before this one)
- Open markets listed: 2072
- Markets passing the hard filters: 60
- Market feed health: ok (2072 of 2072 markets well formed)
- Duplicate markets of the same event: 32
- Markets screened without a model call: 28
- Markets that reached the full analysis: 12
- Model calls spent: 57 (ceiling 560)
- Markets that reached the model: 12 (ceiling 110)
- Picks taken: 0
- Model provider: fallback-2 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 26/450, fallback-2 26/450, fallback-3 25/450, fallback-4 24/450, fallback-5 24/450

Markets passing the filters, by category: Geopolitics 12, Crypto 6, Sports 6, Other 3, Companies & Earnings 1 (Other 3 of 28, 11%)
Whole feed, by category: Sports 734, Other 661, Geopolitics 246, Crypto 172, Companies & Earnings 105, Politics & Elections 92, Economy & Fed 62 (Other 661 of 2072, 32%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 16
- No article could be read: 0
- Model had no view: 4
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 1
- Book could not fill the paper stake: 0
- Filling would slip past the limit: 0
- Edge too thin to size a stake: 7
- No bankroll left for this pick: 0

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-29 05:00 UTC \(20 hours old\); no call made this run\.
- Batch estimates: 697 of 697 markets came back with a number in 28 batches \(largest 25, 65s of model time, 0 unanswered, 0 ids not asked for\)\.

## Closest call this run

Next Grok Model \(4\.8\+\) released by January 15, 2027? (Companies & Earnings) stopped here: edge too small after fees. That is the furthest any market got this run.

## Markets that reached the high tier

3 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Stopped at |
| --- | --- | --- | --- | --- | --- |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/event/2027-mens-australian-open-winner) | no side | 56% | 48% | -8 | Edge too thin to size a stake |
| [Will Mirra Andreeva win the 2027 Women's Australian Open?](https://polymarket.com/event/2027-womens-australian-open-winner) | no side | 20% | 18% | -2 | Edge too thin to size a stake |
| [Will the price of Bitcoin be above $46,000 on January 1?](https://polymarket.com/event/bitcoin-above-on-january-1-2027) | no side | 83% | 83% | +0 | Edge too thin to size a stake |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2026-12-29 22:00 UTC, 3 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-29 22:00 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: nothing material (no story cited)
- **NEW** [Tesla Options Spot\-On: On December 29th, 789\.53K Contracts Were Traded, With 5\.03 Million Open Interest \- Moomoo](https://www.moomoo.com/news/post/1008779436/tesla-options-spot-on-on-december-29th-789-53k-contracts) - Moomoo (2026\-12\-29); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- [JP Morgan Chase & \(JPM\): Auto\-callable notes tied to lowest of S&P 500, Nasdaq\-100, AMZN \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOZU5UYUdNYk5QMklQVmlocTRlVGFnNUtfbUhrMjB2MjJtOEVQMnRhSTNGY25iOGpnc3pjbVJ5ZnFPRHhDRG92Z2FvTW1FZzZtTXM3TGlrLTdRbE1TUU1jYW1RUDdYbUtMa20xa2g1cFpEY2ZSUVk4SVNhSHo5MWpwUlBseWQwZ3V3MHNj?oc=5) - Quantisnow (2026\-12\-29); headline only
- **NEW** [JP Morgan Chase & \(JPM\): JPMorgan prices notes tied to a volatility\-targeted S&P 500 index \- Quantisnow](https://news.google.com/rss/articles/CBMiiAFBVV95cUxQQzhPbXdzZXJUbi1kMzVzTjJyUktaNjRwSUdrRE1qU0V6SU1kemZFaGtMejJZLV9QdXVFYjAyMFM1TjEyRjNVa2VOZUxPUldmaHNvellfSm9pOWhVZkp1dDBsc3Q0YzJ4UHVJQjB6a1JVYUdoUXFPbDI3NXpLZmp2c0Z1Qmp2QU9C?oc=5) - Quantisnow (2026\-12\-29); headline only

### Consumer hardware

**AAPL** Apple
- What it means: nothing material (no story cited)
- **NEW** [Dow Jones Tech Titan Apple Stock, Elon Musk\-Led SpaceX Approach New Buy Points \- Investor's Business Daily](https://news.google.com/rss/articles/CBMirwFBVV95cUxOR1Uwd3N6eHNER21UNzU0ME1PVExRSXMwd0IyUXZOWG5ac21haE5hRTJIcDcybkhWYV9HRi1OWkp5VnJzS0RwQkNrWXdwTE5ZNUc0eW5VWnhCY1pWeHNDMkRvcGtxUlFZM052UXhLSVdBbVhGVHBXUnFCY01IZThjTm9rSzkwcWRWUm9RZjQzbUVnZ3BQNS12VG5RbzhUSE1iMWJCZEQwZzhjZ2ppdDcw?oc=5) - Investor's Business Daily (2026\-12\-29); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: Eli Lilly raised its financial guidance, lifting its business outlook\. (from story 2)
- **NEW** [What Are Eli Lilly Stock Holders Overlooking? \- Trefis](https://news.google.com/rss/articles/CBMipwFBVV95cUxNSTlmdTFVU1lMWnkxd25FSklkWmw5cF9kcmh5UVk0SFVJZU9mc3VqcW5hS09oSFdZMGpkWFYxVzhyNEthZXRYMThncGJtZmdtZUNiaU9NSWdYQjVMR3VvOTgxNE9pOUw4eWd4aWk4VHZvc28xM3lBUHltM2dNZmpLU3BpYkhIdjFEWUNZdVVubXI3UU16UFhrc2ZZMzhSaEE3b1dHY0xkOA?oc=5) - Trefis (2026\-12\-29); headline only
- [Eli Lilly Stock Trades at $1,346 as Guidance Lifts Outlook \- JournalArta](https://news.google.com/rss/articles/CBMitwFBVV95cUxOeFd0ZTRoR05Pd2NLV3oteVNUajd0X2pjWlJ0VS1LUjJNT1RKRFlEUnE3MGZlTHkyWVM4Vm0wMGt5MTBBeUJ6ZmZ4WWF1U0ExbTQyREZVdHZCcE5HN0s4SFJDc2FkREFMaEpIN0lCUU1HU0dPbVlSWFVNdlFNdDZWLTZWZFYxSUFuREV1NTN1SmVpMktTSG5fcS00QmRIU2pRdW1HZGdiMjhoQUR2ckdFNXkzVG5nRTQ?oc=5) - JournalArta (2026\-12\-29); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: Alphabet faces congressional scrutiny regarding AI leadership and a security exploit affecting Gemini\. (from story 1)
- **NEW** [Evening digest: AI chiefs to face Congress, Gemini hack hits Alphabet shares \- Invezz](https://news.google.com/rss/articles/CBMiswFBVV95cUxOdGFfekJiOU9IakpQUEozdnEta1c5dkxFeTZNNjJ5ZjJEeElQb3JZMk1IOGN0MktHUjRwNUMyQ2JfTlhsbUl5anl6OG0yOFBXSWZqejdKc3VNR01SQ2ZEcHRWSjRpVU1WMlRJNlYtbE1HYV9qV01qOFRsX1M1N2lubzBZZVBNaG9QVkk5T2piX2h4TTF6YmJCazlwcEJScGRtTVJ5S1ZKQXl5NGRJOW5hTU5Gdw?oc=5) - Invezz (2026\-12\-29); headline only
- **NEW** [GOOGL: SEC Form 8\-K filed by Alphabet Inc\. \- Quantisnow](https://news.google.com/rss/articles/CBMigwFBVV95cUxPM01jYW1iemZiYy1vZy1NZ0dnVG5fMXVDMkdwQlBRM3Z3dDRjOTdTNVJMQzB3THc1Yy0zekVVVWsza2MxRF9JWjFWNklkeFd4bHZJNEc0VHZkMnRRUHlvMzVYTHZmZjA0Y1ZqNVpsUnBua050TndKejlhTUtFalJjeW1nTQ?oc=5) - Quantisnow (2026\-12\-29); headline only

**META** Meta
- What it means: nothing material (no story cited)
- **NEW** [Meta, Oracle Layoffs Put Tech Jobs Under Pressure \- BW People](https://news.google.com/rss/articles/CBMikAFBVV95cUxORU9hTFVUdEV1NkFzaGhtSldRT2RRTDM2Rk9wcmxkRkZzVjNrZU8xRElzTHpEbXJDaXZUSGVudG50QTM2VnAwSXlybnpQb29IYmVvZnlUWHdvUGIzZ2FxTmx6aFp1RXdMS0JtdmZENUVRZmxqMDNMVWVjU0taVzllWEF6dkw4dlJrSy1EREwyV1Y?oc=5) - BW People (2026\-12\-29); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: Amazon introduced a discounted streaming tier with conditions and secured fixed\-price purchasing agreements with suppliers\. (from story 1, story 2)
- **NEW** [Amazon’s 69% streaming discount comes with a costly catch \- TheStreet](https://www.thestreet.com/entertainment/amazons-69-streaming-discount-comes-with-a-costly-catch) - TheStreet (2026\-12\-29); headline only
- **NEW** [Amazon \(AMZN\) Can Buy Into 7 Suppliers at Fixed Prices \- FourWeekMBA](https://news.google.com/rss/articles/CBMirAFBVV95cUxPelB5UnJsMld1YWpWT3VQQWZiNWJWcF9MUldWQ2NlNi1ZZ3RVNDl0RGw2cGVKbW5UcUNYb2hnbmhaRlljWmhJOWRiYlZEdmpPTFFuZkhkLUhmS0JDTGgyR1BLT0lsdWV2bnFET2VyUGMxZ2tWYlJROGc0Mkc1U0ctNTMtLVBic3RJSG9KMkhzQWQzNDRjVnNfRGhSaHdOR21haU15cEpUVWl0SWNr?oc=5) - FourWeekMBA (2026\-12\-29); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: Nvidia faces scrutiny over $118 billion in guarantees\. (from story 1)
- **NEW** [Michael Burry Warns on Nvidia as Its Guarantees Reach $118 Billion \- TradingView](https://news.google.com/rss/articles/CBMiwwFBVV95cUxQY0xnVlB1YlljOGRSOEhFOVgtSTZPSjhxNUpHekY5ZkdBdml4bFljVzNiZWdOMzlKS01hbGNhWHAyWTFMdzRBNFVteW5EQXR3TWs5M0xxckg3SUE1cTdIaTRsZFcxOU1JWlpBQTdMdUZ5YTdFeWVEb1UxSzc5dFRTMzQ0MmRhcWZjdEpZY0xfMGR1UnlBbUx3cUVrb1I3bGhGdElWSWR0MHllcnJpVEFhNFowNXBiRUUyT1NKZWFQQWRvakE?oc=5) - TradingView (2026\-12\-29); headline only
- **NEW** [Nvidia Stock Is Trading at Just 15 Times Earnings\. Why $5,000 Could Double by 2027 \- GuruFocus](https://news.google.com/rss/articles/CBMiugFBVV95cUxNRHRFV0FFOE44SjdldUhyWllvQ3FVRGludDNVdmlZLXo4Q2p0RDN5Rzdkb0Mzb0NGS0o5bUtzSnlvNUVVMXkwSlg0QWVnM1FsV2UyV2cwX2dWaURnYU5SNm5yN0VqZ3pLUGs3anZnMENhVFRkRkM3TDBxeG85Uk91MktFa1JWUUNDWTB5RDBEMEdkS3dwSlBtQnpfakxsb3F5Ylp0cXhZRXZ0RTNCR1lXb3FkaV95R0FxcWc?oc=5) - GuruFocus (2026\-12\-29); headline only

### Software

**MSFT** Microsoft
- What it means: Azure's revenue lead over Google Cloud narrowed to $2\.5 billion\. (from story 1)
- **NEW** [Microsoft Stock: Azure's Lead Over Google Cloud Shrinks to $2\.5 Billion \- TradingView](https://news.google.com/rss/articles/CBMiyAFBVV95cUxNZlVpNGp1UG5tMlhFbjEtWVVoNjhtc3VoMmV0czNKVWNscG1ScEw2ZUp0dGlrUS1CckpQOVE4RHZwN1RhV3dJaGNuSXkxVDV4Z3BPYTFMV2V1SlRveHFvZlpJQUZoSDRvbS1wemtXODc0bWVtZXZtazkxcDBzdnVfT1RsSWFrRWxBZldIMlJ4XzRIWFBuX0cyRHlnZHpZRUNCeXRGQjB1b0Jwc2NsaHZSR0VoWUtTbThQNFJIaFRiekFhQUFhVkdPZw?oc=5) - TradingView (2026\-12\-29); headline only
- **NEW** [How Deep Could Microsoft Stock’s Next Fall Go? \- Trefis](https://news.google.com/rss/articles/CBMiqgFBVV95cUxORmNmU3BhTng2bzNrZXhCNnhFTzJNUG8xQzAyT2Nqdng2cERRenAyTGVic2VqU0Qxc0ZUeWxzNmVJZHhjaFltZENoNFd5UzR5aHhhbGJGdVVDLU9pMnJxT2dCekJBT1M2b2JWWmRlelpaejhYSXRxUG5PSFNDMXQxSmFMVndyU3R6NEcwTXNRR09CNks5czc4ZFRJVmZvYlVsWWk3Y3dwUllaZw?oc=5) - Trefis (2026\-12\-29); headline only

Company watch: 10 companies, 16 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 522 model calls and 4533 seconds over 112 runs for 2 findings - 261.0 calls and 2266.3 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 21. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 100
- Model had no view: 27
- Edge too thin to size a stake: 15
- Book could not fill the stake: 10
- Question date contradicts the resolution date: 8
- Edge too small after fees: 6
- No reason given for the market being wrong: 3
- Adversary defeated the thesis: 2
- No article could be read: 1
- Picks made: 2

Not gates: the model provider could not answer 14. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The news search failed (rate limit or network); No order book; and 9 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-30 01:00 UTC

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
