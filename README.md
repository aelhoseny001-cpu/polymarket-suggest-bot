# Polymarket pick bot (paper only)

A small Python program that finds political prediction markets on Polymarket,
reads recent news about them, and writes suggestions to `reports/latest.md`. Telegram
delivery is optional.

It never trades. No wallet, no private key, no orders, no money moves. It sends
suggestions; you decide what to do with them.

**Said once, plainly:** this produces suggestions with real uncertainty. The
model's probability is often wrong, and sometimes confidently wrong. The only
way to know whether it beats the market is the calibration record after a few
weeks of suggestions. Until that record exists, treat every message as an
opinion, not a signal.

---

**One word for one thing.** Everything this bot records, shows and scores is a
**pick**: a market whose estimate clears the bar (a high or medium tier, at least
`PICK_MIN_GAP` points from the price, and a book that can be entered). The stored
list is still called `suggestions` in `state.json` and in the code; the words you
read in the message, the report and the page are picks, and the count in all three
is the same number.

**How numbers are shown.** A probability is a percentage everywhere a person reads
it - the Telegram message and the page print `yes 62%`, `bot 71%`, `price 62%`.
The CSV keeps decimals in its numeric columns, because a spreadsheet needs numbers,
and carries the market's Polymarket link in its own `link` column. Every market on
the page links to its own Polymarket page (`/event/<slug>`, or `/market/<slug>`
when the feed gives only an outcome slug); a market the feed gives no slug for gets
no link rather than a guessed one.

## Where the bot stands right now (25 December 2026)

**The provider is down, and that is the only thing missing.** JarvisAI, the only
provider with a key configured, is paused for maintenance until early next
month. Its own reply says so and says balances and progress are kept: every call
comes back HTTP 503 with a `service_paused` message. This is not a fault in the
bot and nothing in this repository needs changing for it.

What a run does in the meantime, unchanged: it lists every open market, filters
them, reads the order books, reads the news, prices arithmetic mispricings,
refreshes the company watch and writes the full report. What it cannot do is ask
a model for a probability, so it records `Model provider: primary
(gpt-6.3-astra) refused every call`, quotes the provider's own message, and
makes no picks. A zero-pick run in this state is a provider outage,
not a quiet market, and the report says exactly that.

A base URL that is not HTTPS, a protocol that is not one of the two supported
values, or a host that does not answer are all reported as a setup problem on
this side ("could not be reached"), never as the provider refusing a call - the
two send a reader to different places.

If the key itself is missing or misconfigured, the run says that in its own
words - `Model provider: not configured (no API key is set)` and a
`No model key configured` count - and it stops before reading articles, because
there is nothing to ask at the end of that reading. It does not report a missing
key as a bad model answer.

Ahmed decided on 25 December to wait for JarvisAI rather than add a second key.
When the provider returns, the next scheduled run uses it with no change here.
If that decision changes, the two routes are:

- **Keep JarvisAI as the first choice and add a second provider.** Create a free
  Google AI Studio key and add it as the `FALLBACK_API_KEY` secret; the bot calls
  it automatically when the first provider refuses, and the report names which
  provider answered. Steps are in [a second provider](#optional-a-second-provider-so-one-outage-is-not-a-dead-month)
  below.
- **Move to another provider entirely.** Set `API_KEY`, `BASE_URL`, `MODEL` and
  `PROTOCOL` for that provider. `PROTOCOL` is `responses` for the streaming
  Responses API and `chat_completions` for an OpenAI-compatible endpoint; the
  same selector works for both the primary and the fallback.

Two things to know about the schedule while it waits. GitHub delivers scheduled
runs late or drops them under load, so the cron offers a slot every two hours and the
bot decides for itself whether that slot is due: a pass runs only if the last one
finished at least 720 minutes ago, which is two passes a day. A slot that
arrives sooner exits before reading a market and writes nothing at all, so the
record, the message and the day's call count stay at the rate the bot actually
delivered. Every report prints the gap since the previous pass and says when a
pass was lost. And a run that crashes
still commits a note at the top of `reports/latest.md` saying it failed, so a
broken run is visible in the repository instead of only in a log that expires.

---

## What it does each run

1. **Finds markets.** Enumerates every open market on Polymarket from the public
   Gamma API, page by page, then filters locally: at least $20,000 liquidity, at
   least $1,000 traded in 24 hours, a two-sided book, and a resolution date
   between 1 and 90 days from now. Too far out and the news says little; too
   close and there is no time to be right. A run currently lists around 2,000
   open markets and around 120 survive the hard filters. The report says how
   many were listed, so a shrinking or truncated market list is visible.
2. **Reads the reporting.** One search engine is a single point of failure, so
   a second free source (GDELT, no key) answers when Google News refuses a
   search. It is paced to GDELT's five-second limit, capped at four searches a
   run, and it stops for the run if it is rate-limited itself; the report says
   when the fallback answered. Builds a keyword search from the market question and
   pulls recent stories from Google News RSS (free, no key). It drops duplicate
   stories, unwraps each Google link to the publisher's own page, and reads the
   article text. Sources it could not read are passed on labelled "headline
   only", and the log and the report say which ones were actually read.
3. **Asks the model twice, then argues both sides.** Two independent estimates
   under different framings:
   one as a forecaster, one as a price-setter. If the two disagree by more than
   `ESTIMATE_TOLERANCE`, nothing is sent. The model is told to answer "no view"
   when the reporting does not actually settle anything, and that answer is
   honoured: nothing is sent. The candidate that clears the arithmetic then faces
   one more call that returns the strongest case for it, the strongest case
   against it, and a risk view with both in front of it; each case must cite the
   sources it rests on, and an uncited case is recorded as not run rather than as
   a cleared objection.
4. **Prices the entry.** The real cost of buying is not the headline price. It
   walks the live order book at one reference size, adds the market's own taker fee, and
   compares that effective cost to the model's probability. Below a 6-point gap
   after fees, nothing is sent.
5. **Writes the report.** The main output is `reports/latest.md`, which opens with five lines: whether
there is a pick, what the arithmetic check found, how much of the market
was covered, what the company watch saw, and the closest call when there is
nothing. Under that comes the detail, with the market,
   model probability, edge after fees, reason, headlines and links, resolution date,
   run summary, and calibration record. If both Telegram secrets are configured, it
   also sends suggestions there. Quiet runs still write a report.

It also logs every pick in `state.json` so it can be scored later, and it
records the market's own price for the markets that reach the analysis stage, so
the calibration page can show what a forecast has to beat rather than only what
the model scored.

## Companies and sectors: a news watcher

The same run also watches news about a short list of listed companies and
groups it by company and by sector. It flags what is new since the previous
check and says what the reporting means for the business.

**Read this plainly: this part is a news watcher, not a stock-trading system.**
It does not predict share prices, it does not rate a stock buy or sell, it has
no broker connection, no order, no position and no wallet. The prediction-market
part above is the part that produces scored suggestions and keeps a calibration
record. The company part only tells you what happened.

- The watchlist is `EQUITY_WATCHLIST` in the settings block: ticker, company and
  sector. Edit it for the companies you care about.
- Price commentary is filtered out on purpose. "JPMorgan gains in Christmas Eve
  session", "sets $400 price target" and "Apple vs Amazon: which is the better
  buy" are not company news, so they are dropped along with the sites that
  publish little else. The site list is checked against the publisher's own
  name, not only its web address: a Google News link points at Google until it
  is unwrapped, so a domain check alone let kalkine.ca and TipRanks through.
- A story that never names the company or its ticker is dropped too. Google News
  returns pages that only share a word with the query - a search for Amazon once
  came back with a cricket scorecard - and a story that does not mention the
  company cannot say anything about it. What was dropped is counted in the run
  log, not in the report.
- The digest refreshes every `EQUITY_MIN_INTERVAL_HOURS` (3 by default), not on
  every run, so the schedule does not hammer Google or the model.
  Between refreshes the report says the section is unchanged and shows the time
  of the last check.
- Each "what it means" line says which of the stories above it rests on
  ("from story 1, story 2"), and a line with nothing behind it says "(no story
  cited)" rather than looking sourced.
