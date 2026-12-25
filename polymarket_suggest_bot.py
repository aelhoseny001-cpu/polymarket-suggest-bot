#!/usr/bin/env python3
"""
Polymarket suggestion bot -- PAPER ONLY.

What it does, once per run:
  1. Pulls open political / election markets from Polymarket's public Gamma API.
  2. Reads recent news headlines for each market from Google News RSS (free).
  3. Asks the configured model provider for an independent probability; "no view"
     is accepted when the headlines do not settle the question.
  4. Prices the real cost of entering: best ask + slippage walking the order book
     + the market's own taker fee.
  5. Writes a Markdown report to reports/latest.md. Telegram is optional and only
     sends when both Telegram environment variables are set.
  6. Logs every suggestion so it can be scored later (Brier score, hit rate).


What it never does: place an order, sign anything, touch a wallet or a private
key, or move money. Every Polymarket call in this file is an HTTP GET on public
endpoints. There is no POST to any trading endpoint anywhere in the code.

Commands:
    python polymarket_suggest_bot.py scan       # the scheduled job
    python polymarket_suggest_bot.py resolve    # score suggestions whose market closed
    python polymarket_suggest_bot.py report     # print the calibration record
    python polymarket_suggest_bot.py selftest   # offline checks, no network, no keys

Model credentials are read from environment variables: BASE_URL, API_KEY, MODEL,
PROTOCOL. Optional Telegram variables: TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID.
Persistent outputs are state.json and reports/latest.md; secrets are never written.
"""

import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import quote, quote_plus, urlparse

import requests

# ---------------------------------------------------------------------------
# CONFIG -- edit these at the top. Everything else is behaviour, not taste.
# ---------------------------------------------------------------------------

DRY_RUN = os.environ.get("DRY_RUN", "true").strip().lower() not in ("0", "false", "no")

# Market discovery (Gamma API).
TAG_IDS = [2, 144]              # 2 = Politics, 144 = Elections (both verified live)
MIN_LIQUIDITY_USD = 20_000      # skip thin books; illiquid markets misprice for a reason
MIN_VOLUME_24H_USD = 1_000      # something has to be trading
MIN_DAYS_TO_RESOLUTION = 1.0    # too close = no time to be right
MAX_DAYS_TO_RESOLUTION = 45.0   # too far = the news says nothing useful today
MAX_MARKETS_PER_RUN = 8         # also the LLM call budget for one run
MAX_SUGGESTIONS_PER_RUN = 3

# Filters on the market itself.
MIN_PRICE = 0.05                # below/above these the upside is a few cents
MAX_PRICE = 0.95
MAX_SPREAD = 0.04               # best ask - best bid, in probability points
MAX_SLIPPAGE = 0.02             # vwap - best ask for the paper stake
RESUGGEST_COOLDOWN_DAYS = 14    # don't re-send the same market for two weeks

# Edge. Net edge = model probability - effective entry cost (price + fee).
MIN_EDGE = 0.06                 # 6 points after fees, before we bother him
MIN_MODEL_CONFIDENCE = "low"    # low | medium | high  (lowest accepted)

# Fees. Polymarket charges takers  fee = shares * rate * p * (1 - p).
# The per-market rate comes from the market's own feeSchedule; this is the
# fallback when a market does not publish one (0.05 = elections / finance).
DEFAULT_FEE_RATE = 0.05

# Paper sizing. Nothing here touches real money -- it is a number in a log.
PAPER_BANKROLL_USD = 100.0
PAPER_STAKE_USD = 20.0          # hard cap per suggestion
KELLY_FRACTION = 0.25           # quarter Kelly, then capped above

# News.
NEWS_LOOKBACK = "14d"           # Google News "when:" operator
MAX_NEWS_ITEMS = 6
NEWS_TIMEOUT = 25
# Prediction-market SEO articles are not news. They crowd out real reporting.
NEWS_DOMAIN_BLOCKLIST = (
    "cryptoslate.com", "quiverquant.com", "mlq.ai", "polymarket.com",
    "predictionnews.com", "bitcoin.com", "coindesk.com", "cointelegraph.com",
)

# Model.
BASE_URL = os.environ.get("BASE_URL", "https://jarvisai.to/v1").strip()
API_KEY = os.environ.get("API_KEY", "").strip()
MODEL = os.environ.get("MODEL", "gpt-6.3-astra").strip()
PROTOCOL = os.environ.get("PROTOCOL", "responses").strip().lower()
LLM_TIMEOUT = 60
LLM_MAX_OUTPUT_TOKENS = 512
LLM_SLEEP_SECONDS = 4           # leave time between provider requests

