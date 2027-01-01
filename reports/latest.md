# Polymarket suggestions

Updated: 2027-01-01 11:50 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 32 two-sided pairs and 82 multi-outcome sets.
- Markets: 2,084 open markets listed, 82 passed the hard filters (39 distinct events after collapsing 43 duplicate markets of the same event), 32 reached the full analysis.
- Companies: 10 watched companies, 18 stories, unchanged since the last check.
- Closest call: Congress passes Cuba War Powers Resolution by January 31, 2027? (stopped because the adversarial pass defeated the thesis).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 58.5 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 60 minutes. Across 12 markets it looked at, and 3,336 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 0 of 3,336 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 24.0 to 30.6 hours of it here, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 32 two-sided pairs and 82 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 11:38 UTC
- Previous completed run: 2027-01-01 10:54 UTC (43 minutes before this one)
- Telegram: sent.
- Open markets listed: 2084
- Markets passing the hard filters: 82
- Market feed health: ok (2084 of 2084 markets well formed)
- Duplicate markets of the same event: 43
- Markets selected for the deep analysis: 45
- Markets that reached the deep analysis: 32
- Resolution windows: 9 markets within 48 hours of resolution; 5 of them reached the deep analysis (6 were added to the pool to get there)
- Model calls spent: 136 (ceiling 890)
- Markets the deep stage analysed: 32 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 15 sides priced, 15 inside the 15-85 band, 6 at the 6-point gap, 6 at the 6-point edge, 1 recorded
- Distance from the price: the batch stage 18.8 points on average over 16 markets, the deep stage 7.5 over 16 markets of the 32 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 38 markets, 15.2 points on average; Geopolitics 17 markets, 23.1 points on average; Other 15 markets, 16.9 points on average; Crypto 10 markets, 18.1 points on average; Companies & Earnings 3 markets, 18.0 points on average
- Estimate stability since the last pass: batch 782 markets, median 5.0 points (worst 64.9); deep 6 markets, median 1.9 points (worst 25.7)
- Deep stage distance from the price: 13.6 points median over 16 markets with the price in the prompt; after the evidence audit 5.0 points, and 0% of them more than 25 points away. Measured on fallback, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- The audit moved the estimate much closer to the price than the model's own first number was: on this evidence the deep stage is ratifying the market rather than disagreeing with it, and a stage that ratifies the price cannot beat it.
- Estimate bias, batch stage: 570 rows, mean distance 21.9 points before the correction and 18.6 after, 85% clearing the 6-point bar before and 88% after; the fitted correction is estimate = 0.156 + 0.516 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 145 rows, mean distance 16.1 points before the correction and 13.9 after, 70% clearing the 6-point bar before and 77% after; the fitted correction is estimate = 0.022 + 0.776 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Arabic asked again on 21 markets: 21 came back with it, 0 did not
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 571 rows over 66 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 97ee57cd0535
- Model provider: fallback (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 170/450, fallback-2 170/450, fallback-3 170/450, fallback-4 168/450, fallback-5 162/450

Markets passing the filters, by category: Sports 14, Geopolitics 10, Other 8, Crypto 6, Companies & Earnings 1 (Other 8 of 39, 21%)
Whole feed, by category: Other 797, Sports 464, Geopolitics 223, Politics & Elections 204, Crypto 172, Companies & Earnings 154, Economy & Fed 70 (Other 797 of 2084, 38%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 1
- News search failed: 0
- News already priced in: 12
- Spread too wide: 0
- No order book: 0
- Order book could not be read: 0
- No article could be read: 0
- Model had no view: 15
- Model answer unusable: 0
- Model confidence too low: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 1
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- The three samples spread past the bar, so the pick was dropped: 2
- Two estimates disagreed: 0
- The two framings did not both clear the bar on the same side: 3
- Rules could not be read with confidence: 0
- No reason the market was wrong: 1
- Adversary defeated the thesis: 1
- Edge too small after fees: 9
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

Not gates: model provider could not answer 1. Those markets were not judged, so they are not filters.

44 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 9 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-31 12:45 UTC \(23 hours old\); no call made this run\.
- Batch estimates: 845 of 860 markets came back with a number in 35 batches \(largest 25, 291s of model time, 0 unanswered, 0 ids not asked for, 15 no view\)\.
- This pass ran 44 minutes after the last one, inside the 720\-minute floor, because 9 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 10 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.
- Left out of markets\-ar\.csv: 0xbe942473b2f7300cd456ccc94fe4876c3d12e69b4420ff25f16d8e625410b5e2 \- Houthis capture Taiz city by January 31, 2027? \- no Arabic for the question
- Left out of markets\-ar\.csv: 0x01e58c7b2813a627c95fd85e98412286cc000000000000000000000000000000 \- Congress passes Cuba War Powers Resolution by January 31, 2027? \- no Arabic for the question

## Closest call this run

Congress passes Cuba War Powers Resolution by January 31, 2027? (Geopolitics) stopped here: adversary defeated the thesis.

## Markets that reached the high tier

5 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Hull City AFC win on 2027\-01\-02?](https://polymarket.com/market/epl-sun-hul-2027-01-02-hul) | NO | 77% | 77% | +0 | -1.0 | +30% | Edge too small after fees |
| [Will Liverpool FC win on 2027\-01\-02?](https://polymarket.com/market/epl-liv-cov-2027-01-02-liv) | YES | 80% | 95% | +15 | +14.4 | +25% | Blind estimate with no dated reason |
| [Will Millwall FC vs\. Wolverhampton Wanderers FC end in a draw?](https://polymarket.com/market/elc-mil-wol-2027-01-01-draw) | YES | 29% | 31% | +2 | +0.7 | +245% | Edge too small after fees |
| [Will NEOM SC vs\. Al Ahli Saudi Club end in a draw?](https://polymarket.com/market/spl-neo-ahl-2027-01-01-draw) | YES | 26% | 30% | +4 | +2.8 | +285% | Edge too small after fees |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | YES | 56% | 61% | +5 | +3.5 | +79% | Edge too small after fees |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-01 09:57 UTC, 2 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2027-01-01 09:57 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla Cybercabs, Robotaxis Block Streets in Three Cities on New Year’s Eve \- eletric\-vehicles\.com](https://news.google.com/rss/articles/CBMirAFBVV95cUxQSEtaTDF4VDBHZ0ZpRHgyLWRVMTFTQXR1WDBhZGZ0b0E0VDRrNkFwVFdaM0U1NWZsdDdjT29RU0NQMVU4SmtCLTR1R2pQNjdsX1o1dW5faHNpRVh1NGE5OEpzWE1rSTFKUk0tSHVoNU9TbUxLbDY3dE45SmdLZ2k3aE5hbWw4S29PS3BIZUhTVWFVanR2czFZcDk2azNUNnRDRDJTYmQteGhsZnFZ?oc=5) - eletric\-vehicles\.com (2027\-01\-01); headline only
- [What Does Tesla \(TSLA\) Face From The 15 Year China Car Ban? \- Yahoo Finance](https://news.google.com/rss/articles/CBMikgFBVV95cUxQUVBCcVhaSlRuNnVPeDVXYnltVGJwZ3I5MENmWVcwWHhpR2twT2FVTUNleW5hZFRzZTJjeDdrWm5RNzRiLUUtdTNWTVZ4Y3dsUlFhT2ROYmlyYlBXSF9KQWd5SGhOYUUtdzQ5bXdxZ1dIS0dpelJLcE1XWDhHWG1BcmFzUXNhRWM0Y3dicXBiRk01UQ?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### Banks

**JPM** JPMorgan Chase
- [JPM vs\. BAC: Which Banking Giant is Likely to Outperform in 2027? \- The Globe and Mail](https://news.google.com/rss/articles/CBMi4gFBVV95cUxQOUtDaGg0U05vNjgtR2V3X25nNWhoOS1QY2lCYVFWbHlnbnZGd2duSUlyNmc4REdtUlBOdEh2alNoZHRHbmtNRzZEZ3o4MEJfa2ZzWmtDMW9rQkFzcllxdzRfa2ZDVlY4U21qNEl3RUpyWlhuazFRTkNTajZacDVCWUNORzUzdk91dU84aVZLRko2ZGFZNE0tLU1yMWF2VDlYdEd4MWNndkNXaXlSdHR1UjMwNDRvb1loVkkzTl9Md19MM1paMElabEw2RTJhc0gzQU9fb2w3MW1TSzBxWmlLVWFB?oc=5) - The Globe and Mail (2027\-01\-01); headline only
- [JP Morgan Chase & \(JPM\): JPMorgan notes tied to S&P 500 and Russell 2000, 5\-year term \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxNSXFWNzRuX3FwbGxUTXFnRzR1Z280Z1BkU1M1QmlUT1pzUnNxczhpamxjLWJfd1JmZE9LSkZETG1OVzRlR1MzbTZLR3Q3czU4d0dmOGJGVVVNYVRVZGVzNG1yck1xUkIzVXU4LUlxbkhKZW1LZTR6dnZJaEk1SXlRc1R3OFY2V2VmMHBZ?oc=5) - Quantisnow (2026\-12\-31); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple's \(NASDAQ: AAPL\) Record Memory Stockpile Echoes A 2018 Warning That Wiped Out Half Of Micron's \(NASDAQ: MU\) Value \- Foreign Policy Journal](https://news.google.com/rss/articles/CBMi8gFBVV95cUxOQnRodTV2SHhFQ2lOV0tzTk5PeHlxcXVzajFNOVp4SWlVVWlrbGVJMEVaRlRlYjUwNG9FT1hFeDNSYTBEbkNQOThiX2Z6REh5UmxsYTFkWkNET0p2UHJDZ2RoMFhfVWs0WF9ZY19XMGZ0YldOY1ExNHEyR0pTczB5N1daeGxYbGVJZjRwdWQzb2JiVXNKRl9LaE5CdGoxenUxenFyRkpLWjkyb0NOSUtmRXdwaEcxRE9SQkVOVHJHUXhTcmN6c2ZyekF0R25kWWxNcWRQUkJCOGE4aWwycVNseUFoV2VVUzFaNXJPR1NzXzRrZw?oc=5) - Foreign Policy Journal (2027\-01\-01); headline only
- **NEW** [Key facts: Apple raised prices for its latest iPhone Pro models by $100\. \- TradingView](https://news.google.com/rss/articles/CBMiywFBVV95cUxQdVVOMkgzdVhPZ05TemJDMDdIeWcwU19Td3Q5eldtQTNmRlhlZkc1XzdvUkg0S2NMbHQ2MkhYUHlGdktoazJxZHlKY0JaN3NmdW5pTmgxeDNieFBGRDFKX2Nmb1Y2cXFKVDZNaXdrQ2NQeUNqY1Z1MnJhZXRFb05WSEJyOGNPRFp4WF9veks1OV9zQkxQVEdSVmJ1aGhYdmkzY19tQ2RHbktSOUtEdHdpMm45U3BvQ19IclNuVlYzS09PYmhQMmtkX2RRbw?oc=5) - TradingView (2027\-01\-01); headline only

### Energy

**XOM** Exxon Mobil
- [Why the Market Dipped But Exxon Mobil Holdings \(XOM\) Gained Today \- Yahoo\! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOSTJZR3VGbHQ4ZDZlYXJsLUQyRVpPazZjSG41MEJ4RThIWGFMZ1p1bkxVZXozT0QyTUlNZDRPZXlyWkgwLURtWmtsZkMxeDkxVy1TM3V1VnlZMHY5SkI0bVk2SnNWX0EzMTJOU1JWSWhKRmVtZ0hjOUh3WVZUb2FFampiX0U?oc=5) - Yahoo\! Finance Canada (2026\-12\-31); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [Eli Lilly Stock Dividend Rises 15%; Abbott’s Rises 6% \- JournalArta](https://news.google.com/rss/articles/CBMirwFBVV95cUxPcFVkYUtTcUFzd1ZFam1UY015VGFCbU1XaDRfM1lzNlFDMHF0M2FvMGMtUTBTSHZfX1RTdm4yWUF5WS1URnhiVE5LcVd0VjllRFlFdzNqZTJPMFplV0JBVGNyLVFXY0FtREU2Q0FHWkxWUllrQ3RpY1dUblg1Y09rR0ZXbHRtZlRrUVZiVzJsZ3FzX1psdGQ3R3c3cWg4TmpCMlRHY2lMTDcyeHpHUElR?oc=5) - JournalArta (2027\-01\-01); headline only
- [Does Eli Lilly \(LLY\) New Obesity Savings Push Change The Growth Story? \- Yahoo Finance](https://news.google.com/rss/articles/CBMikAFBVV95cUxPVjVma0dtM3ZyTHlRaV9zamF0Y29hOTliMklPVTVCVmg0bFZhY1pxdGpVZXVfSGxZbmJ4M2s0VlBRN2pEMURRcFozQlY1TUw0TDFCYTYwV0hsX2V4RXZLdnBCZ0o3SmcwcnZxOFhUQ1BSc1dBeUI1YmtQRE8wTFJaLWpSRGJ3RXJTek1qaVZmNWE?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### Internet and advertising

**META** Meta
- **NEW** [Judge denies 25 former Meta workers reinstatement in AI layoff discrimination case \- Superpower Daily](https://superpowerdaily.com/posts/judge-denies-25-former-meta-workers-reinstatement-in-ai-layoff-discrimination-case) - Superpower Daily (2027\-01\-01); article read
- **NEW** [Meta to Pay Texas $150M to Close Cambridge Analytica Case \- AI Weekly](https://aiweekly.co/alerts/meta-to-pay-texas-150m-to-close-cambridge-analytica-case) - AI Weekly (2027\-01\-01); article read

### Retail and cloud

**AMZN** Amazon
- **NEW** [Key facts: Amazon gets Dan Niles's 2027 nod; Sethi favors Amazon; Woods sees no breakout \- TradingView](https://news.google.com/rss/articles/CBMi4AFBVV95cUxNSDZkcVpaMkh0WmhfQTg0RlhEU1dyV2NsYmZWMmltM3dSTGJVRmRoQm9vS3FOd29jbXhZLTNLNWpDdk5pb2c0b01nSGFNYTJuS3VzY3ctemw3MnRoZGxSZEp5emZpYlkzUWV2LXZGdDZqX1djMXdhMkJQOGpoTHF3ZHhlQVlvTkZwQk1ia0RYbVY4dzhITWczX09TSnE0TjVGNEdTelpyS1VmWVZLRk9MOVFxNkRaVEN2NUVYeE8tbVZ5VllQWXRvcmNkc1dSNVF2Qm1UZVRCcERhSk9Ud1BFVg?oc=5) - TradingView (2027\-01\-01); headline only
- **NEW** [\(AMZN\) Amazon Leo Satellite Rollout Falls Behind Schedule \- GuruFocus](https://news.google.com/rss/articles/CBMimgFBVV95cUxNdUphS0hMWU5tNlRXRlZtbExqazZIZHZoNV9HcURHM1JiUmFhczZRS2dOLVVidWZoeFN0UGZlQmRnQUFXR0tXQzhUemVHZ3U1bURiQTFaU3ZDckx4YXRkYWRxcUFhTHF6bkZ4LVJmM0ZfMFd0ckNlam9NWUR0U3MzQWFReTc1eEZZRUxRNFRzU2MxY01NOUV5Wm9R?oc=5) - GuruFocus (2027\-01\-01); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Thursday, December 31, 2026: Nvidia Stock Falls 27% in 2026 as Megaspeed Probe Lingers \- Buttondown](https://buttondown.com/pomegra/archive/daily-briefing-2026-12-31/) - Buttondown (2027\-01\-01); headline only
- **NEW** [How one trader tried to ride out the Nvidia storm \- The Business Times](https://news.google.com/rss/articles/CBMimAFBVV95cUxPWnQ1MzFsNEFSZy1iQXMtV3VtMnltY3RkRk9KMEdZd240SG1EOEVLcjBEcDJIdkNvdW9XakFaYUdjdTBHNWVuTGxuR1djUlNNQ0JqdUI3NDRXTW9DMUFUMWk5UDEtYUd2Q2JvbnNpVHJZZXBFb3ZIR3ZEVmN3QzEzMzZTOHFtQUVLWExQclB2cTQ2WmtqaUxiaw?oc=5) - The Business Times (2027\-01\-01); headline only

### Software

**MSFT** Microsoft
- [Microsoft AI CEO Mustafa Suleyman Shares 15 Predictions For AI In 2027 \- NDTV](https://news.google.com/rss/articles/CBMisAFBVV95cUxQZ2ZGVzlyQ0tvMHpmYU1yZmNzZFNvSndJSF80OGpGS2wzdTBFVnVvcUdCenRJOVU0Xzc5ODB4VElMbDd2d1ZvZmJKOTFEeU1JcXFIb3NFTFphUEJyS0VmUlY2MkhocGtkQnFqNFlIOFRmLTdmVE5zelFKSFZCOUVjT3VlR290U3U1d1ZBMVRzLV9QdGZ5R19OQ0ROZWRiTkZ4bFByWFNDa0xjUktLZ2hJdtIBuAFBVV95cUxPX09NdHBCNEVVaW9kVXhweEFra1c5R0t6cXJfbVhJb2I1Rnk4MU1oVWY4SkpkT2J5VHllWWRma3Q0UFppamVGdHpoSk5rZDJVQTh0NlhOaVBsSm9RMGJmSG5STV9TTlpab2tMSHpoSUZGZEw3ek8zN2h6Qkhya1FyYWM4SGVlSUhjTkxFOGVCenB0dllleEhnQktwS19rYXNQeWNKMVZWbklDUm5QQ0dmODl5bThUR2JG?oc=5) - NDTV (2027\-01\-01); headline only

Company watch: 10 companies, 18 stories, cached from the last check, 0 model calls.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | not scored | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 2330 model calls and 17445 seconds over 140 runs for 3 findings - 776.7 calls and 5815.0 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 91. Resolved since: 4.


- Book could not fill the stake: 1 resolved drop, no market price recorded, so no comparison.
- Adversary defeated the thesis: 1 resolved drop, no market price recorded, so no comparison.
- Edge too small after fees: 1 resolved drop, no market price recorded, so no comparison.
- No reason given for the market being wrong: 1 resolved drop, no market price recorded, so no comparison.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

34 entries: 33 open, 1 settled. Right 1 of 1 (100%), Brier 0.0225 against the price's 0.0992, no settled return recorded.
- 5 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 1/1 = 100%

By category: Geopolitics 1/1 = 100%

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 401
- Model had no view: 188
- The news search failed (rate limit or network): 99
- No reason given for the market being wrong: 35
- Edge too small after fees: 32
- Blind estimate with no dated reason: 23
- Adversary defeated the thesis: 14
- Too far from the market to recommend: 13
- No article could be read: 10
- Book could not fill the stake: 10
- The three samples spread more than 10 points: 10
- The two framings did not both clear the bar on the same side: 9
- Question date contradicts the resolution date: 8
- Spread too wide: 8
- No news found: 5
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 3.

Not gates: the model provider could not answer 26. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 11:50 UTC

Picks made: 2
Resolved: 0
Still open: 2
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

No suggestion has resolved yet, so there is no score. The measurement record above has scored 1 market; suggestions are what this section scores.
That is not evidence either way. Come back after a few weeks.

### The bot's own record: still running

0 resolved suggestions so far, which is too few to judge the record on. It is read from 8.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.

### The baseline

The price on the same kind of market: 0.1326 Brier over 7 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