- It costs one model call per refresh, capped at `EQUITY_DIGEST_CALLS`.

## Who is on the other side

A pick carries one line about positioning: the largest holder on each side
and the largest trade in the last day, read from Polymarket's public data API
with no key. It is context, not a signal - it never gates a pick and never
changes what is shown, because a large holder can be a market maker, a hedge, or
someone who knows nothing. Recording it with every pick is what will let
the calibration record answer, later and with numbers, whether it predicts
anything.

## What it never does

- No order placement, no signing, no wallet, no private key, no deposits.
- No broker, no brokerage account, no equities order. The company watch reads
  news and stops there.
- **Never give a private key to an unreviewed bot.** Several public trading bots
  have been reported to steal keys. That is one reason this stays paper-only and
  keyless: it has nothing worth stealing.
- It talks to Polymarket's public HTTP APIs directly, so it depends on no
  Polymarket SDK at all. (Polymarket's older `py-clob-client` is archived and
  they now point builders at a newer client; this project needs neither.)
- Every Polymarket call is an HTTP GET on a public endpoint. There is no POST to
  any trading endpoint anywhere in the code, and the self test checks for that.
- It does not ask you for estimates. It forms its own view, badly or well.


## The one exposure that stays open: text the model reads

The model's prompt is built from text this project does not write. The market
question and its resolution rules come from Polymarket; the evidence comes from
news pages, headlines and, when it is configured, Santiment. Anyone who can write
a market description or get a story published can put words in front of the
model. That is prompt injection, and no wording in a prompt removes it.

What makes it survivable today is that every output of this bot is text: a
report, a CSV, a Telegram message, and a record it scores itself. It cannot place
an order, move money, sign anything, or call an address a stranger chose. A
successful injection can cost a wrong probability in a paper record. It cannot
cost money.

**Read this before you give the bot any new action.** Any feature that turns a
model answer into an action (an order, a webhook, a write outside this repo, a
message to anyone but Ahmed) turns this from a wrong number into a wrong action
taken on a stranger's words. If that day comes, a model answer has to stop being
treated as an instruction: the action needs a fixed schema, a check of every
field in code, an allowlist of destinations, and a record of the evidence the
answer came from. None of that exists here, on purpose, because there is no
action to guard.

## Location and order restrictions

This project is paper-only and does not submit orders. Egypt is not listed in Polymarket’s current geographic-restrictions list; that is separate from Egyptian law and payment rules. The Central Bank of Egypt has published a warning about crypto activity under its banking law. This bot does not trade or move money, and this note is not a legal determination.

Any future feature that submits an order must call `GET https://polymarket.com/api/geoblock` immediately before submission and stop if the response says `blocked: true`. The endpoint checks the requesting IP. On GitHub Actions, that is the runner’s egress location, not Ahmed’s. A passing paper run proves nothing about whether a live order would be accepted.

