# Polymarket suggestions

Updated: 2027-01-01 07:07 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 17 two-sided pairs and 82 multi-outcome sets.
- Markets: 2,096 open markets listed, 75 passed the hard filters (33 distinct events after collapsing 42 duplicate markets of the same event), 17 reached the full analysis.
- Companies: 10 watched companies, 21 stories, unchanged since the last check.
- Closest call: Will Arsenal FC win on 2027\-01\-02? (stopped because the edge was too small after fees).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 58.4 minutes over the last 23 intervals, but the floor skips any pass within 720 minutes of the last one, so the delay is priced at 720 minutes. Across 12 markets it looked at, and 1,752 720-minute windows in their price paths, the YES price moved a median of 0.0 points in 720 minutes, and moved at least the 6 points it needs as a minimum edge in 0 of 1,752 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 24.0 to 49.7 hours of it here, 3 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 17 two-sided pairs and 82 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-01 06:59 UTC
- Previous completed run: 2027-01-01 06:00 UTC (58 minutes before this one)
- Telegram: sent.
- Open markets listed: 2096
- Markets passing the hard filters: 75
- Market feed health: ok (2095 of 2096 markets well formed)
- Duplicate markets of the same event: 42
- Markets selected for the deep analysis: 33
- Markets that reached the deep analysis: 17
- Resolution windows: 9 markets within 48 hours of resolution; 0 of them reached the deep analysis
- Model calls spent: 74 (ceiling 890)
- Markets the deep stage analysed: 17 (ceiling 110)
- Picks taken: 0
- Measurement funnel: 9 sides priced, 9 inside the 15-85 band, 6 at the 6-point gap, 6 at the 6-point edge, 1 recorded
- Distance from the price: the batch stage 26.0 points on average, the deep stage 20.9, over 9 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 22 markets, 18.0 points on average; Geopolitics 16 markets, 27.2 points on average; Other 7 markets, 20.6 points on average; Crypto 6 markets, 23.8 points on average; Companies & Earnings 3 markets, 18.0 points on average
- Estimate stability since the last pass: batch 658 markets, median 5.0 points (worst 55.0); deep 6 markets, median 5.5 points (worst 12.0)
- Deep stage distance from the price: blind median 16.0 points over 9 markets; after the evidence audit 9.5 points. Measured on fallback-5, not the primary: the primary refused this pass, so this number is not comparable with one measured on it. The audit moved the estimate much closer to the price than the blind number was: on this evidence the deep stage is ratifying the market rather than disagreeing with it, and a stage that ratifies the price cannot beat it.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered, plus the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 431 rows over 53 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 2 markets, 3 rows.
- Too few to read: 2 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: a402621abe9c
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: fallback 86/450, fallback-2 86/450, fallback-3 86/450, fallback-4 85/450, fallback-5 85/450

