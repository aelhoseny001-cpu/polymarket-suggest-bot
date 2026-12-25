# Improvement log

Ahmed asked for the bot to stop sending thin analysis that turns out wrong.
This file is the running record: what changed, why, what is next, and what was
rejected. It is written for him, not as a changelog.

The rule every change has to pass: nothing here may make a suggestion look more
certain than it is. The bot forms an uncertain view, states its reasoning, and
the calibration record is the only judge of whether it works.

---

## Round 1 - Read the article, not the headline

**Problem.** The first version sent the model six headlines. A headline is a
claim about a story, not the story. "Trump warns Iran" and "Trump pauses strike
on Iran" can be two headlines about the same speech with opposite meanings once
the paragraph is read. Judging a market off that is guessing with extra steps.

**What changed.**

- Google News results are wrappers. Each one is unwrapped to the publisher's own
  URL before anything is read, using the same handshake the web page performs,
  done with plain HTTP.
- The publisher page is fetched and turned into prose by a small standard
  library extractor. Scripts, navigation, cookie banners, "share this", footers
  and other furniture are dropped; `<article>`/`<main>` content is preferred
  over the whole page.
- Every source is labelled in the prompt as either the article itself or
  "headline only" when the page could not be read. The model is told that a
  headline-only source is weaker evidence.
- Duplicate stories are collapsed before the model sees them. Twelve outlets
  carrying one wire story are one fact, not twelve confirmations.
- The run log and the report name the sources that were actually read. A silent
  failure to read the press now looks like a failure instead of a quiet news day.
- A market with no readable article gets no model call (`REQUIRE_ARTICLE_TEXT`),
  which also saves spend.

**Cost.** Up to four extra HTTP GETs per market. No new dependency.

---

## Round 2 - The news has to be new

**Problem.** A story the market has already traded on is not an edge. The first
version would happily find a "misprising" on news the price had absorbed hours
earlier.

**What changed.**

- The bot reads the market's own hourly price history from Polymarket's public
  data API. The old CLOB history endpoint is retired and now returns HTTP 410
  pointing at `data-api.polymarket.com/v2/prices-history`, so that is what this
  uses, verified live before it was wired in.
- Two questions are asked, both before any model call:
  - is the newest story newer than the market's last genuine move (4 points
    between hourly points)?
  - has the price already moved 3 points or more since that story was published?
- Hourly points are used on purpose. Fifteen-minute data on a busy market is
  mostly noise, and noise would make almost every story look "already priced".
- If the history cannot be read, the gate fails open and the report says so. A
  broken endpoint must not look like a quiet day.

**Effect on a live run.** Five of eight screened markets were dropped by this
gate, each for a real reason: the price had moved after the story broke, or the
story was eleven days old and the market had moved since. That is the intended
funnel.

---

## Round 3 - Two estimates, an argument, and a spending cap

**Problem.** One model answer is an opinion. It can be confident, plausible and
wrong, and there was nothing in the pipeline that could tell.

**What changed.**

- **Two independent estimates.** The same question is asked twice under
  different framings: once as a careful forecaster, once as a price-setter who
  starts from the base rate and is told to ignore the market price. If the two
  disagree by more than `ESTIMATE_TOLERANCE` (10 points), the market is dropped
  and the spread is logged. Two framings that agree are a weak signal; one
  framing repeated is not a signal at all.
- **Base-rate anchoring.** Both prompts now require a stated base rate and, when
  the model's number is more than three points from the market's own price, a
  one-line reason the market is wrong. No reason, no suggestion.
- **Adversarial pass.** A final call is asked to destroy the thesis with the
  strongest concrete objection the same evidence supports. If it succeeds, the
  suggestion is dropped and the objection is recorded. If the call itself fails,
  the verdict is recorded as "not run" rather than "survived", so a broken call
  never looks like a cleared objection.
- **Spend discipline.** `MAX_FULL_ANALYSIS_PER_RUN = 2` and
  `MAX_MODEL_CALLS_PER_CANDIDATE = 4`, enforced by a budget object that charges
  each call before it is made. The pipeline currently uses three calls per
  market (two estimates, one adversary); the fourth is headroom, not a target.
  Everything cheaper happens first, so only a handful of markets ever reach a
  model.
- **Gates in the report.** Each suggestion now carries the evidence it rested on:
  articles read, duplicate stories dropped, the recency finding, both estimates
  and their spread, the base rate, the stated reason the market is wrong, and
  the adversary's verdict.
- **Tests.** The gates are tested with the model stubbed out: agreeing estimates
  produce a suggestion, wide disagreement stops before the adversary, a defeated
  thesis is dropped, an unreadable adversary is recorded as not run, and both
  budget ceilings actually raise.

---

## Next

- Deduplicate markets, not just stories: the same event often has several
  near-identical markets, and the bot can spend its two slots on the same news.
- Resolution-rule checks: reject markets whose rules are ambiguous or whose
  resolution source is unclear, before spending anything on them.
- Market-structure checks: flag markets where the two sides do not sum to one,
  or where the book is one-sided.
- Track, per gate, how many suggestions each gate removed, and whether the ones
  it removed would have won. That is the only way to know which gates earn their
  place.
- A weekly summary message with the calibration record, not just per-run noise.

## Rejected

- **Scraping more outlets per market.** Four read articles beat twelve headlines.
  Beyond that the extra calls buy duplicates and paywalls.
- **A heavier HTML library (readability, trafilatura).** Better parsing, but
  another dependency in a scheduled job and another thing that can break at 3am.
  The standard library extractor is good enough on news pages and is covered by
  tests.
- **A third estimate instead of the adversarial pass.** Three agreeing estimates
  measure the same thing twice; an argument tests something different.
- **Lowering the recency gate to keep more markets.** That would mean chasing
  news the price has already absorbed, which is exactly the failure Ahmed
  complained about.