Do not use a VPN, Tor, or similar tool to bypass geographic restrictions. Polymarket’s terms prohibit VPNs and similar anonymization tools for that purpose.

Sources: <https://help.polymarket.com/en/articles/13364163-geographic-restrictions>, <https://docs.polymarket.com/api-reference/geoblock>, <https://polymarket.com/tos>, <https://www.cbe.org.eg/en/news-publications/news/2022/09/12/warning-statement>.

---

## What you need

### Optional: Telegram delivery

The bot does not need Telegram to run. If you want Telegram messages as an extra, create a bot with **@BotFather**, start a chat with it, then add both `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` as repository secrets. If either is missing, the workflow still writes `reports/latest.md` and does not try to send Telegram messages.

### Optional: a second provider, so one outage is not a dead month

The bot can use two providers. The second is only called when the first refuses
with a server error or cannot be reached, and every report names which one
answered, so a fallback is never silent. If the fallback has no key, nothing
changes: the bot uses the primary only.

Google AI Studio is the practical second provider because it needs no card:

1. Open <https://aistudio.google.com/apikey> and create an API key.
2. Add it to the repository as a secret named `FALLBACK_API_KEY`
   (Settings, Secrets and variables, Actions, New repository secret).
3. Leave `FALLBACK_BASE_URL`, `FALLBACK_MODEL` and `FALLBACK_PROTOCOL` as they
   are, or change the model to whatever your key serves.

Nothing here is configured by the bot itself, and the bot never asks you for a
card. If no fallback key is set, the report says the primary provider is the
only one, which is the truth.

### Required: JarvisAI API key

Ahmed chose JarvisAI’s `gpt-6.3-astra` model. Its guide lists `https://jarvisai.to/v1` as the base URL and requires the Responses API with streaming. The project defaults to those settings; `API_KEY` is read from the environment.

Up to 110 markets reach the full analysis in a pass - the whole gated pool - at seven model calls each in the worst case (two framings, a follow-up, the adversarial pass and three variance samples), plus 84 batch calls to price the feed: 890 calls is the ceiling for a pass, two passes a day stays inside the 2,250 that five free keys carry, and the rest pays for the deep runs on markets close to resolution between passes. The two-hourly cron is only the offer of a slot; the 720-minute floor in the code is what sets the delivered rate. JarvisAI’s Astra allowance and rate limits are account-controlled and can change; check its dashboard. The bot stops early when the provider returns a rate or usage-limit error.

Scope note: JarvisAI describes keys as for personal coding, while this bot sends market questions and headlines through the service, so the key could be restricted.
Data note: JarvisAI says requests may be routed upstream and authorized inputs may be used for model training or data products. This bot sends public market/news text, not private information.

`MODEL` is an environment variable; for another provider, set its model ID and update `BASE_URL` and `PROTOCOL` to match. You can choose Opus only through a provider that offers it. JarvisAI’s published guide lists `gpt-6.3-astra`, not Opus.

To leave JarvisAI altogether, change four settings and nothing else: `API_KEY` to the new provider's key, `BASE_URL` to its OpenAI-compatible base URL, `MODEL` to the model ID it publishes, and `PROTOCOL` to `chat_completions` unless it documents the Responses API. The bot speaks both, and the report always names the provider that answered, so a switch is visible in the output rather than assumed.

Provider guide: <https://jarvisai.to/guide/>. Scope rules: <https://jarvisai.to/legal/rules>. Data policy: <https://jarvisai.to/legal/data>.

---

## Option A: run it on GitHub, unattended

This is the version that actually fits what you asked for: it runs on its own,
you do not keep anything open.

1. Create a public GitHub repository named `polymarket-suggest-bot`.
2. Upload everything in this folder. Keep the path
   `.github/workflows/scan.yml` intact. Browser uploads often skip dot-folders:
   if `.github` does not appear, use **Add file > Create new file**, type
   `.github/workflows/scan.yml` as the name, and paste that file's contents.
3. Add the required repository secret `API_KEY`. If you also want Telegram, add
   both `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`; leave both out to use only
   the report file.
4. **Settings > Actions > General > Workflow permissions**: choose **Read and
   write permissions** and save. The job commits `state.json` and
   `reports/latest.md` back to the repo.
5. **Actions** tab, enable workflows, open **polymarket-suggest**, press **Run
   workflow** once. After it finishes, open `reports/latest.md` in the Code tab
   to read the latest output on your phone.
6. After that the cron offers a slot every two hours at minute 2 UTC (`cron: "2 */2 * * *"`)
   and the bot takes a slot only when the last pass finished 720 minutes ago or more. The one exception is resolution proximity: a surplus slot first reads the market feed (prices only, no model call), and if any market has crossed 48 hours, 12 hours or 3 hours to its resolution date without a deep look at that window, the pass runs anyway and that market is put in front of the deep stage. Each window is covered once per market.
   so it runs about four times a day. A slot inside that floor does nothing and
   writes nothing, which is why a dropped slot costs minutes rather than a pass.
   A concurrency lock prevents overlap;
   GitHub may keep one pending run if a scan outlasts the next schedule.
   In a public repo, GitHub may disable scheduled workflows after 60 days without
   repository activity. To re-enable one, open **Actions**, select `polymarket-suggest`,
   then click **Enable workflow**.

Cost: GitHub currently documents standard GitHub-hosted runners as free for public
repositories. JarvisAI access depends on the balance and limits in its dashboard.
See <https://docs.github.com/en/actions/reference/runners/github-hosted-runners>,
<https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows>,
and <https://jarvisai.to/guide/>.

## Option B: run it on your Windows PC