# Files and time.
STATE_PATH = os.environ.get("STATE_PATH", os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json"))
REPORT_PATH = os.environ.get("REPORT_PATH", os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", "latest.md"))
HTTP_TIMEOUT = 25
USER_AGENT = "polymarket-suggest-bot/1.0 (paper only; personal use)"

GAMMA = "https://gamma-api.polymarket.com"
CLOB = "https://clob.polymarket.com"
GOOGLE_NEWS = "https://news.google.com/rss/search"
TELEGRAM = "https://api.telegram.org"

# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

def log(msg):
    stamp = datetime.now(timezone.utc).strftime("%H:%M:%SZ")
    print(f"[{stamp}] {msg}", flush=True)


def now_utc():
    return datetime.now(timezone.utc)


def parse_iso(value):
    """Parse Polymarket's ISO timestamps ('2027-01-01T00:00:00Z')."""
    if not value:
        return None
    text = str(value).strip().replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(text)
    except ValueError:
        pass
    for fmt in ("%Y-%m-%d %H:%M:%S.%f+00:00", "%Y-%m-%d %H:%M:%S+00:00", "%Y-%m-%d"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def get_json(url, params=None, host=None):
    """Every Polymarket read goes through here: GET only, allow-listed hosts.

    The allow-list is deliberate. It is the guard that keeps this file incapable
    of talking to a trading endpoint even if someone edits a URL by mistake.
    """
    parsed = urlparse(url)
    allowed = {urlparse(GAMMA).netloc, urlparse(CLOB).netloc}
    if parsed.scheme != "https" or parsed.netloc not in allowed:
        raise RuntimeError(f"refusing non-read-only URL: {url}")
    if host and parsed.netloc != host:
        raise RuntimeError(f"unexpected host for {url}")
    resp = requests.get(url, params=params, timeout=HTTP_TIMEOUT,
                        headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    resp.raise_for_status()
    return resp.json()


def load_state():
    if not os.path.exists(STATE_PATH):
        return {"version": 1, "created_at": now_utc().isoformat(), "suggestions": [], "runs": [], "last_summary_date": None}
    with open(STATE_PATH, "r", encoding="utf-8") as fh:
        state = json.load(fh)
    state.setdefault("suggestions", [])
    state.setdefault("runs", [])
    state.setdefault("last_summary_date", None)
    return state


def save_state(state):
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=2, ensure_ascii=False)
    os.replace(tmp, STATE_PATH)


# ---------------------------------------------------------------------------
# 1. Market discovery
# ---------------------------------------------------------------------------

def fetch_markets():
    """Open binary political markets, liquid enough to be worth reading."""
    end_min = now_utc() + timedelta(days=MIN_DAYS_TO_RESOLUTION)
    end_max = now_utc() + timedelta(days=MAX_DAYS_TO_RESOLUTION)
    markets = []
    for tag_id in TAG_IDS:
        params = {
            "limit": 100,
            "active": "true",
            "closed": "false",
            "tag_id": tag_id,
            "liquidity_num_min": MIN_LIQUIDITY_USD,
            "end_date_min": end_min.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "end_date_max": end_max.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "order": "volume24hr",
            "ascending": "false",
        }
        try:
            batch = get_json(f"{GAMMA}/markets", params=params, host="gamma-api.polymarket.com")
        except Exception as exc:  # network, HTTP, JSON -- all the same to us here
            log(f"market fetch failed for tag {tag_id}: {exc}")
            continue
        log(f"tag {tag_id}: {len(batch)} markets")
        markets.extend(batch)
    return markets


def parse_market(raw):
    """Turn a Gamma market into the small dict the rest of the file uses."""
    try:
        outcomes = [str(o).strip().lower() for o in json.loads(raw.get("outcomes") or "[]")]
        prices = [float(p) for p in json.loads(raw.get("outcomePrices") or "[]")]
        tokens = [str(t) for t in json.loads(raw.get("clobTokenIds") or "[]")]
    except (ValueError, TypeError):
        return None
    if outcomes != ["yes", "no"] or len(tokens) != 2 or len(prices) != 2:
        return None
    if not raw.get("enableOrderBook") or not raw.get("acceptingOrders"):
        return None
    end = parse_iso(raw.get("endDate"))
    if not end:
        return None
    days = (end - now_utc()).total_seconds() / 86400.0
    if days < MIN_DAYS_TO_RESOLUTION or days > MAX_DAYS_TO_RESOLUTION:
        return None
    liquidity = float(raw.get("liquidityNum") or 0)
    volume = float(raw.get("volume24hr") or 0)
    if liquidity < MIN_LIQUIDITY_USD or volume < MIN_VOLUME_24H_USD:
        return None
    if prices[0] < MIN_PRICE or prices[0] > MAX_PRICE:
        return None
    events = raw.get("events") or []
    event_slug = events[0].get("slug") if events and isinstance(events[0], dict) else None
    fee_schedule = raw.get("feeSchedule") or {}
    try:
        fee_rate = float(fee_schedule.get("rate", DEFAULT_FEE_RATE))
    except (TypeError, ValueError):
        fee_rate = DEFAULT_FEE_RATE
    return {
        "condition_id": raw.get("conditionId"),
        "question": (raw.get("question") or "").strip(),
        "description": (raw.get("description") or "").strip(),
        "slug": raw.get("slug") or "",
        "event_slug": event_slug or raw.get("slug") or "",
        "end_date": end.isoformat(),
        "days_to_resolution": round(days, 2),
        "liquidity_usd": round(liquidity, 2),
        "volume_24h_usd": round(volume, 2),
        "yes_token": tokens[0],
        "no_token": tokens[1],
        "market_yes_price": prices[0],
        "fee_rate": fee_rate,
        "fees_enabled": bool(raw.get("feesEnabled")),
    }


# ---------------------------------------------------------------------------
# 2. Order book, real cost of entry, sizing
# ---------------------------------------------------------------------------

def fetch_book(token_id):
    """Public CLOB book for one outcome token. Read-only GET."""
    book = get_json(f"{CLOB}/book", params={"token_id": token_id}, host="clob.polymarket.com")
    return book or {}


def book_levels(book, side):
    """Return [(price, size)] sorted so the best price is first."""
    rows = []
    for level in book.get(side) or []:
        try:
            rows.append((float(level["price"]), float(level["size"])))
        except (KeyError, TypeError, ValueError):
            continue
    rows.sort(key=lambda r: r[0], reverse=(side == "bids"))
    return rows


def best_prices(book):
    bids = book_levels(book, "bids")
    asks = book_levels(book, "asks")
    return (bids[0][0] if bids else None), (asks[0][0] if asks else None)


def simulate_buy(asks, stake_usd):
    """Walk the ask ladder with a fixed paper stake.

    Returns shares, money spent, volume-weighted price, and how much of the
    stake the book could not fill. This is what "the price" really costs.
    """
    remaining = float(stake_usd)
    shares = 0.0
    spent = 0.0
    for price, size in asks:
        if remaining <= 1e-9 or price <= 0:
            break
        level_cost = price * size
        if level_cost <= remaining:
            shares += size
            spent += level_cost
            remaining -= level_cost
        else:
            take = remaining / price
            shares += take
            spent += remaining
            remaining = 0.0
    if shares <= 0:
        return None
    return {
        "shares": shares,
        "spent": spent,
        "vwap": spent / shares,
        "unfilled_usd": round(remaining, 4),
    }


def taker_fee_per_share(price, fee_rate):
    """Polymarket's published taker fee: shares * rate * p * (1 - p).

    Per share that is  rate * p * (1 - p).  Source: docs.polymarket.com/trading/fees.
    """
    p = min(max(float(price), 0.0), 1.0)
    return max(0.0, float(fee_rate)) * p * (1.0 - p)


def evaluate_side(probability, asks, fee_rate, stake_usd):
    """Cost, fee and net edge for buying one side at the real book prices."""
    fill = simulate_buy(asks, stake_usd)
    if not fill or fill["unfilled_usd"] > 0.01:
        return None
    best_ask = asks[0][0] if asks else None
    fee_total = fill["shares"] * taker_fee_per_share(fill["vwap"], fee_rate)
    fee_per_share = fee_total / fill["shares"]
    effective_cost = fill["vwap"] + fee_per_share
    return {
        "best_ask": best_ask,
        "vwap": fill["vwap"],
        "slippage": (fill["vwap"] - best_ask) if best_ask is not None else None,
        "shares": fill["shares"],
        "stake_usd": round(fill["spent"], 2),
        "fee_usd": round(fee_total, 4),
        "fee_per_share": fee_per_share,
        "effective_cost": effective_cost,
        "net_edge": probability - effective_cost,
    }


def kelly_stake(probability, effective_cost, fee_per_share):
    """Fraction of bankroll by Kelly, scaled down, then capped.

    For a binary contract bought at cost c that pays 1, the full-Kelly fraction
    is (p - c) / (1 - c). We use a quarter of it and never more than the cap.
    """
    c = min(max(effective_cost + fee_per_share, 0.0), 0.999)
    if c <= 0:
        return 0.0
    full = (probability - c) / (1.0 - c)
    if full <= 0:
        return 0.0
    return round(min(KELLY_FRACTION * full * PAPER_BANKROLL_USD, PAPER_STAKE_USD), 2)


# ---------------------------------------------------------------------------
# 3. News
# ---------------------------------------------------------------------------

STOPWORDS = {
    "will", "would", "the", "a", "an", "of", "in", "on", "at", "to", "for", "by",
    "before", "after", "during", "and", "or", "be", "is", "are", "was", "were",
    "any", "this", "that", "these", "those", "it", "its", "as", "from", "with",
    "next", "end", "out", "there", "have", "has", "had", "who", "what", "which",
    "when", "how", "than", "then", "if", "not", "no", "yes", "become", "win",
    "winning", "won", "market", "resolve", "resolves", "according", "official",
}


def build_query(question, max_terms=6):
    """Turn a market question into a Google News search string.

    Keyword search beats quoting the whole question: quoting it returns
    prediction-market SEO articles instead of reporting.
    """
    text = question.lower()
    text = text.replace("u.s.", "us").replace("u.k.", "uk").replace("e.u.", "eu")
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    terms = []
    for word in text.split():
        if word in STOPWORDS or len(word) < 3:
            continue
        if re.fullmatch(r"(19|20)\d\d", word):
            continue
        if word not in terms:
            terms.append(word)
    return " ".join(terms[:max_terms])


def _news_item(entry):
    title = (entry.findtext("title") or "").strip()
    link = (entry.findtext("link") or "").strip()
    if not title or not link:
        return None
    published = entry.findtext("pubDate") or ""
    when = None
    try:
        when = parsedate_to_datetime(published)
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        when = None
    publisher = (entry.findtext("source") or "").strip()
    if not publisher and " - " in title:
        publisher = title.rsplit(" - ", 1)[1].strip()
    domain = urlparse(link).netloc.lower()
    for blocked in NEWS_DOMAIN_BLOCKLIST:
        if blocked in domain:
            return None
    return {
        "title": title,
        "link": link,
        "publisher": publisher,
        "published_at": when.isoformat() if when else None,
        "published_ts": when.timestamp() if when else 0.0,
    }


def fetch_news(question):
    """Recent headlines for a market question, newest first. Free, no key."""
    queries = []
    long_query = build_query(question, max_terms=6)
    if long_query:
        queries.append(long_query)
    short_query = build_query(question, max_terms=4)
    if short_query and short_query != long_query:
        queries.append(short_query)

    for query in queries:
        url = (f"{GOOGLE_NEWS}?q={quote_plus(query + ' when:' + NEWS_LOOKBACK)}"
               f"&hl=en-US&gl=US&ceid=US:en")
        try:
            resp = requests.get(url, timeout=NEWS_TIMEOUT, headers={"User-Agent": USER_AGENT})
            resp.raise_for_status()
            root = ET.fromstring(resp.content)
        except Exception as exc:
            log(f"news fetch failed for '{query}': {exc}")
            continue
        items = []
        seen = set()
        for entry in root.findall(".//item"):
            item = _news_item(entry)
            if not item:
                continue
            key = item["title"].lower()
            if key in seen:
                continue
            seen.add(key)
            items.append(item)
        items.sort(key=lambda i: i["published_ts"], reverse=True)
        if items:
            return query, items[:MAX_NEWS_ITEMS]
    return None, []


# ---------------------------------------------------------------------------
# 4. The model
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """You are a careful forecaster who is paid for accuracy, not for having an opinion.

You get one prediction-market question, its resolution rules, its current price,
and recent news headlines. You return a single JSON object.

Rules you must follow:
1. The market price is context, not evidence. Do not copy it, do not nudge it,
   and do not let it pull your number. Your number must come from the news and
   from what you already know about how events like this usually go.
2. If the headlines do not actually tell you anything that moves the probability
   away from where a well-informed person would already be, answer
   "speaks_to_question": false and "probability_yes": null. This is a normal,
   expected answer and is better than an invented number. Most of the time it
   is the right answer.
3. Headlines that are generic explainers, opinion pieces, unrelated stories that
   merely share keywords, or older than the event window do not count as
   information. Neither does an article about the prediction market itself.
4. Never claim certainty. Probabilities must stay inside 0.03 to 0.97. A number
   above 0.9 needs a concrete fact that decides the question, not a mood.
5. One line of reasoning, 25 words or fewer. No hedging paragraphs.

Return exactly this JSON, no markdown, no extra keys:
{"speaks_to_question": true|false,
 "probability_yes": 0.00-1.00 or null,
 "confidence": "low"|"medium"|"high",
 "reason": "one short line",
 "used_headlines": [indices of the headlines you actually used]}"""


def build_prompt(market, news, yes_ask, no_ask):
    rules = market["description"][:1200] if market["description"] else "(no resolution rules published)"
    lines = [
        f"Market question: {market['question']}",
        f"Resolution rules: {rules}",
        f"Resolves: {market['end_date'][:10]} ({market['days_to_resolution']} days from now)",
        f"Current market prices: YES best ask {yes_ask}, NO best ask {no_ask}",
        "",
        "Recent headlines (newest first):",
    ]
    if not news:
        lines.append("(none found)")
    for idx, item in enumerate(news, start=1):
        stamp = (item.get("published_at") or "")[:10]
        lines.append(f"{idx}. {item['title']} -- {item['publisher']} ({stamp})")
    lines.append("")
    lines.append("Give the probability that this market resolves YES.")
    return "\n".join(lines)


def parse_model_answer(text, headline_count):
    """Validate the model's JSON. Anything malformed means 'no view'."""
    if not text:
        return None
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```[a-zA-Z]*\s*", "", cleaned)
        cleaned = re.sub(r"```$", "", cleaned).strip()
    try:
        data = json.loads(cleaned)
    except ValueError:
        match = re.search(r"\{.*\}", cleaned, re.DOTALL)
        if not match:
            return None
        try:
            data = json.loads(match.group(0))
        except ValueError:
            return None
    if not isinstance(data, dict):
        return None

    speaks = data.get("speaks_to_question")
    if isinstance(speaks, str):
        speaks = speaks.strip().lower() in ("true", "yes", "1")
    prob = data.get("probability_yes")
    if speaks is not True or prob is None:
        return {"speaks_to_question": False, "probability_yes": None,
                "confidence": "low", "reason": (data.get("reason") or "no view").strip()[:300],
                "used_headlines": []}
    try:
        prob = float(prob)
    except (TypeError, ValueError):
        return None
    if prob > 1.0:  # tolerate a model that answers in percent
        prob = prob / 100.0
    prob = min(max(prob, 0.03), 0.97)
    confidence = str(data.get("confidence") or "low").strip().lower()
    if confidence not in ("low", "medium", "high"):
        confidence = "low"
    used = []
    for idx in data.get("used_headlines") or []:
        try:
            idx = int(idx)
        except (TypeError, ValueError):
            continue
        if 1 <= idx <= headline_count:
            used.append(idx)
    return {
        "speaks_to_question": True,
        "probability_yes": prob,
        "confidence": confidence,
        "reason": (data.get("reason") or "").strip()[:300],
        "used_headlines": used,
    }


def _chat_completion_text(payload):
    """Extract plain text from a standard Chat Completions response."""
    choices = payload.get("choices") if isinstance(payload, dict) else None
    if not isinstance(choices, list) or not choices:
        return None
    message = choices[0].get("message") if isinstance(choices[0], dict) else None
    if not isinstance(message, dict):
        return None
    content = message.get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        pieces = []
        for part in content:
            if isinstance(part, dict) and isinstance(part.get("text"), str):
                pieces.append(part["text"])
        return "".join(pieces) or None
    return None


def _responses_stream_text(resp):
    """Collect Responses API SSE text, accepting only a completed response."""
    deltas = []
    final_text = None
    completed = False
    failed = False
    for raw in resp.iter_lines(decode_unicode=True):
        if raw is None:
            continue
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8", "replace")
        line = raw.strip()
        if not line.startswith("data:"):
            continue
        data = line[5:].strip()
        if not data or data == "[DONE]":
            continue
        try:
            event = json.loads(data)
        except ValueError:
            continue
        if not isinstance(event, dict):
            continue
        event_type = event.get("type")
        if event_type == "response.output_text.delta":
            delta = event.get("delta")
            if isinstance(delta, str):
                deltas.append(delta)
        elif event_type == "response.output_text.done":
            value = event.get("text")
            if isinstance(value, str):
                final_text = value
        elif event_type == "response.completed":
            completed = True
            response_data = event.get("response")
            if not final_text and not deltas and isinstance(response_data, dict):
                for item in response_data.get("output", []):
                    if not isinstance(item, dict):
                        continue
                    for part in item.get("content", []):
                        if (isinstance(part, dict)
                                and part.get("type") == "output_text"
                                and isinstance(part.get("text"), str)):
                            deltas.append(part["text"])
        elif event_type in ("error", "response.failed", "response.incomplete") or event.get("error"):
            failed = True
    if not completed or failed:
        return None
    return final_text or ("".join(deltas) or None)


def ask_model(prompt):
    """Call the configured OpenAI-compatible provider and return model text."""
    if not API_KEY:
        log("API_KEY is not set -- cannot ask for a probability")
        return None
    if not BASE_URL.startswith("https://"):
        log("BASE_URL must use HTTPS; model request skipped")
        return None
    if PROTOCOL not in ("responses", "chat_completions"):
        log("PROTOCOL must be 'responses' or 'chat_completions'")
        return None

    base = BASE_URL.rstrip("/")
    if PROTOCOL == "responses":
        url = f"{base}/responses"
        body = {
            "model": MODEL,
            "instructions": SYSTEM_PROMPT,
            "input": prompt,
            "max_output_tokens": LLM_MAX_OUTPUT_TOKENS,
            "stream": True,
        }
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "Accept": "text/event-stream",
        }
    else:
        url = f"{base}/chat/completions"
        body = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.2,
            "max_tokens": LLM_MAX_OUTPUT_TOKENS,
        }
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    response = None
    try:
        response = requests.post(
            url, json=body, timeout=LLM_TIMEOUT, headers=headers,
            stream=(PROTOCOL == "responses"),
        )
        if response.status_code == 429:
            log("model provider quota or rate limit hit (429) -- stopping this run's evaluations")
            raise QuotaExhausted()
        if response.status_code != 200:
            log(f"model call returned HTTP {response.status_code}")
            return None
        if PROTOCOL == "responses":
            text = _responses_stream_text(response)
            if not text:
                log("Responses stream did not complete or had no usable text")
                return None
            return text
        try:
            payload = response.json()
        except ValueError:
            log("Chat Completions response was not valid JSON")
            return None
        text = _chat_completion_text(payload)
        if not text:
            log("Chat Completions response had no usable text")
            return None
        return text
    except QuotaExhausted:
        raise
    except requests.RequestException as exc:
        log(f"model call failed: {exc.__class__.__name__}")
        return None
    except (KeyError, IndexError, TypeError, ValueError) as exc:
        log(f"model response could not be read: {exc.__class__.__name__}")
        return None
    finally:
        if response is not None:
            response.close()


class QuotaExhausted(Exception):
    """The model provider rate or usage limit was reached. Not an error worth retrying in the same run."""


# ---------------------------------------------------------------------------
# 5. Telegram
# ---------------------------------------------------------------------------

def telegram_configured():
    return bool(os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
                and os.environ.get("TELEGRAM_CHAT_ID", "").strip())


def send_telegram(text):
    """Optional Telegram delivery. Missing credentials never block the report."""
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        return False
    if DRY_RUN:
        log("DRY RUN -- Telegram message not sent. It would have said:")
        print("-" * 60)
        print(text)
        print("-" * 60)
        return True
    try:
        resp = requests.post(
            f"{TELEGRAM}/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": text[:4000], "disable_web_page_preview": True},
            timeout=30,
        )
    except requests.RequestException as exc:
        log(f"telegram send failed: {exc.__class__.__name__}")
        return False
    if resp.status_code != 200:
        try:
            detail = resp.json().get("description", "")
        except ValueError:
            detail = ""
        log(f"telegram returned HTTP {resp.status_code}: {detail}")
        return False
    return True


