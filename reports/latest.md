# Polymarket suggestions

Updated: 2027-01-02 14:46 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 24 two-sided pairs and 60 multi-outcome sets.
- Markets: 2,090 open markets listed, 170 passed the hard filters (79 distinct events after collapsing 91 duplicate markets of the same event), 24 reached the full analysis.
- Companies: 10 watched companies, 17 stories, unchanged since the last check.
- Closest call: Will AFC Bournemouth win on 2027\-01\-02? (stopped because the edge was too small after fees).

## What one run of delay costs

The bot decides at one price and could only act at another: the record's median gap is 63.4 minutes over the last 23 intervals, but the floor skips any scheduled pass within 720 minutes of the last one, and a pass still runs inside it when a market crosses a resolution window, so the delay is priced at 120 minutes. Across 12 markets it looked at, and 3,192 120-minute windows in their price paths, the YES price moved a median of 0.0 points in 120 minutes, and moved at least the 6 points it needs as a minimum edge in 0 of 3,192 (0.0%).

That drift is not a loss - it moves both ways - but it is the error a replay pays when it fills a pass late instead of at the decision price, and the size of the mistake when the edge is thin. Where a path does not reach that far, the fill is the decision price and the trade is counted as unmeasurable.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 24.0 to 113.7 hours of it here, 1 of 12 thinned to one point every 600s, the rest kept at the 300s they were fetched at)
- Paths fetched this run: 12
- Price paths with a hole in them: 2 of 12 (largest 60.8h) - a stop could have fired inside one

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 24 two-sided pairs and 60 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2027-01-02 14:36 UTC
- Previous completed run: 2027-01-02 12:57 UTC (98 minutes before this one)
- Telegram: sent.
- Open markets listed: 2090
- Markets passing the hard filters: 170
- Market feed health: ok (2090 of 2090 markets well formed)
- Duplicate markets of the same event: 91
- Markets selected for the deep analysis: 43
- Markets that reached the deep analysis: 24
- Resolution windows: 36 markets within 48 hours of resolution; 18 of them reached the deep analysis (34 were added to the pool to get there)
- Model calls spent: 70 (ceiling 890)
- Markets the deep stage analysed: 21 (ceiling 110)
- Dated news against a dated reason: 21 deep rows had dated news, 3 of them named a dated event; 0 had none, 0 of them named one anyway.
- Picks taken: 0
- Measurement funnel: 13 sides priced, 13 inside the 15-85 band, 4 at the 6-point gap, 2 at the 6-point edge, 2 recorded
- Distance from the price: the batch stage 14.9 points on average over 10 markets, the deep stage 4.6 over 13 markets of the 21 markets that reached it
- Where the blind estimate sits, by category (batch stage, kept over runs): Sports 145 markets, 12.8 points on average; Other 93 markets, 18.8 points on average; Crypto 33 markets, 26.9 points on average; Geopolitics 33 markets, 20.0 points on average; Politics & Elections 14 markets, 15.8 points on average; Companies & Earnings 12 markets, 16.7 points on average; Economy & Fed 5 markets, 26.7 points on average
- Estimate stability since the last pass: batch 257 markets, median 4.6 points (worst 59.8); deep 2 markets, median 2.6 points (worst 5.2)
- Deep stage distance from the price: 5.8 points median over 13 markets with the price in the prompt; after the evidence audit 3.4 points, and 0% of them more than 25 points away. Measured on fallback-3, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- Estimate bias, batch stage: 1469 rows, mean distance 21.2 points before the correction and 17.3 after, 80% clearing the 6-point bar before and 81% after; the fitted correction is estimate = 0.160 + 0.447 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Estimate bias, deep stage: 351 rows, mean distance 11.0 points before the correction and 10.4 after, 53% clearing the 6-point bar before and 60% after; the fitted correction is estimate = 0.061 + 0.797 x price. Measured on the same rows it was fitted on, so this says what the correction does to them, not what the next pass will do.
- Files attached: markets-en.csv, markets-ar.csv

## Calibration sample