1. Install Python 3.11 or newer from <https://www.python.org/downloads/> and tick
   **Add python.exe to PATH** during setup.
2. Open PowerShell in this folder and install the one dependency:

   ```powershell
   py -m pip install -r requirements.txt
   ```

3. Check it works without sending anything (this needs no keys at all):

   ```powershell
   py polymarket_suggest_bot.py selftest
   ```

4. A real scan in dry run. This prints the messages it would send instead of
   sending them, so you can see what it does before it talks to you:

   ```powershell
   py polymarket_suggest_bot.py scan
   ```

5. To run the model, set `API_KEY` and keep `DRY_RUN` false. The report is written
   locally as `reports/latest.md`. Telegram variables are optional and must be set together:

   ```powershell
   $env:API_KEY="your JarvisAI API key"
   $env:BASE_URL="https://jarvisai.to/v1"
   $env:MODEL="gpt-6.3-astra"
   $env:PROTOCOL="responses"
   # Optional Telegram delivery, only set both if you want it
   # $env:TELEGRAM_BOT_TOKEN="your token"
   # $env:TELEGRAM_CHAT_ID="your chat id"
   $env:DRY_RUN="false"
   py polymarket_suggest_bot.py scan
   ```

   Those variables last only while that window is open. The run report is written
   to `reports/latest.md`; no token or key is written to the source code.

6. Optional: Windows Task Scheduler can run the same command every few hours.
   The PC has to be on for it to run, which is the reason Option A is better.

---

## Commands

```
python polymarket_suggest_bot.py scan       the job: find, read, ask, message
python polymarket_suggest_bot.py resolve    score suggestions whose market closed
python polymarket_suggest_bot.py report     print the calibration record
python polymarket_suggest_bot.py selftest   offline checks; no network, no keys
```

The GitHub workflow runs `selftest`, `resolve`, `report` and `scan` in that order
every time. If a step fails, the commit step still runs, and the bot writes a short
note at the top of `reports/latest.md`: the time, the command, and the error, with
any key scrubbed out. The text below that note is the last report that completed,
so a red run is visible in the repository instead of only in a run log that
expires after ninety days. The job also has a twenty-minute ceiling: a run that
hung would otherwise sit in the workflow's concurrency group and hold off every
later scheduled run for the rest of the day.

## Settings

All at the top of `polymarket_suggest_bot.py`. The table is checked by the self
test: a row whose name or default no longer matches the code fails the build, so
this list cannot quietly go out of date.