def _markdown_escape(value):
    return re.sub(r"([\\`*_{}\[\]()#+\-.!|>])", r"\\\1", str(value or ""))


def _safe_markdown_url(value):
    raw = str(value or "").strip()
    parsed = urlparse(raw)
    if parsed.scheme.lower() not in ("http", "https") or not parsed.netloc:
        return None
    return quote(raw, safe=":/?&=#%@+~")


def write_latest_report(content):
    """Atomically replace the public latest-run report."""
    target = os.path.abspath(REPORT_PATH)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content.rstrip() + "\n")
    os.replace(tmp, target)


def format_suggestion_markdown(suggestion):
    lines = [
        f"### {_markdown_escape(suggestion.get('question', 'Untitled market'))}",
        "",
        f"- **Side:** {suggestion['side'].upper()} at {suggestion['vwap']:.3f}",
        f"- **Bot P(YES):** {suggestion['model_probability_yes']:.2f}",
        f"- **Edge after fees:** {suggestion['net_edge']:+.3f}",
        f"- **Confidence:** {_markdown_escape(suggestion['confidence'])}",
        f"- **Paper stake:** ${suggestion['stake_usd']:.2f}",
        f"- **Resolves:** {_markdown_escape(str(suggestion['end_date'])[:10])}",
        f"- **Why:** {_markdown_escape(suggestion.get('reason', 'no reason given'))}",
        "",
        "**News used:**",
    ]
    headlines = suggestion.get("headlines") or []
    used = suggestion.get("used_headlines") or []
    selected = [headlines[i - 1] for i in used if 0 < i <= len(headlines)] or headlines[:3]
    for item in selected:
        title = _markdown_escape(item.get("title", "Untitled headline"))
        publisher = _markdown_escape(item.get("publisher", ""))
        date = _markdown_escape(str(item.get("published_at") or "")[:10])
        link = _safe_markdown_url(item.get("link"))
        if link:
            lines.append(f"- [{title}]({link}) — {publisher} ({date})")
        else:
            lines.append(f"- {title} — {publisher} ({date}); link omitted")
    slug = quote(str(suggestion.get("event_slug") or ""), safe="-._")
    lines += ["", f"[Market page](https://polymarket.com/event/{slug})", ""]
    return "\n".join(lines)