- Sampling rule: every market the deep stage answered and had a price for, plus up to the 100 batch-priced markets closest to settling, one row per market per pass. By construction the sample is weighted toward markets that settle soon, so these numbers describe near-dated markets better than the whole feed.
- Stored now: 1484 rows over 256 markets waiting to settle; 0 rows expired unscored since this record began (older than 7 days).
- Scored: 7 markets, 45 rows.
- Too few to read: 7 markets scored, 30 needed before a score means anything.
- Deep prompt fingerprint: 9ae3cf96afd3
- Model provider: fallback-3 (gemini-3.5-flash-lite), because the primary refused
- Deep stage model: fallback-2 (gemini-3.5-flash-lite) 9 calls, fallback (gemini-3.5-flash-lite) 8 calls, fallback-3 (gemini-3.5-flash-lite) 8 calls, fallback-5 (gemini-3.5-flash-lite) 8 calls, fallback-4 (gemini-3.5-flash-lite) 7 calls, groq (openai/gpt-oss-120b) 7 calls, groq-2 (qwen/qwen3.8-27b) 7 calls
- The free tiers were rate limited 4 times in the deep stage; each time the key cooled for a minute and came back.
- Deep stage waiting: 25s spent waiting for a cooling free tier.
- Lean prompt on the same 6 markets: it gave a number on 4 where the shipped prompt gave one on 6 (0 and 2 no-views); 3 agreed on direction and 1 did not; it named a dated event on 2 against 2.
- Deep stage skipped 2 markets whose answer is a live datum no article supplies (2 weather); they keep their batch estimate and stay in the list.
- Free tier limit: openrouter said «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c», openrouter-2 said «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c», groq said «Rate limit reached for model `openai/gpt-oss-120b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on tokens per minute (TPM): Limit 8», groq-2 said «Rate limit reached for model `qwen/qwen3.8-27b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on input tokens per minute (ITPM): Lim»
- Model keys today: fallback 112/450, fallback-2 110/450, fallback-3 110/450, fallback-4 108/450, fallback-5 94/450