| Setting | Default | What it does |
| --- | --- | --- |
| `DRY_RUN` | `True` | Suppress optional Telegram sends; the report still writes. The workflow sets it to `false`. |
| `TAG_IDS` | `[]` | Empty means every open market on Polymarket. A list narrows it to those tags. |
| `MIN_LIQUIDITY_USD` | `5000` | The book the paper stake has to be able to enter. |
| `MIN_VOLUME_24H_USD` | `1000` | Something has to be trading. |
| `MIN_DAYS_TO_RESOLUTION` | `1.0` | Too close and there is no time to be right. |
| `MAX_DAYS_TO_RESOLUTION` | `90.0` | Past this the news says little about today's price. |
| `MAX_SUGGESTIONS_PER_RUN` | `3` | Never floods you. |
| `MAX_FULL_ANALYSIS_PER_RUN` | `110` | Markets that may reach the deep stage: the whole gated pool. |
| `MAX_MODEL_CALLS_PER_CANDIDATE` | `7` | Hard ceiling per market: two framings, a follow-up, the adversarial pass and three variance samples. |
| `MODEL_CALLS_PER_RUN` | `890` | Hard ceiling on paid calls for one run: 120 for the batch estimates that cover every open market, plus 770 for the deep analysis at seven calls a market. The run stops when it is reached. |
| `BATCH_SIZE` | `25` | Markets per estimate call. The answer is matched back by an id the prompt supplied, never by position; every batch records how many ids came back so the size can be lowered on evidence. |
| `PROVIDER_MIN_INTERVAL_SECONDS` | `6` | Shortest gap between two calls on the same key: ten requests a minute, the free tier's own ceiling. |
| `HIGH_SPREAD_MAX` / `HIGH_LIQUIDITY_MIN` | `0.03` / `20000` | The book a high-confidence tier needs. |
| `MESSAGE_TOP_ROWS` | `10` | Rows in the Telegram message: estimate, price, gap and tier on one line each. |
| `PICK_MIN_GAP` | `0.06` | The smallest gap between the bot's estimate and the price that is shown as a pick. The same 6 points `MIN_EDGE` asks for, so a pick in the ledger and a suggestion in the message are the same thing. |
| `ENTERABLE_SPREAD_MAX` / `ENTERABLE_LIQUIDITY_MIN` | `0.06` / `5000` | The book a pick must have: wider than this, or thinner, and it is not shown however good the number looks. |
| `LEDGER_WINDOW` | `100` | Scored picks the running hit rate is stated over. |
| `ESTIMATE_TOLERANCE` | `0.05` | Wider disagreement between the two estimates triggers one follow-up call that names both numbers and asks which side the reporting supports. |
| `PRICE_DISAGREEMENT_FLOOR` | `0.03` | Below this the model is agreeing with the market. |
| `MIN_PRICE` | `0.05` | Below this the upside is a few cents. |
| `MAX_PRICE` | `0.95` | Above this the downside is a few cents. |
| `MAX_SPREAD` | `0.04` | Best ask minus best bid, in probability points. |
| `MAX_SLIPPAGE` | `0.02` | How far the fill can move against the book probe size. |
| `MIN_EDGE` | `0.06` | Gap after fees before anything is sent. |
| `MIN_MODEL_CONFIDENCE` | `low` | Raise to `medium` to hear less. |
| `DEFAULT_FEE_RATE` | `0.05` | Fallback taker rate when a market publishes none. |
| `RESUGGEST_COOLDOWN_DAYS` | `14` | Don't re-send the same market for two weeks. |
| `MARKET_DEDUPE_SIMILARITY` | `0.65` | Question overlap that means "the same event". |
| `RESOLUTION_RULE_MIN_CHARS` | `60` | Shorter rules than this cannot settle a question. |
| `RESOLUTION_RISK_LEVELS` | `('clear', 'technicality', 'unclear')` | How the model must say the question would settle; `unclear` drops the candidate. |
| `MIN_MARKETS_EXPECTED` | `200` | Fewer open markets than this means the feed is broken, not quiet. |
| `FEED_HEALTH_MIN_SHARE` | `0.9` | Share of listed markets that must look well formed before the feed counts as healthy. |
| `FEED_PRICE_SUM_TOLERANCE` | `0.02` | How far a binary market's two prices may stray from adding up to one. |
| `NEWS_LOOKBACK` | `14d` | Google News window for market news. |
| `REQUIRE_ARTICLE_TEXT` | `True` | No article actually read, no model call. |
| `ARTICLE_FETCH_LIMIT` | `4` | Articles read in full per market. |
| `MAX_ARTICLES_PER_PUBLISHER` | `2` | One outlet's three versions are not three sources. |
| `SIGNIFICANT_MOVE` | `0.04` | A move between hourly points that counts as a re-pricing. |
| `SINCE_NEWS_MOVE` | `0.03` | Price drift since a story that means it is already priced. |
| `ARB_MIN_GAP` | `0.02` | Gap per $1 set, after fees, before an arbitrage is reported. |
| `ARB_BOOK_PROBE_USD` | `100.0` | Each leg of an arbitrage is priced by walking the book for this much. |
| `ARB_MIN_FILL_SHARE` | `0.995` | How much of that probe size the book must fill before a leg counts as priced. |
| `ARB_MIN_SET_SUM` | `0.5` | A set costing less than this is an incomplete outcome list, not a gap. |
| `SHADOW_MAX` | `120` | Dropped candidates kept for later scoring. |
| `RELIABILITY_MIN_RESOLVED` | `10` | Resolved suggestions before the reliability table is shown. |
| `NEWS_BLOCK_AFTER` | `3` | Consecutive rate limits before the news reader stops for the run. |
| `NEWS_SLEEP_FLOOR_SECONDS` | `0.5` | Fastest pace between searches, reached only after a clean stretch. |
| `NEWS_CLEAN_CALLS_BEFORE_SPEEDUP` | `5` | Clean searches in a row before the pace tightens; any 429 resets it. |
| `GDELT_MAX_CALLS` | `4` | Fallback news searches per run, used only when Google News refuses. |
| `SCHEDULE_INTERVAL_MINUTES` | `120` | Read from the workflow's cron at startup, not typed into the code; the cron's offer, not the cadence the bot keeps. |
| `BATCH_MARKETS_PER_PASS` | `400` | Markets one pass prices. The markets settling soonest are kept whatever their rank, then the busiest books; a market left out is priced by a later pass and the report says how many were left. |
| `MIN_RUN_GAP_MINUTES` | `720` | The floor between passes: a slot sooner than this after the last finished pass exits without doing or writing anything. |
| `RUN_DUE_INTERVAL_MINUTES` | `720` | The larger of the cron interval and the floor - the interval the report measures lost passes against. |
| `REDIRECT_BLOCK_AFTER` | `3` | Consecutive redirect refusals before the article reader stops for the run. |
| `MAX_MARKET_PAGES` | `40` | Page cap on the market enumeration (4,000 markets); hitting it is reported as incomplete. |
| `EQUITIES_ENABLED` | `True` | Turn the company and sector watch on or off. |
| `MANIFOLD_MIN_SIMILARITY` | `0.75` | Only a near-identical question is compared across platforms. |
| `METACULUS_MIN_SIMILARITY` | `0.75` | Same bar for the Metaculus crowd comparison. |
| `METACULUS_PAGE_SIZE` | `120` | Open Metaculus questions read once per run; there is no usable search. |
| `EQUITY_MIN_INTERVAL_HOURS` | `3.0` | How often the company watch refreshes. |
| `EQUITY_DIGEST_CALLS` | `1` | Model calls per company digest, hard cap. |
| `GATE_HISTORY_RUNS` | `48` | Runs the gate table looks back over. |
| `UNRESOLVED_GRACE_DAYS` | `14` | Days past the resolution date before a pick with no outcome is marked unresolved. |
| `WEEKLY_INTERVAL_DAYS` | `7` | How often the report carries the weekly read of the record. |
| `WEEKLY_MIN_RESOLVED` | `5` | Resolved suggestions before the weekly read attempts a score at all. |
| `BENCHMARK_PER_RUN` | `2` | Market prices recorded per run as the baseline a forecast has to beat. |
| `WHALES_ENABLED` | `True` | Show who holds the largest position on each side of a pick. Context only, never a gate. |
| `ADVERSARY_MODE` | `bull_bear` | `bull_bear` asks for a case for, a case against and a risk view in one call; `single` asks one reader to object. |
| `CALIBRATION_MIN_RESOLVED` | `30` | Resolved suggestions needed before a calibration curve is fitted. |
| `BASE_URL` | `https://jarvisai.to/v1` | OpenAI-compatible API base URL. |
| `API_KEY` | unset | Provider key from the environment; never put it in a source file. |
| `MODEL` | `gpt-6.3-astra` | Model ID published by JarvisAI; override for another provider. |
| `FALLBACK_API_KEY` | unset | Optional second provider, used only when the first refuses. |
| `FALLBACK_BASE_URL` | `https://generativelanguage.googleapis.com/v1beta/openai` | Google AI Studio's OpenAI-compatible endpoint. |
| `FALLBACK_MODEL` | `gemini-3.5-flash-lite` | Model the fallback asks for; change it to whatever your key serves. `gemini-2.5-flash` was shut down on 2026-12-01 and is routed by Google to `gemini-3.5-flash-lite`. |
| `FALLBACK_PROTOCOL` | `chat_completions` | Google's compatible endpoint speaks Chat Completions, not Responses. |
| `PROTOCOL` | `responses` | `responses` (streaming) or `chat_completions`; JarvisAI documents Responses only. |
| `REPORT_PATH` | `reports/latest.md` | Latest run report; replaced on each scan. |
| `TELEGRAM_BOT_TOKEN` / `TELEGRAM_CHAT_ID` | unset | Optional. Telegram sends only if both are set. |
| `EQUITY_WATCHLIST` | ten large companies | Ticker, company and sector for the company watch. |

