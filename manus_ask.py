#!/usr/bin/env python3
"""Ask Manus one question and print its answer. Standard library only.

    python manus_ask.py "Is this market overpriced at 62%?"
    python manus_ask.py "Is this market overpriced?" --context "$(cat notes.md)"
    echo "Is this market overpriced?" | python manus_ask.py

The answer is the only thing written to stdout, so a caller can pipe it
straight into a decision. Progress, the task id and the credit cost go to
stderr. Exit status is 0 only when an answer was printed, 2 when the question
or the key is missing, 1 for any API, timeout or error-message failure.

The key comes from MANUS_API_KEY (the repo secret of the same name in Actions,
or MANUS_API_KEY_FILE for a file holding it). MANUS_API_BASE overrides the API
endpoint and exists for tests.

One quirk drives the polling below. A Manus task can finish its answer and
never report a terminal status, so waiting for `stopped` or `waiting` can hang
forever. This waits for an assistant message with content instead, and only
uses the status to decide when an answer is certainly final.
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API_BASE = os.environ.get("MANUS_API_BASE", "https://api.manus.ai/v2").rstrip("/")

# A task.create that takes longer than this has bigger problems than the call.
CREATE_TIMEOUT = 60
# Each listMessages poll is a cheap read; a slow one is retried, not fatal.
POLL_TIMEOUT = 45

# Statuses that mean the agent has finished with this turn. Anything else may
# still be working, which is why content, not status, ends the wait.
FINAL_STATUSES = {"stopped", "completed", "finished", "error", "failed"}


class ManusError(Exception):
    """Anything that should stop the run with a message and a non-zero exit."""


def api_key():
    key = (os.environ.get("MANUS_API_KEY") or "").strip()
    if key:
        return key
    path = (os.environ.get("MANUS_API_KEY_FILE") or "").strip()
    if path:
        try:
            with open(path, "r", encoding="utf-8") as handle:
                key = handle.read().strip()
        except OSError as exc:
            raise ManusError("cannot read MANUS_API_KEY_FILE %s: %s" % (path, exc))
        if key:
            return key
    raise ManusError(
        "MANUS_API_KEY is not set. In Actions it comes from the repo secret; "
        "locally export it or point MANUS_API_KEY_FILE at a file holding it."
    )


def call(method, path, key, payload=None, params=None, timeout=CREATE_TIMEOUT):
    """One API call. Returns the decoded JSON body; raises ManusError otherwise."""
    url = API_BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = {"x-manus-api-key": key, "Accept": "application/json"}
    body = None
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = ""
        if exc.fp is not None:
            detail = exc.read().decode("utf-8", "replace").strip()[:400]
        raise ManusError("%s %s -> HTTP %s %s" % (method, path, exc.code, detail))
    except (urllib.error.URLError, OSError) as exc:
        raise ManusError("%s %s -> %s" % (method, path, exc))
    try:
        data = json.loads(raw)
    except ValueError:
        raise ManusError("%s %s -> response was not JSON: %s" % (method, path, raw[:200]))
    if not isinstance(data, dict):
        raise ManusError("%s %s -> unexpected response shape" % (method, path))
    if data.get("ok") is False:
        error = data.get("error") or {}
        raise ManusError(
            "%s %s -> %s: %s"
            % (
                method,
                path,
                error.get("code", "error"),
                error.get("message", "no message"),
            )
        )
    return data


def read_with_retry(method, path, key, params, attempts=3):
    """GETs with a short backoff: a rate limit or a blip should not lose a task."""
    delay = 5
    last = None
    for attempt in range(attempts):
        try:
            return call(method, path, key, params=params, timeout=POLL_TIMEOUT)
        except ManusError as exc:
            last = exc
            text = str(exc)
            retryable = "HTTP 429" in text or "HTTP 5" in text or "-> <urlopen" in text
            if not retryable or attempt == attempts - 1:
                raise
            time.sleep(delay)
            delay *= 3
    raise last


def create_task(key, prompt):
    data = call(
        "POST",
        "/task.create",
        key,
        payload={
            "message": {
                "content": [{"type": "text", "text": prompt, "visibility": "visible"}]
            }
        },
    )
    task_id = (data.get("task_id") or "").strip()
    if not task_id:
        raise ManusError("task.create returned no task_id")
    return task_id, (data.get("task_url") or "").strip()


def list_messages(key, task_id):
    return read_with_retry(
        "GET",
        "/task.listMessages",
        key,
        {"task_id": task_id, "order": "desc", "limit": 100},
    )


def task_detail(key, task_id):
    """Status and credit cost. A missing detail must not lose a good answer."""
    try:
        return read_with_retry("GET", "/task.detail", key, {"task_id": task_id})
    except ManusError as exc:
        log("could not read task detail: %s" % exc)
        return {}


def scan(messages):
    """Newest assistant text, newest status, and any error, from one page.

    The page is newest-first, so the first non-empty assistant message is the
    current answer and the first status_update is the current state.
    """
    answer = None
    status = None
    waiting = None
    error = None
    for message in messages:
        kind = message.get("type")
        if kind == "assistant_message" and answer is None:
            content = (message.get("assistant_message") or {}).get("content") or ""
            if content.strip():
                answer = content.strip()
        elif kind == "status_update" and status is None:
            update = message.get("status_update") or {}
            status = (update.get("agent_status") or "").strip() or None
            if status == "waiting":
                waiting = update
        elif kind == "error_message" and error is None:
            error = ((message.get("error_message") or {}).get("content") or "").strip() or "task error"
    return answer, status, waiting, error


def wait_for_answer(key, task_id, timeout, interval, settle_polls):
    """Poll until an assistant message carries content and has stopped changing."""
    deadline = time.monotonic() + timeout
    answer = None
    unchanged = 0
    last_status = None
    while True:
        if time.monotonic() > deadline:
            if answer:
                log("timed out after %ss but the last answer is complete enough to print" % timeout)
                return answer
            raise ManusError("no answer within %ss" % timeout)
        page = list_messages(key, task_id)
        newest, status, waiting, error = scan(page.get("messages") or [])
        if status:
            last_status = status
        if error:
            raise ManusError("Manus reported an error: %s" % error)
        if newest is not None:
            if newest == answer:
                unchanged += 1
            else:
                answer = newest
                unchanged = 0
            if last_status in FINAL_STATUSES or unchanged >= settle_polls:
                return answer
        elif waiting is not None and answer is None:
            description = (waiting.get("status_detail") or {}).get("waiting_description") or ""
            raise ManusError(
                "Manus is waiting for a follow-up instead of answering%s"
                % (": " + description.strip() if description.strip() else "")
            )
        time.sleep(interval)


def log(message):
    sys.stderr.write("manus_ask: %s\n" % message)
    sys.stderr.flush()


def build_prompt(question, context):
    question = (question or "").strip()
    if not question:
        raise ManusError("no question: pass one as an argument or on stdin")
    context = (context or "").strip()
    if context:
        return "Context:\n%s\n\nQuestion:\n%s" % (context, question)
    return question


def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Ask Manus a question and print the answer.",
    )
    parser.add_argument("question", nargs="?", help="the question; omit to read it from stdin")
    parser.add_argument("--context", help="extra context placed above the question")
    parser.add_argument("--context-file", help="file whose contents are used as the context")
    parser.add_argument("--timeout", type=float, default=600.0, help="seconds to wait for an answer (default 600)")
    parser.add_argument("--poll-interval", type=float, default=3.0, help="seconds between polls (default 3)")
    parser.add_argument(
        "--settle-polls",
        type=int,
        default=2,
        help="polls with no change before an answer is treated as final (default 2)",
    )
    parser.add_argument("--json", action="store_true", help="print a JSON object instead of the answer text")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        key = api_key()
        context = args.context or ""
        if args.context_file:
            with open(args.context_file, "r", encoding="utf-8") as handle:
                file_context = handle.read()
            context = (context + "\n" + file_context).strip() if context else file_context
        question = args.question
        if question is None:
            if sys.stdin is None or sys.stdin.isatty():
                raise ManusError("no question: pass one as an argument or pipe it on stdin")
            question = sys.stdin.read()
        prompt = build_prompt(question, context)
        task_id, task_url = create_task(key, prompt)
        log("task %s created" % task_id)
        answer = wait_for_answer(
            key, task_id, args.timeout, args.poll_interval, max(0, args.settle_polls)
        )
        detail = task_detail(key, task_id)
        task = detail.get("task") or {}
        credits = task.get("credit_usage")
        log(
            "done: task %s%s%s"
            % (
                task_id,
                ", %s credits" % credits if credits is not None else "",
                ", %s" % (task_url or task.get("task_url")) if (task_url or task.get("task_url")) else "",
            )
        )
        if args.json:
            print(
                json.dumps(
                    {
                        "answer": answer,
                        "task_id": task_id,
                        "task_url": task_url or task.get("task_url") or "",
                        "credit_usage": credits,
                    },
                    ensure_ascii=False,
                )
            )
        else:
            print(answer)
        return 0
    except ManusError as exc:
        log("failed: %s" % exc)
        return 1 if "no question" not in str(exc) and "MANUS_API_KEY is not set" not in str(exc) else 2
    except KeyboardInterrupt:
        log("interrupted")
        return 130


if __name__ == "__main__":
    sys.exit(main())
