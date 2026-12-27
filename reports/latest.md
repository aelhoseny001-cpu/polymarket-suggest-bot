# Polymarket suggestions

Updated: 2026-12-27 11:24 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 7 two-sided books and 82 multi-outcome sets.
- Markets: 2,082 open markets listed, 99 passed the hard filters (45 distinct events after collapsing 54 duplicate markets of the same event), 7 reached the full analysis.
- Companies: 10 watched, 14 stories, unchanged since the last check.
- Closest call: Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (stopped because the model provider could not answer).

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 7 markets it looked at, and 1,683 hour-long windows in their price paths, the YES price moved a median of 0.3 points in an hour, and moved at least the 6 points it needs as a minimum edge in 23 of 1,683 (1.4%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each covers the market's life so far, at full resolution for the first 6 hours)
- Paths fetched this run: 7

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 7 two-sided books and 82 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-27 11:23 UTC
- Previous completed run: 2026-12-27 10:19 UTC (63 minutes before this one)
- Open markets listed: 2082
- Markets passing the hard filters: 99
- Market feed health: ok (2082 of 2082 markets well formed)
- Duplicate markets of the same event: 54
- Markets screened without a model call: 12
- Markets that reached the full analysis: 7
- Model calls spent: 3 (ceiling 8)
- Markets that reached the model: 2 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 27, Geopolitics 9, Crypto 5, Economy & Fed 2, Politics & Elections 2

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 5
- No article could be read: 0
- Model had no view: 0
- Model answer unusable: 0
- Model confidence too low: 0
- Model provider could not answer: 2
- No model key configured: 0
- Stopped by the bot's own record: 0
- Two estimates disagreed: 0
- Rules could not be read with confidence: 0
- No reason the market was wrong: 0
- Adversary defeated the thesis: 0
- Edge too small after fees: 0

The model provider was unavailable every time it was asked this run (HTTP 503: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group). A 5xx answer means the provider is down or in maintenance and never saw the question, so a run with no suggestions is a broken provider, not a quiet day.

## Closest call this run

Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (Economy & Fed) stopped here: the model provider could not answer. That is the furthest any market got this run.

## Result

Nothing to report: no market could be evaluated, because the model provider did not answer. That is not a quiet market.

## Companies and sectors

(unchanged since 2026-12-27 09:21 UTC, 2 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-27 09:21 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Banks

**JPM** JPMorgan Chase
- [JPM Stock Gains 0\.81%; Japan Payments Reach Expands \- JournalArta](https://news.google.com/rss/articles/CBMisAFBVV95cUxOYTNpNWN5dTMtZzY5anRzYVFScjZKallMSElVajh1ZlRydkxRMnVXRnFjQnAyOWkwZGlNNUczaFRMcWktcHR3bzJsRlZkVTRIZVRjanhXNkZDb3g5NTVfT05GQmdiVlRCRkdmZVNwQ0l2RV8xWVBLa0dHeWZUTkpxMWRScWhRbGdDVkZncm1MemNFejhVUy0ybnBoVDZSLTRPYmdzemZNYlV5bnZNZHpKYw?oc=5) - JournalArta (2026\-12\-27); headline only
- [JPMorgan Tops Five Stocks Below 15 Times Earnings \- JournalArta](https://news.google.com/rss/articles/CBMilwFBVV95cUxPOUpfTWdRdVdaUXozMnotSlVCRnFycW05Rmp6dm53dDlIRU4yTGtfdkZ6MDBqcUJjOTF5Z1lITGN2SWI1MWJVUmg0Ul95R2E1UkJLTGJza1dnQzdEbGFPWEVVVzEybExIaVpCZkdaSndIcVd4bkV2QUtuVWJOVTRlWXdFajdISlprY0FaUXdxX25teXJjQ3RF?oc=5) - JournalArta (2026\-12\-27); headline only

### Consumer hardware

**AAPL** Apple
- **NEW** [Apple, NVIDIA, Tesla: How 'Magnificent Seven' stocks performed in 2026 \- NewsBytes](https://www.newsbytesapp.com/news/business/magnificent-seven-stocks-in-2026-apple-tops-nvidia-sinks/story) - NewsBytes (2026\-12\-27); headline only
- **NEW** [Gwyneth Paltrow and Chris Martin’s daughter Apple shares a rare glimpse of the holiday season with brothe \- The Times of India](https://timesofindia.indiatimes.com/entertainment/english/hollywood/news/gwyneth-paltrow-and-chris-martins-daughter-apple-shares-a-rare-glimpse-of-the-holiday-season-with-brother-moses-martin-merry-xmas-featuring-moses/articleshow/137077571.cms) - The Times of India (2026\-12\-27); headline only

### Healthcare

**LLY** Eli Lilly
- [Eli Lilly revenue rises as obesity drug margins narrow \- JournalArta](https://news.google.com/rss/articles/CBMiowFBVV95cUxPaGRGazkycm1KbEVCRE1PUW0tOGhXcHdLdEtLaUZZUGZvTkEyNU1SbWNaYWduVmJjSmFuZXR4RXRZTU5saGdFWEgzOTkwdi1WRjNRQ2hzTU54MDJ6Y1hZREJKWWd5eE1Kb1lCc3NUUHR1UVBzM2tjU2ptb1NRdjVMTXlfMlF2a2gtNERoQ0JYNm9uT2lWSHF3dTRBOUQ5QWV6NEJJ?oc=5) - JournalArta (2026\-12\-26); headline only
- [Eli Lilly Stock \(LLY\) Is Up 25\.6% in 2026; Profit, 51% \- FourWeekMBA](https://news.google.com/rss/articles/CBMiigFBVV95cUxOVXZyVWl2bHg0Wmp3VUN6bXZrRHhZMmpxbzJmMG9LRTZ3QmJRNklOZExwdUxLdjNUcVNpaE5tZkh5SXM1VGxYa0RwMG90VnlpaGc5WWFnRk5DX3BrOEVJcVFkN1ZOMUVZX3h1azh5REdFd0VjZGMxZ19TS2V3dnA4QlpwdFlzLVdLbUE?oc=5) - FourWeekMBA (2026\-12\-26); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [Alphabet hisselerinde 2027 toparlanma beklentisi \- Borsatek](https://news.google.com/rss/articles/CBMicEFVX3lxTFBfT0FOdnVTTGVCOW1aV1UxUWxGWnFqN2Y4ZWduakhpN2ZKTy0zN3dRYWNlOXQ1aVJoNlRxMksyMVZxd3ByU2N0WmhCdElrRWcwekV6SE5nMWphajVERHpGMF84RjNxMmZoWlVFaWJKX3U?oc=5) - Borsatek (2026\-12\-27); headline only
- [A lawsuit alleges Alphabet’s June 2026 offering\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMihAFBVV95cUxPUVNRaEtTbEdnZHFLdmdqaF9JTkpacDFWTjZ3bXd6Sk5qbklJQ2ktT2RHb3VpZDJfNjJPWEh5S2g4Xy04QzZ3WC1xLVRSd0I4RFpud3N4SUtocExhejlJSE0yTHNFSVFuem93bC03SDhLMXktQXNVRmZWY0stSWRkb01zNXM?oc=5) - Pluang (2026\-12\-27); headline only

**META** Meta
- **NEW** [Crypto founder tells former Meta chief AI scientist Yann LeCun that his successor Alexandr Wang is 'winni \- The Times of India](https://timesofindia.indiatimes.com/technology/tech-news/crypto-founder-tells-former-meta-chief-ai-scientist-yann-lecun-that-his-successor-alexandr-wang-is-winning-lecun-replies-you-are-probably-too-stupid-to-understand-but-/articleshow/137078086.cms) - The Times of India (2026\-12\-27); article read
- **NEW** [Dutch court bans Meta smart glasses as privacy concerns grow worldwide \- News Channel 5 Nashville](https://www.newschannel5.com/videos/news/national-news/dutch-court-bans-meta-smart-glasses-as-privacy-concerns-grow-worldwide) - News Channel 5 Nashville (2026\-12\-27); headline only

### Retail and cloud

**AMZN** Amazon
- [Jeff Bezos Paid $10,000 for His Amazon Founder’s Stock\. MacKenzie Scott Left Their Divorce With $38 Billion of It, Untaxed\. The Same IRS Rule Leaves a 69\-Year\-Old Who Took 2,000 Shares in Hers With a $100,000 Tax Bill \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMizAJBVV95cUxOSDNvTTVJVGZyeTNLQ3hNa0l3SEpJN21DZmI4elVlUW11TVU1UkdqMDB6OXZ2UnpHY0dIOGpRaFZEVW1QUmlUSnZsWUNXRkx1ekh5VE03aFNLYjNPd0lDT0p3T191MV84YnVDX0ppSjdvTDBWalRXU1Y0UFlwWnVkemxIb0lEZ2dDbE1OYzh1RlVhM3g0VGtQSWllRjFoOFU1LThhc3VjazBuNE5zUEdjZVZQRFNKWDhQVEMwNXpkQnY1LThvRnU4NHpQbDBNaERpb0ZkQ2tqdk9sY2ZvMC1xQzEwWTc5Zm1WN1hPTWRnMTZDRjhaelBqb3BsOXZqeDVoYzBOeGEwVktiUXRVM3cwUEtVbHJtUXFiaTBWUUhJeWVTM29HYVdmYjJlaE9JRW1nb1ZHbGRJSnctbGRJSXJPVzMwRC1aOExsZ3dZaQ?oc=5) - 24/7 Wall St\. (2026\-12\-27); headline only

### Software

**MSFT** Microsoft
- **NEW** [Google Ranks Gold First in India, Microsoft Tracks Health \- JournalArta](https://news.google.com/rss/articles/CBMikgFBVV95cUxNbG9GVE1KeXA3RS1abFZraFdxRFdLSTQ2V0tGMkF4QkNKM3kxT2FtdFFScWJsbnNTNlo1SWVlUXF5OUJ4Y1NaSGdkV2ZMSWZFSzlCSG9OMEJyNkpfY3JTUjNXbTBna0pZZGtOOXkwQlFaSGdnaHpvZXJJRlJLa1VtcHh5QjFSMVBDZF9jLTJFMXd5dw?oc=5) - JournalArta (2026\-12\-27); headline only
- **NEW** [Is Microsoft still growing its sales for NASDAQ:MSFT by chanceuponatrade \- TradingView](https://news.google.com/rss/articles/CBMijgFBVV95cUxPR2FSTFF1NU9CS2twNC04Y29KQzd5TGxBNTRNeU5lZEI2MjZKNk1TRWRkal8tQzBhZ2NuNnp3elBTYmkzWFZ2SEdFQXdCbDFoNTNiNEQxZUtjbmdUb1l0ck9ydTBOTUlkRDUtREdjeWpyS2I0NGxwVGQ3bFhCajJWcUNmVm5CT3Z5elRock93?oc=5) - TradingView (2026\-12\-27); headline only

Company watch: 10 companies, 14 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 146 model calls and 1943 seconds over 58 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 198
- The model provider could not answer: 57
- Question date contradicts the resolution date: 24
- Model answer unusable: 19
- No article could be read: 2

Gates that have not fired yet: Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; No model key was configured; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-27 11:24 UTC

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