## Arithmetic before opinion

The report opens with a section that needs no forecast at all. If a set of
outcomes that must pay exactly $1 can be bought for less than $1 after fees,
the profit is arithmetic. Two shapes are checked every run:

- one binary market: `ask(YES) + ask(NO) + fees < 1`
- one event with several mutually exclusive outcomes: the sum of every YES ask,
  with fees, is below $1

A set that costs less than half of $1 is treated as an incomplete outcome list,
not as free money, because Polymarket lists only the still-open outcomes of an
event that is partly resolved. Every candidate is re-priced from the real order
books before it is reported, so a gap that exists only in the mid prices is
thrown away and the log says so.

These are the only suggestions in the project whose edge is arithmetic rather
than opinion, which is why they go first in the report and why they are held to
the same honesty rule: a small gap can disappear before anyone acts on it.

## How a pick is produced

Most runs produce nothing, and that is the design. A suggestion has to survive
every gate below. The report shows, for each suggestion, which gates it passed
and what they found, so you can check the reasoning instead of trusting the
number.

1. **The market has to be real.** At least $20,000 of liquidity, at least $1,000
   traded in 24 hours, a spread under 4 points, and a resolution date between 1
   and 90 days away. These checks cost nothing and most markets fail them.
2. **The news has to be new.** The bot reads the market's own hourly price
   history and asks two questions. Is the newest story newer than the last time
   the price genuinely moved (4 points or more)? And has the price already moved
   3 points or more since that story was published? If the market has already
   traded on the story, the edge is gone and the market is dropped. This is the
   gate that rejects the most markets, and it is meant to.
3. **The article has to be readable.** Each Google News result is unwrapped to
   the publisher's page and the prose is extracted. Duplicate wire stories are
   collapsed first, because twelve copies of one paragraph look to a model like
   twelve confirmations. If no article can be read at all, no model call is
   spent on that market.
4. **Two independent estimates have to agree.** The same question is asked twice
   with different instructions: once as a careful forecaster, once as a
   price-setter starting from the base rate. A spread wider than
   `ESTIMATE_TOLERANCE` (5 points) means the model does not know, and a model
   that does not know is not a signal. When the two are wider apart than that,
   one follow-up call names both numbers and asks which side the reporting
   supports; that answer decides the tier and becomes the reason, and it can
   never earn the high tier, because one answer is still one answer. The spread
   is recorded either way.
5. **The rules have to be readable too.** Both estimates are asked how the
   question would actually settle, not only what the answer is: which source
   decides it, and whether a technicality could settle it the other way. If
   either says the rules cannot be read with confidence, the candidate is
   dropped at that point, and its number is kept in the dropped record so the
   gate can be judged later like any other. Each suggestion carries a "Settles
   by" line naming the source the market gives and how the model read the rules,
   including when the market names no source at all.
6. **The model has to say why the market is wrong.** If its number is more than
   three points from the market's own price, it must name what the market is
   missing, misreading, or unable to price yet. "I think it is higher" with no
   reason is dropped.
7. **The price has to be worth it.** The real entry cost is the order book walked
   at the reference size, plus the market's taker fee. Under a 6-point gap after fees,
   nothing is sent.
8. **It has to survive an argument.** A final call is asked to destroy the
   thesis with the strongest concrete objection the same evidence supports:
   the reporting does not say that, the rules do not mean that, the timing is
   wrong, the base rate disagrees. If it finds a real objection, the suggestion
   is dropped and the objection is logged. If that call fails, the report says
   the adversarial pass did not run, so a broken call never looks like a cleared
   objection.

Coverage comes before depth. Every run lists the whole open market set, applies
the free filters to all of it, screens the twelve that look most promising, and
then ranks them by how much the free pass already found: fresh news the price has
not absorbed, a busy book, and more distinct stories to read. The top three of that ranking reach the expensive stage, plus the next
nine markets the day's sweep has not judged yet.

Spending is capped in code, not by intention: every market that passes the gate
reaches the full analysis, up to forty a pass, at seven model calls each - two
estimates, one follow-up when they disagree, one adversary. The day is capped at
450 calls per key in the state file, and no market may spend more than four
model calls on itself.
Everything else is filtered out before a model is called at all.