Markets passing the filters, by category: Other 22, Geopolitics 17, Politics & Elections 14, Crypto 9, Sports 8, Companies & Earnings 6, Economy & Fed 3 (Other 22 of 79, 28%)
Whole feed, by category: Sports 703, Other 652, Politics & Elections 205, Geopolitics 196, Crypto 173, Companies & Earnings 104, Economy & Fed 57 (Other 652 of 2090, 31%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 2
- News search failed: 0
- News already priced in: 12
- Spread too wide: 5
- No order book: 0
- Order book could not be read: 0
- No article could be read: 1
- Model had no view: 8
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Blind estimate with no dated reason: 1
- No dated news to judge it on: 0
- Its answer is a live datum no article supplies: 2
- Too far from the market to recommend: 0
- The reason says the market has already resolved: 0
- The estimate moved more than 25 points since the last pass: 0
- Two estimates disagreed: 0
- The two framings disagreed on the side: 1
- The second framing agreed but came in under the bar: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 11
- Book could not fill the stake: 0
- Filling would slip past the limit: 0

92 of those markets passed the filters and were not ranked this pass: the pool is the top of the ranking, so the rows above do not add up to the filter count.

The table counts every market the run judged. The file leaves out 4 markets whose estimate sat within 6 points of the price, so counting its rows will not match this table.

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: refreshed bitcoin, ethereum, solana, xrp at 2027\-01\-02 14:36 UTC \(call 1 of 2 today\)\.
- The batch stage priced 400 of 821 visible markets: the ones settling soonest first, then the busiest books\.
- Batch estimates: 367 of 400 markets came back with a number in 16 batches \(largest 25, 163s of model time, 0 unanswered, 0 ids not asked for, 33 no view\)\.
- This pass ran 99 minutes after the last one, inside the 720\-minute floor, because 36 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- 6 markets had a newest story older than the 6\-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage\.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards\.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards\.

## Closest call this run

Will AFC Bournemouth win on 2027\-01\-02? (Sports) stopped here: edge too small after fees.

## Markets that reached the high tier

6 markets reached it this run. Every one is listed, including the ones that did not become a pick, with the gate that stopped it.

| Market | Side | Price | Bot | Gap | Edge after fees | If it wins | Stopped at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will AFC Bournemouth win on 2027\-01\-02?](https://polymarket.com/market/epl-bou-ast-2027-01-02-bou) | NO | 56% | 63% | +7 | +5.8 | +79% | Edge too small after fees |
| [Will Arsenal FC win on 2027\-01\-02?](https://polymarket.com/market/epl-ars-ips-2027-01-02-ars) | YES | 84% | 97% | +13 | +12.3 | +19% | Blind estimate with no dated reason |
| [Will Olympique de Marseille win on 2027\-01\-02?](https://polymarket.com/market/fl1-sbr-olm-2027-01-02-olm) | YES | 40% | 47% | +7 | +5.7 | +150% | Edge too small after fees |
| [Will Nottingham Forest FC vs\. Fulham FC end in a draw?](https://polymarket.com/market/epl-not-ful-2027-01-02-draw) | NO | 72% | 74% | +2 | +0.9 | +39% | Edge too small after fees |
| [AS Roma vs\. Frosinone Calcio: Both Teams to Score](https://polymarket.com/market/sea-rom-fro-2027-01-02-btts) | NO | 28% | 31% | +3 | +2.3 | +257% | Edge too small after fees |
| [Will Manchester City FC win on 2027\-01\-03?](https://polymarket.com/market/epl-mac-tot-2027-01-03-mac) | YES | 58% | 59% | +1 | -0.1 | +72% | Edge too small after fees |

## Result

Nothing worth taking today.

## Companies and sectors

(unchanged since 2027-01-02 12:56 UTC, 2 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2027-01-02 12:56 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- **NEW** [Tesla Optimus robots playing soccer are not humans in costumes, Musk explains the AI architecture, more \- Tesla Oracle](https://www.teslaoracle.com/2027/01/02/tesla-optimus-robots-playing-soccer-are-not-humans-in-costumes-musk-explains-the-ai-architecture-more/) - Tesla Oracle (2027\-01\-02); article read
- **NEW** [Tesla, Inc\. \(TSLA\) Options Chain \- Yahoo Finance \- Yahoo\! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOVlAzcTlFbmFxcFR1TDhMcTYwR19JRWVDdFl2RnpYM3J5MVRKTTFheEQxYnVqV1hCa2pyNHN6QVQwUHhhWUJwaVpadENkSExqYmljeFB1QS05dkhQclFaa0E3OHgxN202akJEYUdDYlM2YjNuT3VBejdzRXBrWDlTZjFrcmU?oc=5) - Yahoo\! Finance Canada (2027\-01\-02); headline only

### Banks

**JPM** JPMorgan Chase
- **NEW** [JPMorgan billionaire Jamie Dimon among Wall Street bosses unlocking $3\.2 billion stock awards \- Billionaires\.Africa](https://news.google.com/rss/articles/CBMi0gFBVV95cUxNVWVwaTl0bHFJaGkzbHlTWEo4ZHZUWVVQR0hQeTBNYkU5MHNyRDdwbW9NLWJZUW96TmlMbkFEWFJLY1VJdk5lOHNxRGFTSUZET2ZkR0lBclEyM3pNbjZrdVZQNTJfWGJ3dW9DZnViejZsc2xNbV85UHJDcFBFWXdGUVJGNlg4ZkM0R3habVlndFpwWXBGUEZPdFhzX3JwaG1OOXB5OTVRb2pNaWZMRDB0RUluVmt6WnV5WVF1YkhpSWpMUlZiSHhMZzdxYXlsVW9PV2c?oc=5) - Billionaires\.Africa (2027\-01\-02); headline only
- **NEW** [JPMorgan Chase stock linked to $747 million Syria payment \- AD HOC NEWS](https://news.google.com/rss/articles/CBMiuwFBVV95cUxNS2l0YnN5UG5MY1FLVXgwR2R3eVpCQXlxQ0M5NE13bHJXTzMxVkJnV3JDdWtmVFo0V1Jqb3JDdjR5eTlSa19kLWNfYjRQaXA1eEhLaVZ2S2R2bEJVa0FjXzVJVk5HeWxGNmtzcThoRGZ2TVhMYnU4dTZvdlRtalh4QTdRSU56R3pVMjhlVzVoclFCek5ENGhWbE80TDFOMzlwRUU3V3l2Mk5nTmdsb1pRZ1ROY1gzbXZ4V1hV?oc=5) - AD HOC NEWS (2027\-01\-02); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple Is a 'Sleeping Giant': Dan Ives Says 20 Per Cent of the World Could Access AI Through Its Devices \- International Business Times UK](https://www.ibtimes.co.uk/apple-ai-gateway-analyst-sleeping-giant-1842407) - International Business Times UK (2027\-01\-02); article read
- **NEW** [Apple Is The World’s Largest Company By a Long Shot\. Will It Stay That Way in 2027? \- Nasdaq](https://www.nasdaq.com/articles/apple-worlds-largest-company-long-shot-will-it-stay-way-2027) - Nasdaq (2027\-01\-02); headline only

### Energy

**XOM** Exxon Mobil
- [The Dow Kicked Out Exxon in 2020 and Verizon in 2026\. Both Beat Their Replacements \- AOL\.com](https://news.google.com/rss/articles/CBMifkFVX3lxTFB1a1pPTkdrVmFlQm1VNGh3Z0VadmtMRl9yUXF1MHMwQTNnVktGUXJ2SjdrZ2FFVEJJT21Md3A1QnVHbllxVGdfRFE1ei0taHVvZTlId0gzckFUbFJ4TlBUVm42WmlKbG91OXJTVnlGNVRxSVRuR2w2SnVkR2wtdw?oc=5) - AOL\.com (2027\-01\-01); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet Entered 2027 With Negative Cash Flow and Rising AI Spending \- JournalArta](https://news.google.com/rss/articles/CBMiqwFBVV95cUxOLUdyd2xNOGYwZ0lWVWJ0eXl6T21YWXd1cldiUmhwZ1FyMWtBdEZZYzdWQWxnZjFCU3JzQmN1UUhORzc3dzViRzYxSVYwTHlUbzEtb3JOVDZMOWdReWtScjdfaUZZalZyNzVfYTdON0JpaHlfZlFLSEFCdWR2UEtrdVk2dnNtN3hwTVpEdUhjNTBnTFQzZXV5Q0xPd3ZLbEd3UEZHT0hBcGtWdnM?oc=5) - JournalArta (2027\-01\-02); headline only
- [Kasich\-Era Contracts Give Amazon \(NASDAQ: AMZN\), Meta \(NASDAQ: META\) And Alphabet \(NASDAQ: GOOGL\) Decades\-Long Ohio Tax Edge Over Rivals \- Foreign Policy Journal](https://news.google.com/rss/articles/CBMihgJBVV95cUxNRlhIV1c0aHROUlJ0T3pacHdxcGZBT3ZZdmRqU0hMT0ttV2ZMN0ZUZkhmWmhfcVIyMmF0blpTYVJTVHgxcVY3V2J2bTh6ejRPSVMzc1c4bFNzLURRcjFuT2N3V09QZV80QkxlX0lVLXdtQXZSMTFXRk5pYlBjYThlVUFraXRCR240UzBHbUFIZ2dwUkZnZ2dFeFZ5bVo2SjV4SW5oQ09iQ0NTamloYXRBQ1ZvelcxR3hxTDNkemxoTTgtd216NFkzYXRxVXhJWkFpM1RNbksxU2lhTlJhYTRWZWE3TlFfM1BiSTMyRjVsU0ZydFVvdER2YzR0RU9HNjRPajNCcHVR?oc=5) - Foreign Policy Journal (2027\-01\-02); headline only

**META** Meta
- **NEW** [Meta AI Chief’s Claim That AI Will Replace Humans Raises a New Concern for Retirees \- FinanceBuzz](https://news.google.com/rss/articles/CBMicEFVX3lxTE1sRGpCd3kxNERudWoxZmtzeWk1N1VXcndRc2ZBVlRFYkU3YXFVSlZjdlpoNXlBWlRXV204MUJ5RjBKVk1NWlNZQy1ZV2I5emp1Szd2VldPQ2ozXzRvUVdSblQ1NDk5c2oxNm5vbGNreVk?oc=5) - FinanceBuzz (2027\-01\-02); headline only
- **NEW** [Meta AI chief caught on tape insulting humans with slur, and it’s just another sign of closet AI doomerism \- Yahoo Tech](https://news.google.com/rss/articles/CBMiiwFBVV95cUxNalY4ODc4YkQ4cmhTTUNzd196ckh4bEpISHhVdms4dkRYVExiVWlkOThnWHhLWVk3Rm52WGJ1LW5pNjFzOWFsVEJTbGphcTVGWnplZmJmRXNoR2YyU0Nza0ItSThabEdSOTNRcmd6X3Y2bFIySTlScWhvLUJYb0ZObUE3MUtjdU85OC1j?oc=5) - Yahoo Tech (2027\-01\-02); headline only

### Retail and cloud

**AMZN** Amazon
- **NEW** [Amazon could reach $500 per share by 2033 under\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMijAFBVV95cUxPQWxFQnpRWDBkUlJubmREZmZCenBjVFI1cjRRR1FJOGZIZmhURkZYdkJhSHp1TS1EMmRjYlhPWi1pTmRRRm1XUS1lbzE1dHhhMVl4Ymc1MnVrdnFUZ1lLOVozTmNvTjlqcmo3aWdkVmRGSGFsaFR4d2MtYzhGSEpRRm55QnpKN3Yxb0RmTQ?oc=5) - Pluang (2027\-01\-02); headline only
- **NEW** [Prediction: This Is When Amazon Stock Will Hit $500 a Share \- Yahoo Finance](https://news.google.com/rss/articles/CBMinAFBVV95cUxQb0hHYy1pdWJIY0M2TGt2TWhyWU1QV3JoZUpJTXBnd3NOQ1RrVUNIdGtMeTJZRG00RmtBX0JjRWYxVjZ0eEFnb0RkVVJnbUNDNDctc2ZZb3hYdW5YdE5FbHQ3RmZoMTRBRndJWGdyaXp3VktscnNNWG81aFZvOVQzdHNoVXc0SUpQWGc0QXFMbDRqRG91V21RQUY1dmE?oc=5) - Yahoo Finance (2027\-01\-02); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Researcher Links Satoshi's First Bitcoin to 5\-GPU Nvidia Rig \- Bitcoin News](https://news.google.com/rss/articles/CBMimgFBVV95cUxPaVVRNjQxajlZb0ZNd0l2bjdaYm90ZktIVDN3a3JwSDhWSURfLUswT2lyUlBHeFR2X1BLWDBEU2FmWFo3SVB0bnkwQXBYZDFEcDZXT0FHTUozamFhblhmZ1BoVGRMUTFkTUN1ck56WDRzRUpKZXJ6UFBKVUluVmVFUFc3eXpNVnVKOWhoaXBralFWcldpTTdvdnRn?oc=5) - Bitcoin News (2027\-01\-02); headline only

### Software

**MSFT** Microsoft
- [Key facts: Microsoft joins NY AI law; extends EEA updates; German PCs run older Windows \- TradingView](https://news.google.com/rss/articles/CBMi3wFBVV95cUxQdTFsd25sZnlfUm1OMkthZHpnMDBHX1lQNlBPT05MUjNXem05OWdCWFFTeWRCcDVESGVjT05OMU9jMWRLelNwZnA5Q3EwU3kyYUVPZF96dGQxc09vMl85X0JUbFZiSVpORlRGNFZZY1dEbERpeElqR2UxdWY5aER2MHdQMXdaejluWUxOYWIyc2FZRklrMmxyRHRoS0phcnJNTXIxT2MzaTFob1ZqcmpiblNfVUVLampQSkxGV3JaLW9yUzNlTG9UdlFtd1ZsQXF4b0pnVmwxSVBuQzJ3Z04w?oc=5) - TradingView (2027\-01\-02); headline only

Company watch: 10 companies, 17 stories, cached from the last check, 0 model calls.

## Experiments

| Variant | Assumptions | Trades | Hit rate | Brier | Average return | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 6 | 50.0% | 0.2911 | -25.3% | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | not scored | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 4413 model calls and 35666 seconds over 157 runs for 3 findings - 1471.0 calls and 11888.7 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 120. Resolved since: 8.

Over 8 resolved drops that had a market price to compare against: model Brier 0.2813, market Brier 0.2617. The model was closer than the price in 6 of them.

The dropped candidates were not better than the market price, so on this evidence the gates were not throwing away an edge.

- Edge too small after fees: 7 resolved drops, model closer than the price in 6 of 7.
- Adversary defeated the thesis: 1 resolved drop, model closer than the price in 0 of 1.

This is a small sample until it is not. It is here so the gates can be judged on outcomes instead of on how tidy they look.

## The measurement record

Every side the deep stage took that cleared the pick bar, recorded whatever else the run decided about it. This is how the edge gets measured, and none of it is a suggestion: his message and the page read the picks only. Each entry keeps the price it was taken at and the return that price paid, in percent of what the side cost.

91 entries: 87 open, 4 settled. Right 2 of 4 (50%), Brier 0.4054 against the price's 0.4658, average return +58.7% a side.
- 11 markets where the bot changed sides since it was recorded. Each is still one measurement: the entry is scored on the side it holds now, and the side and probability it held before are kept beside it.
Every entry is one side taken and scored when it settles. Nothing here is a position and nothing is placed.

By tier: MEDIUM 2/3 = 67% (+138.1% a side), HIGH 0/1 = 0% (-100.0% a side)

By category: Crypto 0/2 = 0% (-100.0% a side), Geopolitics 2/2 = 100% (+376.2% a side)

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 701
- Model had no view: 493
- Edge too small after fees: 222
- Spread too wide: 111
- The news search failed (rate limit or network): 99
- The two framings disagreed on the side: 60
- No news found: 58
- No article could be read: 50
- No reason given for the market being wrong: 46
- Blind estimate with no dated reason: 46
- Rules too vague to settle the question: 42
- The three samples spread more than 10 points: 28
- Adversary defeated the thesis: 26
- Too far from the market to recommend: 15
- The second framing agreed but came in under the bar: 13
- Question date contradicts the resolution date: 7
- Book could not fill the stake: 5
- Its answer is a live datum no article supplies: 2
- 115 removals by gates this build no longer has are left out of this table: they are history, not filters.

Picks made in the same 48 runs: 1.

Not gates: the model provider could not answer 56. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Two estimates disagreed; Model confidence too low; The reason says the market has already resolved; No order book; and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2027-01-02 14:46 UTC

Picks made: 2
Resolved: 0
Still open: 2
Could not be judged: 0 (no outcome was published within 14 days of the resolution date; excluded from every score below)

No suggestion has resolved yet, so there is no score. The measurement record above has scored 4 markets; suggestions are what this section scores.
That is not evidence either way. Come back after a few weeks.

### The bot's own record: still running

0 resolved suggestions so far, which is too few to judge the record on. It is read from 8.

### Calibration

The model's numbers are raw: no correction is applied until 30 suggestions have resolved and there are 0.

The model's probabilities are raw. A calibration curve needs 30 resolved suggestions and there are 0 so far; fitting one to fewer results would make the numbers look better than they are.

### The baseline

The price on the same kind of market: 0.1709 Brier over 12 resolved markets the bot would have analysed. That is the number a forecast has to beat.

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
