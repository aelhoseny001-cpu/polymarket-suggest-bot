# Polymarket suggestions

Updated: 2026-12-27 07:39 UTC

Paper only. No order was placed.

**Nothing to take this run, and the model was never asked.** Nothing was evaluated with a model, so this is a broken run, not a quiet market: the counts below say where everything stopped.
- Arithmetic mispricings: none, after checking 9 two-sided books and 83 multi-outcome sets.
- Markets: 2,064 open markets listed, 102 passed the hard filters (44 distinct events after collapsing 58 duplicate markets of the same event), 9 reached the full analysis.
- Companies: 10 watched, 14 stories, unchanged since the last check.
- Closest call: Will the Fed increase interest rates by 25 bps after the January 2027 meeting? (stopped because the model provider could not answer).

## What one run of delay costs

The bot decides at one price and could only act at another: it runs about once an hour. Across 8 markets it looked at, and 2,210 hour-long windows in their price paths, the YES price moved a median of 0.5 points in an hour, and moved at least the 6 points it needs as a minimum edge in 74 of 2,210 (3.3%).

That drift is not a loss - it moves both ways - but it is the error the replay's "fill at the decision price" assumption introduces, and it is the size of the mistake when the edge is thin.

- Price paths stored: 12 (asked as interval=1d, 300s points, kept at the recorded cadence)
- Paths fetched this run: 8

A backtest cannot make the hit rate rise. It can say which rule would have done better on the data already in the record, and it can be overfitted to that data.

## Arithmetic mispricings

These need no view about the future. If a set of outcomes that must pay exactly $1 can be bought for less than $1 after fees, the profit is arithmetic. It is still paper only: nothing is bought here.

None found this run. Checked 9 two-sided books and 83 multi-outcome sets, and priced 0 of them at the real asks.

## This run
- Started: 2026-12-27 07:38 UTC
- Previous completed run: 2026-12-27 06:22 UTC (76 minutes before this one)
- Open markets listed: 2064
- Markets passing the hard filters: 102
- Market feed health: ok (2064 of 2064 markets well formed)
- Duplicate markets of the same event: 58
- Markets screened without a model call: 12
- Markets that reached the full analysis: 9
- Model calls spent: 3 (ceiling 8)
- Markets that reached the model: 2 (ceiling 2)
- Suggestions: 0
- Model provider: primary (gpt-6.3-astra) was unavailable (HTTP 503)

Markets passing the filters, by category: Other 25, Geopolitics 10, Crypto 4, Economy & Fed 3, Culture 1, Politics & Elections 1

Where the others went:
- Rules could not settle the question: 0
- No usable news: 0
- News search failed: 0
- News already priced in: 3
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