Every run also writes a ledger entry: calls spent, calls split between the market
scan and the company watch, how many markets reached the model, and whether the
run stopped because it hit the ceiling. The weekly read totals those into calls
per period and calls per run, and counts the runs that stopped early. Call counts
are the number shown, not a dollar estimate: the provider does not return a price
with each answer, so a cost figure here would be a guess dressed as accounting.

A suggestion is still a suggestion. The gates remove the weak ones; they cannot
make the survivors right. The calibration record in `reports/latest.md` is the
only thing that says whether any of this works.

## How it decides

Two numbers decide everything.

**What it costs to buy.** The best ask is only the first cent. The bot walks the
ask ladder at one reference size, gets a volume-weighted price, then adds the taker fee.
Polymarket's published formula is `fee = shares × rate × p × (1 − p)`, with the
rate read from each market's own fee schedule (0.05 for elections, 0.01 for most
other politics, 0 for geopolitics). So the effective cost is
`vwap + fee per share`, and it is always worse than the price on the screen.

**What the model thinks it is worth.** A probability for YES. If the model says
"no view", the market is dropped. If the model's probability minus the effective
cost is under `MIN_EDGE`, the market is dropped. If it clears, the pick is the
side with the bigger gap (YES or NO, whichever the model disagrees with more),
stated at its price with what that price pays if it wins. Nothing is sized and
nothing is staked: there is no bankroll in this bot.

Everything it rejected is counted in the run log, so you can see whether it is
finding nothing because the market is efficient or because the filters are too
tight.

A run with no suggestions names the closest call: which market got furthest,
and the exact stage it stopped at. That is the difference between "the market
was efficient today" and "something is broken", which otherwise look identical
in a report full of zeros.

## The ones that were dropped

Every candidate that reaches a model probability and is then dropped is kept in
a shadow record: never sent, never counted as a suggestion, only scored later.
Once some of them resolve, the record says whether the model was closer than the
market price on the candidates the gates threw away. If it was, that is a reason
to look at which gate is too strict, not a reason to remove a gate on its own.
A gate that removes winners is a gate to loosen; a gate that removes losers is
doing its job.

## The weekly read

Once a week the report carries a short section on the record itself: how many
suggestions were made in the period, how many resolved, how many are still
open, and the all-time Brier score against the price at the moment of each
suggestion. The same text is sent to Telegram as its own message, so the week
is answered even on the runs where nothing was suggested.

Most weeks it says there is nothing to score yet, and that is the honest
answer rather than a hedge: below `WEEKLY_MIN_RESOLVED` resolved suggestions it
states the tally and then states what the tally cannot answer. It also carries
where candidates went over the recent runs and how the dropped candidates that
have since resolved were scored, because a week with no suggestions is
evidence about the gates, not about the forecast.

## How you will know whether it works

`resolve` checks every open suggestion against the market's real resolution and
records whether it won, the Brier score of its probability, and the paper profit
or loss. `report` prints:

- mean Brier score (0.25 means "always says 50%"; lower is better),
- hit rate,
- the average return in percent on the settled ones,
- the same numbers split by the model's own confidence label.

Once ten suggestions have resolved, the record also prints a reliability table:
the suggestions grouped by what the bot predicted, with the rate they actually
resolved YES. A bucket predicting 0.6 to 0.8 that resolves YES 75% of the time
is roughly honest; one that resolves 30% of the time is not, and the table shows
it without any statistics to hide behind. Buckets with one or two results are
labelled as noise.

A calibration curve, which would map the raw probability to a corrected one, is
deliberately not fitted yet: that needs at least 30 resolved suggestions, and
fitting one to five results would make the numbers look better than they are.
Until then the model's number is raw and the record says so.

Read it after a few dozen resolved suggestions, not after five. If the hit rate
sits where the market price was, the model is echoing the market and there is no
edge. If Brier is worse than 0.25, it is worse than saying "50/50" and should be
turned off or reworked.

## How this stays honest about going live

This project is paper by default and has no path to live capital, on purpose.
The posture worth copying from better-known open-source traders is a graduation
ladder: a strategy runs paper until it has a resolved record long enough to mean
something, then a small real size, and only then more. Most strategies should
stay on probation permanently, and most of these will. Nothing here is ready for
real money, and the calibration record in `reports/latest.md` is the only thing
that could ever say otherwise.

## Limits you should know about

- **Some pages cannot be read.** Paywalls, bot checks and JavaScript-only pages
  fail extraction. Those sources reach the model as a headline labelled
  "headline only", and the report says how many of each were used.
- **A provider that is down is reported as a provider that is down.** If the
  model API answers with a server error several times in a row, the bot stops
  asking for the rest of the run and says so at the top of the report: a run
  with no suggestions is then a broken provider, not a quiet day. The provider's
  own message is quoted, because "service paused" and "rate limited" call for
  different responses from you.
- **A failed news search is reported as a failure, not as no news.** A search
  that errors, times out or is rate limited used to look exactly like a search
  that found nothing, which are opposite facts about the run. They are now
  counted separately in the report, and after three rate-limited searches in a
  row the reader stops asking for the rest of the run instead of making the
  block worse.
- **Google can refuse the redirect handshake.** When it does, no article bodies
  can be read, so no suggestion is made that run. The reader stops after three
  refusals rather than making the block worse, and the report says the reader
  was blocked. A run where nothing could be read is a fetching problem, not a
  quiet news day, and the report distinguishes them.
