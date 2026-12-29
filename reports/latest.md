# Polymarket suggestions

Updated: 2026-12-29 20:34 UTC

Paper only. No order was placed.

**Nothing worth taking this run.** That is the normal case, and the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 0 two-sided pairs and 64 multi-outcome sets.
- Markets: 2,044 open markets listed, 88 passed the hard filters (39 distinct events after collapsing 49 duplicate markets of the same event), 4 reached the full analysis.
- Companies: 10 watched companies, 12 stories, unchanged since the last check.
- Closest call: Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (stopped because the edge was too small after fees).

## What one run of delay costs

The bot decides at one price and could only act at another: the record shows a run every 60 minutes over the last 23 intervals (the bot runs at most once every 360 minutes on a 60-minute cron). Across 4 markets it looked at, and 1,110 hour-long windows in their price paths, the YES price moved a median of 0.0 points in an hour, and moved at least the 6 points it needs as a minimum edge in 0 of 1,110 (0.0%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, kept at the 300s resolution they were fetched at)
- Paths fetched this run: 4

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Looked at 0 two-sided pairs (0 order books fetched) and 64 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-29 20:32 UTC
- Previous completed run: 2026-12-29 18:42 UTC (109 minutes before this one)
- Open markets listed: 2044
- Markets passing the hard filters: 88
- Market feed health: ok (2044 of 2044 markets well formed)
- Duplicate markets of the same event: 49
- Markets screened without a model call: 9
- Markets that reached the full analysis: 4
- Model calls spent: 18 (ceiling 560)
- Markets that reached the model: 4 (ceiling 110)
- Suggestions: 0
- Model provider: fallback-2 (gemini-3.5-flash-lite), because the primary refused
- Model keys today: keys: fallback 5/450, fallback-2 5/450, fallback-3 3/450, fallback-4 3/450, fallback-5 3/450

Markets passing the filters, by category: Geopolitics 16, Sports 8, Crypto 6, Companies & Earnings 3, Other 3, Economy & Fed 2, Politics & Elections 1 (Other 3 of 39, 8%)
Whole feed, by category: Sports 844, Other 594, Geopolitics 220, Crypto 166, Companies & Earnings 99, Politics & Elections 71, Economy & Fed 50 (Other 594 of 2044, 29%)

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 5
- No article could be read: 0
- Model had no view: 1
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 0
- No model key configured: 0
- Stopped by the bot's own record: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 2
- Adversary defeated the thesis: 0
- Edge too small after fees: 1

Model answers this run came from the fallback provider (gemini-3.5-flash-lite). The primary was unavailable, so this is a different model from the one the prompts were written for.

Run notes:
- Santiment: cached from 2026\-12\-29 05:00 UTC \(16 hours old\); no call made this run\.
- Batch estimates failed \(AttributeError\)\.

## Closest call this run

Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (Economy & Fed) stopped here: edge too small after fees. That is the furthest any market got this run.

## Result

Nothing worth taking today.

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

Cost of the record so far: 210 model calls and 3086 seconds over 108 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Dropped after a model probability: 3. Resolved since: 0.

None of them have resolved yet. Until some do, there is no evidence either way about whether the gates were right to drop them.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 51
- Model had no view: 3
- No reason given for the market being wrong: 2
- Question date contradicts the resolution date: 1
- Edge too small after fees: 1

Not gates: the model provider could not answer 18. Those are runs that could not ask the model, so no candidate was judged - they are left out of the counts above rather than counted as filters.

Gates that have not fired yet: Model answer unusable; Order book could not be read; Adversary defeated the thesis; Two estimates disagreed; Model confidence too low; The news search failed (rate limit or network); and 9 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-29 20:34 UTC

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