Markets passing the filters, by category: Sports 12, Geopolitics 10, Crypto 5, Other 5, Companies & Earnings 1 (Other 5 of 33, 15%)
Whole feed, by category: Other 774, Sports 433, Geopolitics 290, Politics & Elections 209, Crypto 177, Companies & Earnings 142, Economy & Fed 71 (Other 774 of 2096, 37%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 16
- Spread too wide: 0
- No order book: 0
- Order book could not be read: 0
- No article could be read: 0
- Model had no view: 8
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 3
- Too far from the market to recommend: 1
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- The three samples spread past the bar, so the pick was dropped: 2
- Two estimates disagreed: 0
- The two framings did not both clear the bar on the same side: 1
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 3
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

The table counts every market the run judged. The file leaves out 5 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-31 12:45 UTC \(18 hours old\); no call made this run\.
- Batch estimates: 726 of 726 markets came back with a number in 30 batches \(largest 25, 262s of model time, 0 unanswered, 0 ids not asked for\)\.
- This pass ran 59 minutes after the last one, inside the 720\-minute floor, because 9 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- The estimate prompts carried no price this run: the model was asked blind, and the price was compared to the answer in code afterwards\.
- 3 markets where both readers agreed at least 15 points from the price\. Two readers who agree that far from the price are one model with one bias until the record says otherwise, not two confirmations\.

## Closest call this run

Will Arsenal FC win on 2027\-01\-02? (Sports) stopped here: edge too small after fees.

## Markets that reached the high tier

5 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Hull City AFC win on 2027\-01\-02?](https://polymarket.com/market/epl-sun-hul-2027-01-02-hul) | YES | 23% | 32% | +9 | +7.6 | +335% | The three samples spread more than 10 points |
| [Will Tottenham Hotspur FC win on 2027\-01\-03?](https://polymarket.com/market/epl-mac-tot-2027-01-03-tot) | YES | 20% | 22% | +2 | +1.2 | +400% | Edge too small after fees |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | NO | 45% | 78% | +33 | +31.8 | +122% | Too far from the market to recommend |
| [Will SS Lazio win on 2027\-01\-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-laz) | NO | 51% | 60% | +9 | +7.8 | +96% | The two framings did not both clear the bar on the same side |
| [US x Cuba effective ceasefire continues through January 15, 2027?](https://polymarket.com/market/us-x-cuba-effective-ceasefire-continues-through-january-15-2027) | NO | 35% | 95% | +60 | +60.0 | +186% | Blind estimate with no dated reason |

## Held back: recorded, not recommended

1 market cleared every other gate and stopped here: the bot's own estimate sat more than 25 points from the price, or its reason said the market has already resolved. Each one is in the measurement record and is scored when it settles. None of them is a suggestion.

| Market | Side | Price | Bot | Distance | Held back because | The reason it gave |
| --- | --- | --- | --- | --- | --- | --- |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | NO | 45% | 78% | 33 points | Too far from the market to recommend | The market overrates Alcaraz's dominance given his recent injury struggles in 2026 and strong performances by rivals like Zverev and Musetti\. |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-01 06:00 UTC, 66 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2027-01-01 06:00 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [What Does Tesla \(TSLA\) Face From The 15 Year China Car Ban? \- Yahoo Finance](https://finance.yahoo.com/economy/policy/articles/does-tesla-tsla-face-15-050859706.html) - Yahoo Finance (2027\-01\-01); article read, partial
- **NEW** [Tesla \(NASDAQ: TSLA\) Optimus V3 Finally Surfaces Nine Months Late, With Deliveries Still A Year Away \- Foreign Policy Journal](https://news.google.com/rss/articles/CBMi3gFBVV95cUxPaWpkbDRKaVo1U0p1NlNsdnBUMTZ4clhPR3E3azcyYzhLN2doTzh0YTBoUEJYUXR1ajdVMU5iS041TFN0NXJhUEFRaUt1R3BLQ2JQT0NMQ1RTUy1zazlBRDhiWkFkMmhCT2N6dnQ0VUVrY2hsczJWb0V3REhkbmY5NGI4NzBVYnJrN011dWtpbTk2OGdzem5aWGVIeTFBcDBFeS0yTkUtRkZEcy1mZEhsWW85WUNiWTVYaGVoWkticVUxWHJmTnZRTlF4V2hDSy0xNERaUnpyeXhOWHpWVnc?oc=5) - Foreign Policy Journal (2027\-01\-01); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [JPM vs\. BAC: Which Banking Giant is Likely to Outperform in 2027? \- The Globe and Mail](https://news.google.com/rss/articles/CBMi4gFBVV95cUxQOUtDaGg0U05vNjgtR2V3X25nNWhoOS1QY2lCYVFWbHlnbnZGd2duSUlyNmc4REdtUlBOdEh2alNoZHRHbmtNRzZEZ3o4MEJfa2ZzWmtDMW9rQkFzcllxdzRfa2ZDVlY4U21qNEl3RUpyWlhuazFRTkNTajZacDVCWUNORzUzdk91dU84aVZLRko2ZGFZNE0tLU1yMWF2VDlYdEd4MWNndkNXaXlSdHR1UjMwNDRvb1loVkkzTl9Md19MM1paMElabEw2RTJhc0gzQU9fb2w3MW1TSzBxWmlLVWFB?oc=5) - The Globe and Mail (2027\-01\-01); headline only
- **NEW** [JP Morgan Chase & \(JPM\): Structured note tied to S&P 500 with 75% barrier, due 2032 \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOUWpmUzBsVlJ3VlY4Z2gyRno3QVptRVA5eGlJQmNDQW1lZWN2QXBSTWJoLXpuU2M2OHpJaEE0Mkp5bmNXdVNKZzdGa0QzTmY1ZWdyN2F2X003SHpETFN2SDQxS1E3alk4WndkbmhTbEVoWGxZWmpUN0psMXJqdVZ0TUgxNGNFMWhQMW5Z?oc=5) - Quantisnow (2026\-12\-31); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Did Apple's stock split make shareholders richer for NASDAQ:AAPL by chanceuponatrade \- TradingView](https://www.tradingview.com/chart/AAPL/QpL4egP7-Did-Apple-s-stock-split-make-shareholders-richer/) - TradingView (2027\-01\-01); headline only
- [Apple \(AAPL\) Is Carrying A Record $14\.5 Billion Of Inventory \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxQQmxyTXZ6NWpGOF85NGdxUDRRUnJmd3I4dUk1NnRacHI1SnpRWHhOZWoyeTNrdElNMkVnY2s2RXRfTDF6YnFJaHhtbU1BbkhYTG8wNGx1U29LVjFxaU51ZjJiZ3Z4UHBQYXhhVE16dzE2LV9OdWtwb3hoSk9fM0gyb3RVOFNuajdvZkk0c1BURGYwckJmNjBEajRR?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### Energy

**XOM** Exxon Mobil
- [Why the Market Dipped But Exxon Mobil Holdings \(XOM\) Gained Today \- Yahoo\! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOSTJZR3VGbHQ4ZDZlYXJsLUQyRVpPazZjSG41MEJ4RThIWGFMZ1p1bkxVZXozT0QyTUlNZDRPZXlyWkgwLURtWmtsZkMxeDkxVy1TM3V1VnlZMHY5SkI0bVk2SnNWX0EzMTJOU1JWSWhKRmVtZ0hjOUh3WVZUb2FFampiX0U?oc=5) - Yahoo\! Finance Canada (2026\-12\-31); headline only

### Healthcare

**LLY** Eli Lilly
- **NEW** [Does Eli Lilly \(LLY\) New Obesity Savings Push Change The Growth Story? \- Yahoo Finance](https://news.google.com/rss/articles/CBMikAFBVV95cUxPVjVma0dtM3ZyTHlRaV9zamF0Y29hOTliMklPVTVCVmg0bFZhY1pxdGpVZXVfSGxZbmJ4M2s0VlBRN2pEMURRcFozQlY1TUw0TDFCYTYwV0hsX2V4RXZLdnBCZ0o3SmcwcnZxOFhUQ1BSc1dBeUI1YmtQRE8wTFJaLWpSRGJ3RXJTek1qaVZmNWE?oc=5) - Yahoo Finance (2027\-01\-01); headline only
- [Healthcare Stocks Slip As Eli Lilly Offers Zepbound Discount \- Finimize](https://news.google.com/rss/articles/CBMikwFBVV95cUxPdWhvWmN5OXlhM29XWjJuc2NldC1YcGJRM2RwdEo0NmRPNlg5ZnNuX2x4bDF4ZUotRmVrbGNIQjB4NFVLcTlhNzlQeEFyNlp4RURZNnpkcFlpVXJIQkU0Wm5IdW8wNzhMTW5LWVp6MWVYOGJOZ0pIdDBuRmVTWmN6Si1tc0VTSUxxM0dvcUJYUmNVYUU?oc=5) - Finimize (2026\-12\-31); headline only

### Internet and advertising

**GOOGL** Alphabet
- [An article says Amazon, Alphabet and Nvidia sha\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMikwFBVV95cUxNM2l6WnRPcXIyLWp4NXVhbnRRZld4WlBNRGpmSWM0NUVXWVc0WkttS053aERFTFhWMHdrMnczeTdEOXJ3WTR2VjN4TVFxc2xzZ1hzOUZRVWpQdU5XbTNyMFNONzBaZXV2SGFZUkdiOWhEdjBZQ3E3TnVtcy1MQU5qWnFLV0tvMlNfZ25kcnA5WmlGNWs?oc=5) - Pluang (2026\-12\-31); headline only
- [Alphabet Director Frances Arnold Proposes Selling 82 Shares \| GOOG SEC Filing \- Form 144 \- StockTitan](https://news.google.com/rss/articles/CBMikwFBVV95cUxPb1RrYVJfWVI2RjAxSW5SbXVkNGd1WkdZUzhaMzM4ZFNpVjNqemlwU1dFYWZUeEVWdXY0T29pNElPX1FfMkIwWlVwMXcyb2ZERlB4RFNSUDFGWC1GTlpSN2JqSkpBQzZscEEzaC1qdGxxYTg0NURBN3MybWVDNVc1YkhhbHdDYkRqcHJmWVlDdWNHaWs?oc=5) - StockTitan (2026\-12\-31); headline only

**META** Meta
- **NEW** [Why Google, Meta and TikTok Couldn’t Block California’s Social Media Law for Kids \- Law Commentary](https://www.lawcommentary.com/articles/california-social-media-law-under-16-google-meta-tiktok) - Law Commentary (2027\-01\-01); article read
- **NEW** [Why Meta AI glasses are banned in the Netherlands \| Explained \- The Hindu](https://news.google.com/rss/articles/CBMiwgFBVV95cUxOcmpTRm9tYV9Cek51ZkZyUEdnekpsZ2h1eGVrcjYtVXBab2FDa3o1T0RCbmRrc0xqNWMxU3JVRXQ2ZjlWZFhtcE0ycWt2dElNV1N6VXVkZFU0WEZDUUp0Rk9qVEQ5QjJ2cVZiNDhlRjYySmFLV2dieHZ6OUtMbHJjckNSeWdLWmsxbEJUMW9HU2ljMDhIWWtzTjE3b2c1Rmo4cmRaZXdqeGtOUGxiOG5JbkRnVUZSdG52R2FNSzFrQV9jQdIByAFBVV95cUxPZEZnaTNnR0Z4VjI3ekN2dXl0ZjdBdUcxWGtMVXJTZHBnclVTa2prTFJLUFBmVTNyZUJ5WUZZdzdmR3pVb1JDbXZ1NHNuOWpvTlNieXNad1ZfUmhUME1MUldfMjZwSV96YXU0dVRvRkpyUmFIODdnTVVKU0NWNG5Td3dsZGd4SWRUMDFvcTBZV0E2TVdLaG52a0RoMFJTSm1yQzdxYnMxSnRHYWhjaFIyU0dZZG5aX0VNcnZZV3dNNFFBYWdib1dNYg?oc=5) - The Hindu (2027\-01\-01); headline only

### Retail and cloud

**AMZN** Amazon
- [Amazon \(AMZN\) Added $394M of Debt a Day Through September \- FourWeekMBA](https://news.google.com/rss/articles/CBMif0FVX3lxTE43aEZzNlZqdHdkUUt1UGpVanB6aDMwMWdFZ1hfNFkxT1RzYkF0VmdsSnRYQ1Jzb2FET0FwZm1YaHdwWDhDYkkyT3BxVVRHYS1GVTRjcnF5Z2toVlBEd0RsTFlvUF9uNzZncTNoeDBTTFlSNWI0SG1SY25lNk0zQVE?oc=5) - FourWeekMBA (2027\-01\-01); headline only
- [Amazon\.com \(AMZN\) Starts Delivery Robot Trials In Austin \- Yahoo Finance](https://news.google.com/rss/articles/CBMimwFBVV95cUxOUWt2X2N5VGFpVDFiUkVPSXFhZmZXWE1GcEt6VGRma1ZmNlMxOVdXUUpqUlVFSS0teVpodVpWNTAxdGdrS183YkNaZkNHeGpDTDZYSFJPQlVCSk1BMzJ4RnpqT1pvTVJ5Tm5iMDJnaEZGTXRIekg0V1E3dzJWckV5Q3VBdVZoWTc2SVUzeEFUOVpMQ1YxYy1uMEVNOA?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Memory Wins Despite Stock Halving, Nvidia Falls and Apple Smiles \- 조선일보](https://www.chosun.com/english/industry-en/2027/01/01/AO7FM44F7ZHNTPAEZAMKH5URDY/) - 조선일보 (2027\-01\-01); headline only
- [US markets today: Nvidia, Broadcom to Anthropic – Which AI stocks ended 2026 with biggest gains and losses? \- Livemint](https://news.google.com/rss/articles/CBMiggJBVV95cUxPUXJCNnlUM2FTNEtrTFExNjJiV1FDV016eFpOOGZ5b19aNnFiTDZiejR4X0NNazdQdVdZQjRZdFdZazdNVUJuTGtwVWVRMXN6NnNQNzI3RFNsYmVjRWFhYUlCM3NIaEVLQURKNkJXTUxuMHVZeEtiM1VnUzMydDh2TGFkRWNuMWJCRzlBcDc1YVkzUkhuQ01NbUhwSlY1S3EtYm1fajUtZzBIUlo0SW9ZZDdQVFdwWG40OWxxT3Y0bzA4T2t2WF9LM1JCakxlTnU2aXFkOTg1RnRTMjZ5cy1kNWo0d0JYY1dqVVdtTTBRVHFQOE1zS1NlVU9vdFFoYlhrckHSAYcCQVVfeXFMTzYzV2xxSFUyMG9xQ1U4T05DVnpXeXFaVkg0NkJ2VEU0ZjlFZGdhc1JZcldZS0hkQ1RoSXIzVkNCXzdIQWFEVTV0NVF6dXBKY0MtX0I2STlMak44ZG9qQVgyZGxQWWJxa0stZ2plNnkyX3lRalRNSHRWb05CdDNFdnNjWlVqVTQ3TVdpWWJJTWJrTWFTd0JvUUNSUWtsT0hIU1lQdUNGRkxCbDY4Z0hiMkhOV1VwNFRkdy1ncVd3eHVHbEgwQWhxTUl1dnFhby1rTnFpMlNEVnh5Mkw1R0pRMjJUQTZIb2laNHZqLTM0UlVuVE1MOVBUeWpxRDV0eDlQbk5ESXhubms?oc=5) - Livemint (2027\-01\-01); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft AI CEO Mustafa Suleyman Shares 15 Predictions For AI In 2027 \- NDTV](https://news.google.com/rss/articles/CBMisAFBVV95cUxQZ2ZGVzlyQ0tvMHpmYU1yZmNzZFNvSndJSF80OGpGS2wzdTBFVnVvcUdCenRJOVU0Xzc5ODB4VElMbDd2d1ZvZmJKOTFEeU1JcXFIb3NFTFphUEJyS0VmUlY2MkhocGtkQnFqNFlIOFRmLTdmVE5zelFKSFZCOUVjT3VlR290U3U1d1ZBMVRzLV9QdGZ5R19OQ0ROZWRiTkZ4bFByWFNDa0xjUktLZ2hJdtIBuAFBVV95cUxPX09NdHBCNEVVaW9kVXhweEFra1c5R0t6cXJfbVhJb2I1Rnk4MU1oVWY4SkpkT2J5VHllWWRma3Q0UFppamVGdHpoSk5rZDJVQTh0NlhOaVBsSm9RMGJmSG5STV9TTlpab2tMSHpoSUZGZEw3ek8zN2h6Qkhya1FyYWM4SGVlSUhjTkxFOGVCenB0dllleEhnQktwS19rYXNQeWNKMVZWbklDUm5QQ0dmODl5bThUR2JG?oc=5) - NDTV (2027\-01\-01); headline only

Company watch: 10 companies, 21 stories, cached from the last check, 0 model calls.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | not scored | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 1917 model calls and 14512 seconds over 136 runs for 3 findings - 639.0 calls and 4837.3 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 64. Resolved since: 3.


- Adversary defeated the thesis: 1 resolved drop, no market price recorded, so no comparison.
- Edge too small after fees: 1 resolved drop, no market price recorded, so no comparison.
- No reason given for the market being wrong: 1 resolved drop, no market price recorded, so no comparison.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

27 entries: 26 open, 1 settled. Right 1 of 1 (100%), Brier 0.0225 against the price's 0.0992, no settled return recorded.
- 2 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: medium 1/1

By category: Geopolitics 1/1

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 374
- Model had no view: 143
- Edge too thin to size a stake: 82
- The news search failed (rate limit or network): 58
- No reason given for the market being wrong: 33
- Stake below the market's minimum order: 33
- Blind estimate with no dated reason: 18
- Too far from the market to recommend: 13
- Adversary defeated the thesis: 12
- Book could not fill the stake: 10
- Edge too small after fees: 9
- No article could be read: 9
- Question date contradicts the resolution date: 8
- Spread too wide: 7
- The three samples spread more than 10 points: 2
- No news found: 1
- The two framings did not both clear the bar on the same side: 1
- Picks made: 3

Not gates: the model provider could not answer 22. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-01 07:07 UTC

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

The price on the same kind of market: 0.2157 Brier over 4 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