- **A market with unclear rules is skipped.** If the resolution rules are too
  short, vague, or contradict the date in the question, no forecast is made.
  The same applies later: if the model, reading the full rules, says it cannot
  tell how the question would settle, the candidate is dropped at that point
  instead of being sent. Plenty of markets name no settling source at all, and
  the report says that rather than implying the rules were clear.
- **Google News is not everything.** It misses paywalled, regional and non-English
  reporting.
- **The feed itself is checked every run.** Before anything is filtered, the raw
  market list is checked for the things that quietly break a bot: fewer markets
  than expected, prices that no longer add up to one, missing token ids, end
  dates that do not parse, questions that are blank. A failure is printed as a
  feed problem in the report, so a broken night cannot read as a quiet one.
- **The report checks itself.** After it is written, the run confirms the
  sections it promised are actually in the file - the run header, feed health,
  the gate breakdown, the calibration record, plus suggestions, the weekly read,
  the company watch or the arbitrage scan when those ran. A missing section is
  named at the top of the report itself, so a rendering fault cannot pass as a
  quiet day.
- **The company watch does not claim novelty it cannot support.** On the first
  check nothing is marked NEW, because there is no earlier check to compare
  against; the section says so instead of flagging every story. When the model
  is not configured, it says that too, so the section is the reporting only.
- **A market can rewrite its own rules.** The rules a forecast was made against
  are fingerprinted when the suggestion is written, and compared again at
  resolution. If the description or the resolution source changed, the entry is
  still scored, because the outcome happened, but it is flagged and counted:
  the record states how many scored entries had rules that moved under them.
- **A suggestion can go unscored.** If a market is delisted or its resolution
  lookup keeps failing, the entry is marked unresolved once it is 14 days past
  its resolution date, and counted separately. It is never scored from the
  price or the news, and the record says how many entries could not be judged
  rather than quietly carrying them as pending forever.
- **The gates are filters, not proof.** Two estimates agreeing can both be wrong
  in the same direction, and an adversarial pass that finds nothing is not
  evidence that there is nothing to find.
- **The model can be confidently wrong**, and it has no live data beyond what is
  in the headlines you gave it.
- **Prices move.** A suggestion is a snapshot; the price it quotes may be gone by
  the time you look.
- **Fees are computed from the published formula.** The real fill can differ by a
  cent or two, especially on thin books.
- **No real-money path.** Real-money use raises separate platform, legal, payment, and wallet issues; this kit deliberately has no way to trade.
- **A quiet day is normal.** Prediction markets are usually priced correctly. Most
  days the honest answer is "nothing worth taking", and the bot says so.
- **An arithmetic gap has to survive a second read.** Every leg is priced by
  walking the book at a reference size, not by taking the best ask for one share:
  a book that cannot fill that size is not evidence of anything. Every candidate
  is then priced again from a fresh book immediately before the report is
  written, and a gap that does not survive is dropped and counted.
- **Arithmetic mispricings are rare and small.** The scan usually finds nothing,
  and the report says how many books and sets it checked.
- **A comparison that could not be fetched is reported as such.** If Manifold or
  Metaculus cannot be reached, the report says the comparison was unavailable
  rather than leaving a blank where a comparison would have been: a blank reads
  as "no similar question exists", which is a different fact.
- **Another crowd is shown when there is one.** Where Manifold or Metaculus has
  a near-identical question, the report shows that crowd's probability beside
  ours, with a link. It is information, never a gate: a similar question can
  have different rules, a different deadline or a different subject, so the
  link is always shown and most markets have no match at all. Metaculus has no
  usable search, so one page of its open questions is read per run and matched
  by title; many of those questions have no crowd number yet, and a missing
  number is reported as missing rather than treated as a crowd of zero. In a
  live sample of 100 open Metaculus questions only one exposed a community
  number, so expect this comparison to be rare. When there is no number,
  nothing is shown.
- **The model's probabilities are not yet recalibrated.** Once enough suggestions
  have resolved, the raw probability should be mapped through a fitted
  calibration curve and both numbers kept in the log. Until then, treat the
  number as raw.

## Files in this folder

```
polymarket_suggest_bot.py      the bot (standard library + requests)
README.md                      this file
requirements.txt               requests
state.json                     calibration history, committed after runs
reports/latest.md              main output, replaced after each run
.github/workflows/scan.yml     the 30-minute scheduled run
```

## Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| `telegram returned HTTP 401` | Wrong token. Copy it again from BotFather, no spaces. |
| `telegram returned HTTP 400: chat not found` | You never sent your bot a message, or the chat id is wrong. Message the bot, re-check `getUpdates`. |
| `model quota hit (429)` | Provider rate or usage limit reached. Check its account dashboard and reduce `BATCH_SIZE`. |
| `no markets came back from Gamma` | Filters too tight, or Polymarket changed a parameter. Lower `MIN_LIQUIDITY_USD` and try again. |
| No Telegram message | Normal if the optional Telegram secrets are not set. Open `reports/latest.md` in the repository for the run output. |
| `reports/latest.md` starts with "This run failed before it finished" | The last run crashed before it could write a report. The note names the command and the error, and the run log has the traceback. Nothing below the note came from that run; it is the previous report, left in place so a crash cannot erase the record. |
| `state.json` or `reports/latest.md` missing in the repo | The workflow could not commit outputs. Check **Settings > Actions > General > Workflow permissions**. |

## How the repository is protected

`main` carries a branch protection rule: force pushes are blocked, deletion is
blocked, and history must stay linear. The workflow's own commits are ordinary
fast-forward pushes, so a pass still commits its state and report; a run that
needed a force push or a merge commit would be a defect, not a workaround.