(unchanged since 2026-12-27 05:29 UTC, 2 hours ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

Checked 2026-12-27 05:29 UTC. New since the last check is marked NEW.

This is a news watcher. It reports what happened and what it means for the business. It does not predict share prices and it does not place any order.

### Banks

**JPM** JPMorgan Chase
- [JPM Stock Gains 0\.81%; Japan Payments Reach Expands \- JournalArta](https://news.google.com/rss/articles/CBMisAFBVV95cUxOYTNpNWN5dTMtZzY5anRzYVFScjZKallMSElVajh1ZlRydkxRMnVXRnFjQnAyOWkwZGlNNUczaFRMcWktcHR3bzJsRlZkVTRIZVRjanhXNkZDb3g5NTVfT05GQmdiVlRCRkdmZVNwQ0l2RV8xWVBLa0dHeWZUTkpxMWRScWhRbGdDVkZncm1MemNFejhVUy0ybnBoVDZSLTRPYmdzemZNYlV5bnZNZHpKYw?oc=5) - JournalArta (2026\-12\-27); headline only
- [JPMorgan Tops Five Stocks Below 15 Times Earnings \- JournalArta](https://news.google.com/rss/articles/CBMilwFBVV95cUxPOUpfTWdRdVdaUXozMnotSlVCRnFycW05Rmp6dm53dDlIRU4yTGtfdkZ6MDBqcUJjOTF5Z1lITGN2SWI1MWJVUmg0Ul95R2E1UkJLTGJza1dnQzdEbGFPWEVVVzEybExIaVpCZkdaSndIcVd4bkV2QUtuVWJOVTRlWXdFajdISlprY0FaUXdxX25teXJjQ3RF?oc=5) - JournalArta (2026\-12\-27); headline only

### Consumer hardware

**AAPL** Apple
- [Nvidia vs\. Apple: How Much Must NVDA Rise to Become the World's Largest Company Again? \- Coinpaper](https://news.google.com/rss/articles/CBMisAFBVV95cUxObkxvX3ZHZzlmdUEtUUE3ZkNKeGlFaVJmT19FdUNoaW4xVDlKclF4UkczTDhFVU5xZlF6SDZVZXlFbE5HelVTNkNJdW9vNXhITV9sUjJQV29GQzRrYmREQXhJTGdpVGV2MVZCdTRwZ3NHc0g3akxOeUdrQW53cHh3MW1HVG9sVU5RXzFlazkyUkplaTZReFpLSC1xOEVMcnI2SkkyVUt4RFN0QWVsbEU5cA?oc=5) - Coinpaper (2026\-12\-26); headline only
- [A commentator compared XRP with Apple shares an\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMif0FVX3lxTE1RbjVnNXhoQ3hyRjQ0WlN4UDR0QVNlVzJwNlhUYUYwTW9sQlQ2akZRVkVJamRxaUY5NWJubF9nSXctUzlMa1BDd0JoQnNXRG55UlV5Y0RFU09Nd0FObFlac24xWGFZUU9IR1NrQ3BLdS13cUIwOHltVVRHTkoyNlU?oc=5) - Pluang (2026\-12\-26); headline only

### Healthcare

**LLY** Eli Lilly
- [Eli Lilly revenue rises as obesity drug margins narrow \- JournalArta](https://news.google.com/rss/articles/CBMiowFBVV95cUxPaGRGazkycm1KbEVCRE1PUW0tOGhXcHdLdEtLaUZZUGZvTkEyNU1SbWNaYWduVmJjSmFuZXR4RXRZTU5saGdFWEgzOTkwdi1WRjNRQ2hzTU54MDJ6Y1hZREJKWWd5eE1Kb1lCc3NUUHR1UVBzM2tjU2ptb1NRdjVMTXlfMlF2a2gtNERoQ0JYNm9uT2lWSHF3dTRBOUQ5QWV6NEJJ?oc=5) - JournalArta (2026\-12\-26); headline only
- [Eli Lilly Stock \(LLY\) Is Up 25\.6% in 2026; Profit, 51% \- FourWeekMBA](https://news.google.com/rss/articles/CBMiigFBVV95cUxOVXZyVWl2bHg0Wmp3VUN6bXZrRHhZMmpxbzJmMG9LRTZ3QmJRNklOZExwdUxLdjNUcVNpaE5tZkh5SXM1VGxYa0RwMG90VnlpaGc5WWFnRk5DX3BrOEVJcVFkN1ZOMUVZX3h1azh5REdFd0VjZGMxZ19TS2V3dnA4QlpwdFlzLVdLbUE?oc=5) - FourWeekMBA (2026\-12\-26); headline only

### Internet and advertising

**GOOGL** Alphabet
- **NEW** [A lawsuit alleges Alphabet’s June 2026 offering\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMihAFBVV95cUxPUVNRaEtTbEdnZHFLdmdqaF9JTkpacDFWTjZ3bXd6Sk5qbklJQ2ktT2RHb3VpZDJfNjJPWEh5S2g4Xy04QzZ3WC1xLVRSd0I4RFpud3N4SUtocExhejlJSE0yTHNFSVFuem93bC03SDhLMXktQXNVRmZWY0stSWRkb01zNXM?oc=5) - Pluang (2026\-12\-27); headline only
- [The article’s author favors Alphabet over Apple for 2027, citing faster growth forecasts and a lower forward valuation\. \- Pluang](https://news.google.com/rss/articles/CBMiggFBVV95cUxOUEZpeU5sVTR6M1hqQnY3US03OUU0N3Z4eWpocjJBYTY1ZUtQYWhkUW9IZzQyQ1JHZXF2NkxfYVhJMW9jMm9LcHV2TXBHdE5qclQ4NHNtSzlIeFhoVWg5MHRHMVU4TjcxRDZTemJ3ajhGVGRuQmdFTVdyRGMzUDdwSHN3?oc=5) - Pluang (2026\-12\-26); headline only

**META** Meta
- **NEW** [US markets today: NVIDIA, Meta to Tesla — how Magnificent seven stocks performed in 2026 amid AI scrutiny \- Livemint](https://www.livemint.com/market/stock-market-news/us-markets-today-nvidia-meta-to-tesla-how-magnificent-seven-stocks-performed-in-2026-amid-ai-scrutiny-11798294896688.html) - Livemint (2026\-12\-27); article read
- **NEW** [Meta Sustainability Tracker \(2021–2026\): Progress Toward Its 2030 Net Zero Goal \- ESG News](https://esgnews.com/meta-sustainability-tracker/) - ESG News (2026\-12\-27); article read

### Retail and cloud

**AMZN** Amazon
- **NEW** [Jeff Bezos Paid $10,000 for His Amazon Founder’s Stock\. MacKenzie Scott Left Their Divorce With $38 Billion of It, Untaxed\. The Same IRS Rule Leaves a 69\-Year\-Old Who Took 2,000 Shares in Hers With a $100,000 Tax Bill \- 24/7 Wall St\.](https://news.google.com/rss/articles/CBMizAJBVV95cUxOSDNvTTVJVGZyeTNLQ3hNa0l3SEpJN21DZmI4elVlUW11TVU1UkdqMDB6OXZ2UnpHY0dIOGpRaFZEVW1QUmlUSnZsWUNXRkx1ekh5VE03aFNLYjNPd0lDT0p3T191MV84YnVDX0ppSjdvTDBWalRXU1Y0UFlwWnVkemxIb0lEZ2dDbE1OYzh1RlVhM3g0VGtQSWllRjFoOFU1LThhc3VjazBuNE5zUEdjZVZQRFNKWDhQVEMwNXpkQnY1LThvRnU4NHpQbDBNaERpb0ZkQ2tqdk9sY2ZvMC1xQzEwWTc5Zm1WN1hPTWRnMTZDRjhaelBqb3BsOXZqeDVoYzBOeGEwVktiUXRVM3cwUEtVbHJtUXFiaTBWUUhJeWVTM29HYVdmYjJlaE9JRW1nb1ZHbGRJSnctbGRJSXJPVzMwRC1aOExsZ3dZaQ?oc=5) - 24/7 Wall St\. (2026\-12\-27); headline only

### Semiconductors

**NVDA** Nvidia
- **NEW** [Samsung eyes HBM crown as Nvidia's dominance wanes \- Korea JoongAng Daily](https://www.koreajoongangdaily.com/business/samsung-eyes-hbm-crown-as-nvidias-dominance-wanes/13040940) - Korea JoongAng Daily (2026\-12\-27); article read

### Software

**MSFT** Microsoft
- **NEW** [Microsoft president says milk faces more regulation than AI \- DD News](https://news.google.com/rss/articles/CBMijgFBVV95cUxPTkFSRUF4ZGtVRGZ1QzdkbXlQZ0YtTnBBQXo0SHpZazBJeWZENFczSWNzR0ZidXNNRGdEMExXTnI0bkVIT2lxUFJ0RTZ4NlM3N0dGNVV3RmZESEVDRG81Y0llM3BNZi12SlZfVkdqR0hPOFhsclVxWkpERXZTOGxNRmJkdi1WWUItOEc3MHpB?oc=5) - DD News (2026\-12\-26); headline only

Company watch: 10 companies, 14 stories, cached from the last check, 0 model calls.

## Experiments

No market in the record has resolved yet, so no variant can be scored. The ledger is set up and empty: the first resolutions fill it without anything else changing.

| Variant | Assumptions | Trades | Hit rate | Brier | Paper P&L | Status |
| --- | --- | --- | --- | --- | --- | --- |
| follow the price (baseline) | the market's own favourite | 0 | no trades | not scored | $0.00 | baseline |
| v1-current: current rules | edge >= 0.06 | 0 | no trades | not scored | $0.00 | active |

A variant graduates only by beating the active one on the same resolved markets, by at least 0.01 Brier points, with at least 20 trades on both sides. A variant that loses is retired and named here; nothing is dropped quietly.

Cost of the record so far: 140 model calls and 1861 seconds over 54 runs for no finding yet, so calls and seconds per finding have no denominator and no number is claimed.

## The ones that were dropped

Nothing has been dropped after a model probability yet, so there is nothing to judge the gates on.

## Which gates do the work

Removals over the last 48 runs:

- News the market has already priced: 212
- The model provider could not answer: 57
- Question date contradicts the resolution date: 29
- Model answer unusable: 23
- No article could be read: 2

Gates that have not fired yet: Order book could not be read; Adversary defeated the thesis; Edge too small after fees; Two estimates disagreed; Model confidence too low; No model key was configured; and 11 more.

A gate that never fires is not necessarily a dead gate. It may be the reason a bad suggestion was never sent, and a gate that stays quiet costs nothing. The number worth watching is not how often a gate fires but whether the suggestions that survive it are right.

## Calibration so far

POLYMARKET SUGGESTION BOT -- RECORD
Generated: 2026-12-27 07:39 UTC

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