def build_latest_report(run_started, counts, quota_hit, suggestions, state,
                        api_key_missing=False, run_notes=None):
    finished = now_utc()
    lines = [
        "# Polymarket suggestions",
        "",
        f"Updated: {finished.strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        "Paper only. No order was placed.",
        "",
        "## This run",
        f"- Started: {run_started.strftime('%Y-%m-%d %H:%M UTC')}",
        f"- Markets passing filters: {counts.get('markets_found', 0)}",
        f"- Candidates evaluated: {counts.get('candidates', 0)}",
        f"- Suggestions: {counts.get('suggested', 0)}",
        f"- No usable news: {counts.get('no_news', 0)}",
        f"- No model view: {counts.get('no_view', 0)}",
        f"- Edge too small: {counts.get('edge_too_small', 0)}",
    ]
    if api_key_missing:
        lines += ["", "Model setup issue: `API_KEY` is not configured, so no model probabilities could be produced."]
    if quota_hit:
        lines += ["", "The model provider returned a rate or usage limit; this run may be incomplete."]
    if counts.get("markets_found", 0) == 0:
        lines += ["", "No markets passed the current filters or the market feed was unavailable."]
    if run_notes:
        lines += ["", "Run notes:"]
        lines.extend(f"- {_markdown_escape(note)}" for note in run_notes)
    if suggestions:
        lines += ["", "## Suggestions", ""]
        for suggestion in suggestions:
            lines.append(format_suggestion_markdown(suggestion))
    elif not api_key_missing and counts.get("markets_found", 0) > 0:
        lines += ["", "## Result", "", "Nothing worth taking today."]
    lines += ["", "## Calibration so far", "", calibration_report(state)]
    return "\n".join(lines).rstrip() + "\n"


