# Polymarket suggestions

Updated: 2026-12-29 21:03 UTC

Paper only. No order was placed.

**2 suggestions below.** Each one lists the gates it had to pass and the reporting it rests on.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 64 multi-outcome sets.
- Markets: 2,078 open markets listed, 96 passed the hard filters (41 distinct events after collapsing 55 duplicate markets of the same event), 21 reached the full analysis.
- Companies: 10 watched companies, 12 stories, unchanged since the last check.

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 60 minutes over the last 23 intervals (the bot runs at most once every 360 minutes on a 60-minute cron). Across 12 markets it looked at, and 3,335 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 1 of 3,335 (0.0%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 12

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 64 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-29 20:51 UTC
- Previous completed run: 2026-12-29 20:32 UTC (18 minutes before this one)
- Open markets listed: 2078
- Markets passing the hard filters: 96
- Market feed health: ok (2078 of 2078 markets well formed)
- Duplicate markets of the same event: 55
- Markets screened without a model call: 41
- Markets that reached the full analysis: 21
- Model calls spent: 133 (ceiling 560)
- Markets that reached the model: 20 (ceiling 110)
- Suggestions: 2
- Model provider: fallback-5 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 31/450, fallback-2 32/450, fallback-3 29/450, fallback-4 30/450, fallback-5 30/450

Markets passing the filters, by category: Geopolitics 17, Sports 7, Crypto 6, Other 4, Companies & Earnings 3, Economy & Fed 2, Politics & Elections 2 (Other 4 of 41, 10%)
Whole feed, by category: Sports 845, Other 617, Geopolitics 226, Crypto 166, Companies & Earnings 101, Politics & Elections 75, Economy & Fed 48 (Other 617 of 2078, 30%)

Where the others went:
- Rules could not settle the question: 4
- No usable news: 0
- News search failed: 0
- News already priced in: 16
- No article could be read: 1
- Model had no view: 10
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 3

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-29 05:00 UTC \(16 hours old\); no call made this run\.
- Batch estimates: 2078 of 2078 markets came back with a number in 84 batches \(largest 25, 393s of model time, 0 unanswered, 0 ids not asked for\)\.

## Suggestions


## Suggestions

### Geopolitics

#### Next Russia\-Ukraine senior diplomatic meeting by December 31, 2026?

- **Side:** YES at 0.126
- **Bot P(YES):** 0.95
- **Edge after fees:** +0.818 (+81.8 points)
- **Confidence:** high
- **Paper stake:** $20.00
- **Resolves:** 2027\-01\-01
- **Settles by:** no source is named in the market; the model read the rules as clear \(Decided by whether a direct or indirect senior\-level diplomatic meeting occurs by Dec 31, 2026\.\)
- **Why:** Source 2 explicitly reports that Kremlin aide Vladimir Medinsky announced a 700\-for\-700 prisoner exchange on December 30\-31, confirmed by Ukrainian negotiator D
- **Positioning:** largest YES holder 33,993 shares (gambler13); largest NO holder 11,776 shares (anoin123); largest trade in the last day: BUY No 2,000 shares at 0.922 ($1,843.44). Context only, not a signal.

**Sources used:**
- [Lavrov wants NATO back to 1997 as Moscow sets 2027 Ukraine deadline \- Il Politico Web](https://www.ilpoliticoweb.it/en/russia-ukraine-2027-ryabkov-diplomacy-or-force/) - Il Politico Web (2026\-12\-29); article read

**Gates it passed:**
- Articles: 4 of 4 read (1 only partly: the page was over the size cap), 0 duplicate stories dropped
- Recency: newer than the market's last 0\.04 move \(2026\-12\-29 11:00 UTC\), and the price has moved only \+0\.015 since the story
- How it settles: no source is named in the market; the model read the rules as clear \(Decided by whether a direct or indirect senior\-level diplomatic meeting occurs by Dec 31, 2026\.\)
- Two independent estimates: 0.95 and 0.12, spread 0.830 (limit 0.05)
- Base rate: Direct or indirect official negotiations happen occasionally through intermediaries or prisoner exchange delegations\.
- Why the market is wrong: Source 2 explicitly reports that Kremlin aide Vladimir Medinsky announced a 700\-for\-700 prisoner exchange on December 30\-31, confirmed by Ukrainian negotiator D
- Adversarial pass: bull and bear cases with a risk view, one call (the same budget as a single objection)
  - For the thesis: Kremlin aide Vladimir Medinsky announced a 700\-for\-700 prisoner exchange scheduled for December 30\-31, which was confirmed by Ukrainian negotiator Davyd Arakhamia, satisfying the definition of an indirect senior diplomatic engagement\. (sources: 2)
  - Against it: Source 2 mentions the announced prisoner exchange dates span December 30\-31, but with the market resolving on December 31 at 11:59 PM ET, there is no verification that the meeting or exchange actually took place before the deadline\. (sources: 2)
- Risk view: survived. Announced official negotiations between authorized delegates heavily favor a YES resolution before the expiration\.

[Market page](https://polymarket.com/event/next-russia-ukraine-senior-diplomatic-meeting-byptptpt)

### Sports

#### Will Washington Commanders win the 2026 NFC East?

- **Side:** YES at 0.221
- **Bot P(YES):** 0.38
- **Edge after fees:** +0.150 (+15.0 points)
- **Confidence:** medium
- **Paper stake:** $4.88
- **Resolves:** 2027\-01\-04
- **Settles by:** no source is named in the market; the model read the rules as clear \(Decided by official NFL standings and tiebreak procedures for the NFC East champion\.\)
- **Why:** The reporting shows the Commanders are just one game behind the Giants with the head\-to\-head tiebreaker in hand, supporting the higher probability reader given 
- **Positioning:** largest YES holder 5,734 shares (0x53eCc53E7); largest NO holder 14,535 shares (rw0ajdugzw); largest trade in the last day: BUY Yes 4,400 shares at 0.164 ($719.96). Context only, not a signal.

**Sources used:**
- [Giants HC John Harbaugh’s Response to Commanders Question Goes Viral \- Yahoo Sports](https://sports.yahoo.com/nfl/articles/giants-hc-john-harbaugh-response-201811838.html) - Yahoo Sports (2026\-12\-29); article read
- [Commanders make 2 moves at WR ahead of Week 17 clash with Jaguars \- Yahoo Sports](https://sports.yahoo.com/nfl/articles/commanders-2-moves-wr-ahead-192703648.html) - Yahoo Sports (2026\-12\-29); article read
- [New York Giants Playoff Picture: A Motor City Stumble Won’t Derail the Postseason Express \- Elite Sports NY](https://elitesportsny.com/2026/12/29/new-york-giants-playoff-picture-a-motor-city-stumble-wont-derail-the-postseason-express/) - Elite Sports NY (2026\-12\-29); article read

**Gates it passed:**
- Articles: 3 of 4 read, 0 duplicate stories dropped
- Recency: newer than the market's last 0\.04 move \(2026\-12\-27 04:00 UTC\), and the price has moved only \+0\.021 since the story
- How it settles: no source is named in the market; the model read the rules as clear \(Decided by official NFL standings and tiebreak procedures for the NFC East champion\.\)
- Two independent estimates: 0.38 and 0.18, spread 0.200 (limit 0.05)
- Base rate: A trailing team with two weeks left and a tiebreaker advantage typically wins the division around 30\-35% of the time\.
- Why the market is wrong: The reporting shows the Commanders are just one game behind the Giants with the head\-to\-head tiebreaker in hand, supporting the higher probability reader given 
- Adversarial pass: bull and bear cases with a risk view, one call (the same budget as a single objection)
  - For the thesis: The Commanders sit just one game behind the Giants with a 7\-7\-1 record and hold the crucial head\-to\-head tiebreaker, meaning they control their destiny to win the division if they tie records over the final weeks \[1, 4\]\. (sources: 1, 4)
  - Against it: Despite the narrow gap, the Giants remain in the driver's seat at 8\-6\-1 and still control their own playoff destiny with just two games remaining \[4\]\. (sources: 4)
- Risk view: survived. The tied records make the tiebreaker and one\-game deficit an actionable edge\.

[Market page](https://polymarket.com/event/pro-football-nfc-east-champion)


## Companies and sectors

(unchanged since 2026-12-29 18:43 UTC, 2 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-29 18:43 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Autos and energy

**TSLA** Tesla
- What it means: nothing material (no story cited)
- **NEW** [Tesla \(TSLA\) Would Be $8, Not $387, at Toyota’s Multiple \- FourWeekMBA](https://fourweekmba.com/tesla-stock-tsla-value-at-toyota-profit-multiple/) - FourWeekMBA (2026\-12\-29); headline only

### Banks

**JPM** JPMorgan Chase
- What it means: nothing material (no story cited)
- **NEW** [JPM Breaks Below $313\.50 Support \- Stock Traders Daily](https://news.google.com/rss/articles/CBMixgFBVV95cUxQZWZjVERrU2xScGJjcWZRdGFYcGpMa2JtTUY2c0lGb2gxWGFESUk0VDY5ai1CVVNZX082OFg4X1FKOUNtVHo4REFsbnpxczUtZFh4WFRzRHZMOVFYeDVjVnBIdkdIOVRzdldIZEJsY2F2ZXBZbVZKUFE5b2F2UmlsZmx0ZlliaHpMMVBvXzFheUItM1F1SmlscjJLSDlRd1QzTHFzaW9JdUxkUm0tSFBISENlQXNTYWUtOE5tbWdlR2FpM3BnUGc?oc=5) - Stock Traders Daily (2026\-12\-29); headline only
- **NEW** [JP Morgan Chase & \(JPM\): Auto\-callable notes tied to lowest of S&P 500, Nasdaq\-100, AMZN \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOZU5UYUdNYk5QMklQVmlocTRlVGFnNUtfbUhrMjB2MjJtOEVQMnRhSTNGY25iOGpnc3pjbVJ5ZnFPRHhDRG92Z2FvTW1FZzZtTXM3TGlrLTdRbE1TUU1jYW1RUDdYbUtMa20xa2g1cFpEY2ZSUVk4SVNhSHo5MWpwUlBseWQwZ3V3MHNj?oc=5) - Quantisnow (2026\-12\-29); headline only

### Consumer hardware

**AAPL** Apple
- What it means: The Pentagon removed CXMT from its China military list, potentially easing component sourcing for Apple\. (from story 1)
- **NEW** [Apple Wants CXMT Chips, and The Pentagon Just Took It Off the China Military List \- The Globe and Mail](https://news.google.com/rss/articles/CBMi-AFBVV95cUxOakpSXzBxMFA4THpDS3NyX3JZbTRoMnNIZzNTSHBFNjZxVE1SSzRwcUg4ZTY2TDQxY0Nva05uRksyc1A2Q0FnVTV4RklQMHlLNWlIc1pCX0d5eURTQkFQelR5dnUxckM0bzQwTTU5UGVWMGkwak5GZjBiZ3pvalBoY0NvdkNSY2RSbmpiU0FhamVQYjhsYUdySkRJaFJGNGdCd2xKQzA0d2FaYzlvUnFzRUVvVDBQdDBQR3FSd0J4cm1hNzRyTU1mdTVIWXpGWktNcF9SMjhQekdKSVZFYkV5OElBTC1uWklNa25ySWloazRpMjhtai1nTg?oc=5) - The Globe and Mail (2026\-12\-29); headline only

### Healthcare

**LLY** Eli Lilly
- What it means: Updated guidance lifted the company's financial outlook\. (from story 1)
- **NEW** [Eli Lilly Stock Trades at $1,346 as Guidance Lifts Outlook \- JournalArta](https://news.google.com/rss/articles/CBMitwFBVV95cUxOeFd0ZTRoR05Pd2NLV3oteVNUajd0X2pjWlJ0VS1LUjJNT1RKRFlEUnE3MGZlTHkyWVM4Vm0wMGt5MTBBeUJ6ZmZ4WWF1U0ExbTQyREZVdHZCcE5HN0s4SFJDc2FkREFMaEpIN0lCUU1HU0dPbVlSWFVNdlFNdDZWLTZWZFYxSUFuREV1NTN1SmVpMktTSG5fcS00QmRIU2pRdW1HZGdiMjhoQUR2ckdFNXkzVG5nRTQ?oc=5) - JournalArta (2026\-12\-29); headline only

### Internet and advertising

**GOOGL** Alphabet
- What it means: Hackers stole code from two Gemini models without tampering with models or stealing customer data\. (from story 1)
- **NEW** [Alphabet stock falls as Google reveals theft of code from two Gemini AI models \- Invezz](https://invezz.com/au/news/2026/12/29/alphabet-stock-falls-as-google-reveals-theft-of-code-from-two-gemini-ai-models/) - Invezz (2026\-12\-29); article read

**META** Meta
- What it means: Meta paid two hackers who demonstrated a Quest 3 radio beacon vulnerability during a conference\. (from story 1)
- **NEW** [Meta Paid Two Hackers in Full for a Quest 3 Attack That Crashed on Stage \- https://vr\.org/](https://vr.org/articles/quest-3-fake-controller-bug-patched-meta-paid) - https://vr\.org/ (2026\-12\-29); article read
- **NEW** [Meta spends a day with the troops, Sun Bowl Association \- KVIA](https://news.google.com/rss/articles/CBMingFBVV95cUxQLWx0YTZ6UEE1bmRiWXdCdENlREw1eDZhUDdTZ1hXYmtLYVJSamxKV0R6QXAxWTdHSVc2UjVOdjZyY18xY2NnNThld1VjaHNGTGF5aGFWMjBhRWpCcWREYlRrU1lRVWFNbDdtR0NYX3hrbWZKNWw2aTRfOWExRHVlZ1R4TFlnT2doUExrdEV2ckk2X0oyTThITjJBb3QyUQ?oc=5) - KVIA (2026\-12\-29); headline only

### Retail and cloud

**AMZN** Amazon
- What it means: nothing material (no story cited)
- **NEW** [Wall Street’s Biggest Stock Bets for 2027: Amazon, Alphabet, Microsoft, Meta and Broadcom \- FinanceFeeds](https://news.google.com/rss/articles/CBMirwFBVV95cUxNSTFUdjdxUjVVVzJ3blZ5SW84WENnTzJGNE9fVG5sd3Zrb2hING1YTnRoTVFHYUF0TUFpV2ZITWNqSmhid2duT0VzendDX0oxSXdCTG8wNXZ3NHBhLVN3VFk5eXV6NWVNMGREWmlKS09OVHRITzhvTjRRZzMxWlVaZzdqb0VGVUk3MVpRaXJGX2dEZzB2dU9HaEpadWVlbVhrRUlTRE5reXJ4OEdIaGVZ?oc=5) - FinanceFeeds (2026\-12\-29); headline only
- **NEW** [Amazon options price in bigger swings as shares stabilize \- Traders Union](https://news.google.com/rss/articles/CBMinAFBVV95cUxQTHJMRVc5WDNDcS1taHJ3UWloYmhadGFaTURDWHk0NHlMY25MZk1zNDJWcHoxZHZ0azlaUl8yVHVPYjRQZ3FjUzduNmt6b3pNQmthTk1sYTY1R0tIRUxnRHpOU0VOdnE3empZTTdGSjJkbmw5YkJJbVF1TjhVZVp4bjBnOFlDZEZqZnZOOUxZNjBuRWpEbHpySl9xSmc?oc=5) - Traders Union (2026\-12\-29); headline only

### Semiconductors

**NVDA** Nvidia
- What it means: Customers are evaluating rival artificial intelligence chips, creating potential competitive pressures for the business\. (from story 1)
- **NEW** [Market Chatter: Nvidia Customers Eye Rival AI Chips \- Moomoo](https://www.moomoo.com/news/post/1008771065/market-chatter-nvidia-customers-eye-rival-ai-chips) - Moomoo (2026\-12\-29); headline only

### Software

**MSFT** Microsoft
- What it means: nothing material (no story cited)
- **NEW** [Microsoft Shares Decline as Market Faces Broader AI Sentiment Jitters \- 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTE9FbkIxekI2Z0pBTmlYbWJMYzN6bGIyM1YwRHZuZGM5ZEtJd1NjdXh0ZUxZWDF1YlplYWdtUER5SC1QTzVBNkJoRlR5a25PY24tckhmam9oc01TZXp3UDh6M0N3?oc=5) - 재경일보 (2026\-12\-29); headline only

Company watch: 10 companies, 12 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 343 model calls and 3819 seconds over 109 runs for 2 findings - 171.5 calls and 1909.4 seconds per finding.

## The ones that were dropped

Dropped after a model probability: 11. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 67
- Model had no view: 13
- Question date contradicts the resolution date: 5
- Book could not fill the stake: 5
- Edge too small after fees: 4
- No reason given for the market being wrong: 2
- No article could be read: 1
- Suggestions made: 2

Not gates: the model provider could not answer 18. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Adversary defeated the thesis; Two estimates disagreed; Model confidence too low; The news search failed (rate limit or network); and 7 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-29 21:03 UTC

Suggestions made: 2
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

Open paper suggestions:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-29  YES Next Russia-Ukraine senior diplomatic meeting by December 31