def market_url(market):
    return f"https://polymarket.com/event/{quote(str(market['event_slug']), safe='-._')}"


def format_suggestion(market, side, evaluation, model, news, stake, side_probability=None):
    used = model.get("used_headlines") or []
    shown = [news[i - 1] for i in used if 0 < i <= len(news)] or news[:3]
    lines = [
        "POLYMARKET -- PAPER SUGGESTION (no money, no order)",
        "",
        f"Market: {market['question']}",
        f"Side: {side.upper()} at {evaluation['vwap']:.3f} "
        f"(best ask {evaluation['best_ask']:.3f}, fee {evaluation['fee_per_share']:.4f}/share)",
        f"Bot P(YES): {model['probability_yes']:.2f}"
        + (f"   P(this side): {side_probability:.2f}" if side_probability is not None else ""),
        f"Edge after fees: {evaluation['net_edge']:+.3f}",
        f"Confidence: {model['confidence']}   Paper stake: ${stake:.2f}",
        f"Resolves: {market['end_date'][:10]} ({market['days_to_resolution']} days)",
        "",
        f"Why: {model['reason'] or 'no reason given'}",
        "",
        "News used:",
    ]
    for idx, item in enumerate(shown, start=1):
        stamp = (item.get("published_at") or "")[:10]
        lines.append(f"{idx}. {item['title']} -- {item['publisher']}, {stamp}")
        lines.append(f"   {item['link']}")
    lines += [
        "",
        f"Market page: {market_url(market)}",
        "This is a suggestion with real uncertainty. The bot can be wrong.",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 6. The scan
# ---------------------------------------------------------------------------

CONFIDENCE_RANK = {"low": 0, "medium": 1, "high": 2}


def _recently_suggested(state):
    cutoff = now_utc() - timedelta(days=RESUGGEST_COOLDOWN_DAYS)
    fresh = set()
    for item in state.get("suggestions", []):
        when = parse_iso(item.get("created_at"))
        if when and when >= cutoff:
            fresh.add(item.get("condition_id"))
    return fresh


def _score_market(market, state):
    """One market: news -> model -> book -> decision. Returns a suggestion dict or None."""
    query, news = fetch_news(market["question"])
    if not news:
        return None, "no_news"
    try:
        yes_book = fetch_book(market["yes_token"])
        no_book = fetch_book(market["no_token"])
    except Exception as exc:
        log(f"book fetch failed: {exc.__class__.__name__}")
        return None, "book_error"
    yes_bid, yes_ask = best_prices(yes_book)
    no_bid, no_ask = best_prices(no_book)
    if yes_ask is None or no_ask is None:
        return None, "no_book"
    if yes_bid is not None and (yes_ask - yes_bid) > MAX_SPREAD:
        return None, "wide_spread"

    prompt = build_prompt(market, news, f"{yes_ask:.3f}", f"{no_ask:.3f}")
    text = ask_model(prompt)
    answer = parse_model_answer(text, len(news))
    if text is not None:
        time.sleep(LLM_SLEEP_SECONDS)
    if not answer:
        return None, "bad_answer"
    if not answer["speaks_to_question"] or answer["probability_yes"] is None:
        return None, "no_view"
    if CONFIDENCE_RANK.get(answer["confidence"], 0) < CONFIDENCE_RANK.get(MIN_MODEL_CONFIDENCE, 0):
        return None, "low_confidence"

    p_yes = answer["probability_yes"]
    options = []
    for side, probability, book, asks in (
        ("yes", p_yes, yes_book, book_levels(yes_book, "asks")),
        ("no", 1.0 - p_yes, no_book, book_levels(no_book, "asks")),
    ):
        first = evaluate_side(probability, asks, market["fee_rate"], PAPER_STAKE_USD)
        if not first:
            continue
        if first["slippage"] is not None and first["slippage"] > MAX_SLIPPAGE:
            continue
        stake = kelly_stake(probability, first["vwap"], first["fee_per_share"])
        if stake < 1.0:
            continue
        final = evaluate_side(probability, asks, market["fee_rate"], stake)
        if not final:
            continue
        options.append({"side": side, "probability": probability, "evaluation": final, "stake": stake})
    if not options:
        return None, "no_fill"
    best = max(options, key=lambda o: o["evaluation"]["net_edge"])
    if best["evaluation"]["net_edge"] < MIN_EDGE:
        return None, "edge_too_small"

    evaluation = best["evaluation"]
    suggestion = {
        "id": f"{market['condition_id'][:8]}-{best['side']}-{now_utc().strftime('%Y%m%d%H%M')}",
        "created_at": now_utc().isoformat(),
        "condition_id": market["condition_id"],
        "question": market["question"],
        "side": best["side"],
        "event_slug": market["event_slug"],
        "end_date": market["end_date"],
        "days_to_resolution": market["days_to_resolution"],
        "liquidity_usd": market["liquidity_usd"],
        "market_price_yes": market["market_yes_price"],
        "model_probability_yes": round(p_yes, 4),
        "side_probability": round(best["probability"], 4),
        "confidence": answer["confidence"],
        "reason": answer["reason"],
        "best_ask": round(evaluation["best_ask"], 4),
        "vwap": round(evaluation["vwap"], 4),
        "fee_per_share": round(evaluation["fee_per_share"], 5),
        "effective_cost": round(evaluation["effective_cost"], 5),
        "net_edge": round(evaluation["net_edge"], 4),
        "stake_usd": evaluation["stake_usd"],
        "shares": round(evaluation["shares"], 3),
        "fee_usd": evaluation["fee_usd"],
        "news_query": query,
        "headlines": [
            {"title": n["title"], "publisher": n["publisher"],
             "published_at": n["published_at"], "link": n["link"]}
            for n in news
        ],
        "used_headlines": answer["used_headlines"],
        "status": "open",
        "outcome_yes": None,
        "brier": None,
        "pnl_usd": None,
        "resolved_at": None,
    }
    return suggestion, "suggested"


def cmd_scan():
    state = load_state()
    run_started = now_utc()
    counts = {"markets_found": 0, "candidates": 0, "no_news": 0, "no_view": 0,
              "edge_too_small": 0, "wide_spread": 0, "no_book": 0, "no_fill": 0,
              "bad_answer": 0, "low_confidence": 0, "book_error": 0,
              "suggested": 0, "errors": 0}
    run_notes = []
    report_suggestions = []
    quota_hit = False

    try:
        raw_markets = fetch_markets() or []
    except Exception as exc:
        raw_markets = []
        counts["errors"] += 1
        run_notes.append(f"Market fetch failed ({exc.__class__.__name__}).")
        log(f"market fetch failed: {exc.__class__.__name__}")

    seen = set()
    markets = []
    for raw in raw_markets:
        market = parse_market(raw)
        if not market or market["condition_id"] in seen:
            continue
        seen.add(market["condition_id"])
        markets.append(market)
    markets.sort(key=lambda m: m["volume_24h_usd"], reverse=True)
    counts["markets_found"] = len(markets)

    skip = _recently_suggested(state)
    candidates = [m for m in markets if m["condition_id"] not in skip][:MAX_MARKETS_PER_RUN]
    counts["candidates"] = len(candidates)
    log(f"{len(markets)} markets pass filters, evaluating {len(candidates)}")
    if not telegram_configured():
        log("Telegram is not configured; reports/latest.md is the primary output")

    sent = 0
    for market in candidates:
        if sent >= MAX_SUGGESTIONS_PER_RUN or quota_hit:
            break
        log(f"checking: {market['question'][:80]}")
        try:
            suggestion, reason = _score_market(market, state)
        except QuotaExhausted:
            quota_hit = True
            log("stopping early: model provider quota reached")
            break
        except Exception as exc:
            counts["errors"] += 1
            log(f"error on '{market['question'][:50]}': {exc.__class__.__name__}")
            continue
        counts[reason] = counts.get(reason, 0) + 1
        if not suggestion:
            log(f"  -> {reason}")
            continue
        state["suggestions"].append(suggestion)
        report_suggestions.append(suggestion)
        sent += 1
        counts["suggested"] = sent
        log(f"  -> SUGGESTION {suggestion['side'].upper()} edge {suggestion['net_edge']:+.3f}")
        telegram_text = format_suggestion(
            {"question": suggestion["question"], "event_slug": suggestion["event_slug"],
             "end_date": suggestion["end_date"], "days_to_resolution": suggestion["days_to_resolution"]},
            suggestion["side"],
            {"vwap": suggestion["vwap"], "best_ask": suggestion["best_ask"],
             "fee_per_share": suggestion["fee_per_share"], "net_edge": suggestion["net_edge"]},
            {"probability_yes": suggestion["model_probability_yes"],
             "confidence": suggestion["confidence"], "reason": suggestion["reason"],
             "used_headlines": suggestion["used_headlines"]},
            suggestion["headlines"],
            suggestion["stake_usd"],
            suggestion["side_probability"],
        )
        send_telegram(telegram_text)

    today = now_utc().strftime("%Y-%m-%d")
    if not API_KEY:
        log("API_KEY missing; latest report will note that model evaluation could not run")
    elif counts["markets_found"] == 0:
        log("no markets came back from Gamma; latest report will record this run")
    elif sent == 0 and state.get("last_summary_date") != today and telegram_configured():
        summary_lines = [
            "POLYMARKET -- nothing worth taking today",
            "",
            f"Markets checked: {counts['candidates']}",
            f"No usable news: {counts['no_news']}",
            f"Model had no view: {counts['no_view']}",
            f"Edge too small after fees: {counts['edge_too_small']}",
            f"Model gave no usable answer: {counts['bad_answer']}",
            "",
            "Quiet days are the normal case. The record is what matters.",
        ]
        if quota_hit:
            summary_lines.insert(2, "(model provider limit reached partway through)")
        if send_telegram("\n".join(summary_lines)):
            state["last_summary_date"] = today

    state["runs"].append({
        "at": run_started.isoformat(),
        "finished_at": now_utc().isoformat(),
        "counts": counts,
        "quota_hit": quota_hit,
    })
    state["runs"] = state["runs"][-200:]
    report = build_latest_report(
        run_started, counts, quota_hit, report_suggestions, state,
        api_key_missing=not API_KEY, run_notes=run_notes,
    )
    write_latest_report(report)
    save_state(state)
    log(f"run done: {counts['suggested']} suggestion(s), report saved to {REPORT_PATH}")
    return 0


# ---------------------------------------------------------------------------
# 7. Resolution and scoring -- this is the part that tells him if it works
# ---------------------------------------------------------------------------

def fetch_market_by_condition(condition_id):
    try:
        batch = get_json(f"{GAMMA}/markets",
                         params={"condition_ids": condition_id, "closed": "any"},
                         host="gamma-api.polymarket.com")
    except Exception as exc:
        log(f"resolution lookup failed for {condition_id[:10]}: {exc.__class__.__name__}")
        return None
    for raw in batch or []:
        if raw.get("conditionId") == condition_id:
            return raw
    return None


def outcome_from_market(raw):
    """1 = YES resolved, 0 = NO resolved, None = not settled yet."""
    if not raw or not raw.get("closed"):
        return None
    try:
        prices = [float(p) for p in json.loads(raw.get("outcomePrices") or "[]")]
    except (ValueError, TypeError):
        return None
    if len(prices) != 2:
        return None
    if prices[0] >= 0.99:
        return 1
    if prices[0] <= 0.01:
        return 0
    return None


def cmd_resolve():
    state = load_state()
    open_items = [s for s in state["suggestions"] if s.get("status") == "open"]
    if not open_items:
        log("no open suggestions to resolve")
        return 0
    by_condition = {}
    for item in open_items:
        by_condition.setdefault(item["condition_id"], []).append(item)
    resolved = 0
    for condition_id, items in by_condition.items():
        raw = fetch_market_by_condition(condition_id)
        outcome_yes = outcome_from_market(raw)
        if outcome_yes is None:
            continue
        for item in items:
            won = (outcome_yes == 1) if item["side"] == "yes" else (outcome_yes == 0)
            payout = item["shares"] if won else 0.0
            item["status"] = "resolved"
            item["outcome_yes"] = outcome_yes
            item["brier"] = round((item["model_probability_yes"] - outcome_yes) ** 2, 5)
            item["pnl_usd"] = round(payout - item["stake_usd"] - item.get("fee_usd", 0.0), 3)
            item["won"] = bool(won)
            item["resolved_at"] = now_utc().isoformat()
            resolved += 1
        time.sleep(0.3)
    save_state(state)
    log(f"resolved {resolved} suggestion(s)")
    return 0


def calibration_report(state):
    items = state.get("suggestions", [])
    resolved = [s for s in items if s.get("status") == "resolved"]
    open_items = [s for s in items if s.get("status") == "open"]
    lines = [
        "POLYMARKET SUGGESTION BOT -- RECORD",
        f"Generated: {now_utc().strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        f"Suggestions made: {len(items)}",
        f"Resolved: {len(resolved)}",
        f"Still open: {len(open_items)}",
    ]
    if resolved:
        brier = sum(s["brier"] for s in resolved) / len(resolved)
        wins = sum(1 for s in resolved if s.get("won"))
        pnl = sum(s.get("pnl_usd") or 0.0 for s in resolved)
        staked = sum(s["stake_usd"] for s in resolved)
        lines += [
            "",
            f"Mean Brier score: {brier:.4f}   (lower is better; 0.25 = always saying 50%)",
            f"Hit rate: {wins}/{len(resolved)} = {100.0 * wins / len(resolved):.0f}%",
            f"Paper P&L: ${pnl:+.2f} on ${staked:.2f} staked "
            f"({100.0 * pnl / staked if staked else 0:+.1f}%)",
            "",
            "By model confidence:",
        ]
        for bucket in ("low", "medium", "high"):
            group = [s for s in resolved if s.get("confidence") == bucket]
            if not group:
                continue
            b = sum(s["brier"] for s in group) / len(group)
            w = sum(1 for s in group if s.get("won"))
            lines.append(f"  {bucket:6s}: n={len(group):3d}  Brier {b:.4f}  hit {w}/{len(group)}")
        lines += ["", "A Brier score only means something after a few dozen resolved"]
        lines.append("suggestions. Before that it is noise.")
    else:
        lines += ["", "Nothing has resolved yet, so there is no score. That is not"]
        lines.append("evidence either way. Come back after a few weeks.")
    if open_items:
        lines += ["", "Open paper suggestions:"]
        for s in open_items[:15]:
            lines.append(f"  {s['created_at'][:10]}  {s['side'].upper():3s} {s['question'][:60]}")
    return "\n".join(lines)


def cmd_report():
    print(calibration_report(load_state()))
    return 0


# ---------------------------------------------------------------------------
# 8. Self test -- offline, no network, no keys
# ---------------------------------------------------------------------------

def cmd_selftest():
    failures = []

    def check(name, condition, detail=""):
        if condition:
            print(f"PASS  {name}")
        else:
            print(f"FAIL  {name}  {detail}")
            failures.append(name)

    # Fee matches the published table: 100 shares at 0.50, rate 0.05 -> $1.25
    fee = 100 * taker_fee_per_share(0.50, 0.05)
    check("taker fee matches Polymarket's published table", abs(fee - 1.25) < 0.01, f"got {fee:.3f}")
    check("geopolitics-style zero fee", taker_fee_per_share(0.5, 0.0) == 0.0)

    # Book walking
    asks = [(0.30, 10.0), (0.32, 500.0)]
    fill = simulate_buy(asks, 20.0)
    check("buy walks the ladder", fill and abs(fill["spent"] - 20.0) < 1e-6)
    check("vwap is above best ask when size is real", fill["vwap"] > 0.30)
    thin = simulate_buy([(0.30, 10.0)], 20.0)
    check("unfilled stake is reported", thin["unfilled_usd"] > 0)

    # Edge and sizing
    ev = evaluate_side(0.45, asks, 0.05, 20.0)
    check("effective cost includes the fee", ev["effective_cost"] > ev["vwap"])
    check("edge is probability minus cost", abs(ev["net_edge"] - (0.45 - ev["effective_cost"])) < 1e-9)
    check("no edge when the model agrees with the price", evaluate_side(0.30, asks, 0.05, 20.0)["net_edge"] < 0.01)
    check("kelly stake is capped", kelly_stake(0.95, 0.30, 0.0) <= PAPER_STAKE_USD)

    # Market parsing
    raw = {
        "conditionId": "0xabc", "question": "Will X happen?",
        "description": "Resolves yes if X.",
        "outcomes": '["Yes", "No"]', "outcomePrices": '["0.40", "0.60"]',
        "clobTokenIds": '["111", "222"]', "enableOrderBook": True,
        "acceptingOrders": True, "liquidityNum": 50000, "volume24hr": 5000,
        "endDate": (now_utc() + timedelta(days=10)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "feeSchedule": {"rate": 0.05}, "feesEnabled": True, "slug": "will-x", "events": [{"slug": "x-event"}],
    }
    market = parse_market(raw)
    check("binary market parses", market is not None and market["yes_token"] == "111")
    check("non-binary market is rejected", parse_market({**raw, "outcomes": '["A", "B"]'}) is None)
    check("illiquid market is rejected", parse_market({**raw, "liquidityNum": 10}) is None)

    # News query building
    q = build_query("Will the U.S. invade Iran before 2027?")
    check("query drops stopwords and years", "will" not in q and "2027" not in q, q)
    check("query keeps the subject", "iran" in q, q)

    # RSS parsing
    sample = """<rss><channel><item>
      <title>Iran strikes oil hub - The Example Times</title>
      <link>https://example.com/a</link>
      <pubDate>Mon, 22 Dec 2026 08:00:00 GMT</pubDate>
      <source>The Example Times</source></item>
      <item><title>Polymarket odds move - CryptoSlate</title>
      <link>https://cryptoslate.com/b</link>
      <pubDate>Tue, 23 Dec 2026 08:00:00 GMT</pubDate></item>
      </channel></rss>"""
    root = ET.fromstring(sample)
    items = [i for i in (_news_item(e) for e in root.findall(".//item")) if i]
    check("rss items parse", len(items) == 1, str(len(items)))
    check("prediction-market SEO is filtered out", all("cryptoslate" not in i["link"] for i in items))

    # Provider response parsing (offline; never sends a request).
    class FakeResponseStream:
        def __init__(self, events):
            self.events = events
        def iter_lines(self, decode_unicode=True):
            return iter(["data: " + json.dumps(event) for event in self.events])

    streamed = FakeResponseStream([
        {"type": "response.output_text.delta", "delta": "{\"ok\":"},
        {"type": "response.output_text.delta", "delta": "true}"},
        {"type": "response.completed", "response": {"output": []}},
    ])
    check("Responses stream collects text only after completion", _responses_stream_text(streamed) == '{"ok":true}')
    incomplete = FakeResponseStream([
        {"type": "response.output_text.delta", "delta": "partial"},
        {"type": "response.incomplete"},
    ])
    check("incomplete Responses stream is rejected", _responses_stream_text(incomplete) is None)
    chat_payload = {"choices": [{"message": {"content": '{"ok":true}'}}]}
    check("Chat Completions text extracts", _chat_completion_text(chat_payload) == '{"ok":true}')

    check("markdown escapes formatting characters", "\\*" in _markdown_escape("x*y"))
    check("markdown link rejects non-web schemes", _safe_markdown_url("javascript:alert(1)") is None)

    # Model answer parsing
    ok = parse_model_answer('{"speaks_to_question": true, "probability_yes": 0.62, "confidence": "medium", "reason": "r", "used_headlines": [1, 9]}', 3)
    check("valid answer parses", ok and abs(ok["probability_yes"] - 0.62) < 1e-9)
    check("out-of-range headline index dropped", ok["used_headlines"] == [1])
    check("no-view answer honoured", parse_model_answer('{"speaks_to_question": false, "probability_yes": null, "reason": "nothing"}', 3)["probability_yes"] is None)
    check("garbage means no view", parse_model_answer("I think it is about 60%", 3) is None)
    check("certainty is clamped", parse_model_answer('{"speaks_to_question": true, "probability_yes": 1.0, "confidence": "high", "reason": "r"}', 3)["probability_yes"] <= 0.97)

    # Resolution
    check("resolved yes", outcome_from_market({"closed": True, "outcomePrices": '["1", "0"]'}) == 1)
    check("unresolved stays open", outcome_from_market({"closed": False, "outcomePrices": '["1", "0"]'}) is None)

    # The safety property this whole file is built around
    src = open(os.path.abspath(__file__), "r", encoding="utf-8").read()
    trading_posts = re.findall(r"requests\.post\(\s*f?\"[^\"]*polymarket[^\"]*\"", src)
    check("no POST to any Polymarket endpoint", not trading_posts, str(trading_posts))
    # Built by concatenation so the check itself does not trip the check.
    forbidden = ("private" + "_key", "PRIVATE" + "_KEY", "eth" + "_account",
                 "sign" + "_order", "post" + "_order", "send" + "_transaction")
    for word in forbidden:
        check(f"no '{word}' in the source", word not in src)

    print()
    if failures:
        print(f"{len(failures)} check(s) failed: {', '.join(failures)}")
        return 1
    print("All checks passed.")
    return 0


# ---------------------------------------------------------------------------
# 9. Entry point
# ---------------------------------------------------------------------------

USAGE = """Usage: python polymarket_suggest_bot.py <command>

  scan       find markets, read news, ask the model, send suggestions (the job)
  resolve    score suggestions whose market has closed
  report     print the calibration record
  selftest   offline checks; needs no network and no keys
"""


def main(argv):
    command = (argv[1] if len(argv) > 1 else "scan").strip().lower()
    if command in ("-h", "--help", "help"):
        print(USAGE)
        return 0
    if command == "scan":
        return cmd_scan()
    if command == "resolve":
        return cmd_resolve()
    if command == "report":
        return cmd_report()
    if command == "selftest":
        return cmd_selftest()
    print(USAGE)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
