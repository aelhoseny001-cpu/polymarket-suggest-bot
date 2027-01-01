#!/usr/bin/env python3
"""Ask Manus one question and print its answer. Standard library only.

    python manus_ask.py "Is this market overpriced at 62%?"
    python manus_ask.py "Is this market overpriced?" --context "$(cat notes.md)"
    python manus_ask.py "Review the attached packet." --attach packet.md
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


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse a redirect on an API call instead of following it.

    The key travels in a request header. urllib carries every header over to the
    address a redirect names, so a 302 from the API to any other host would hand
    that host the key. A redirect here is not a shorter address for the same API;
    it is the one response that must not be followed. The file upload below is a
    separate case: it carries no key, and a presigned URL is allowed to move.
    """

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ManusError(
            "%s -> refused a %s redirect to %s"
            % (getattr(req, "full_url", "?"), code, newurl))


_OPENER = urllib.request.build_opener(_NoRedirect)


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
        with _OPENER.open(request, timeout=timeout) as response:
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


def create_task(key, prompt, file_ids=None):
    content = [{"type": "text", "text": prompt, "visibility": "visible"}]
    for file_id in file_ids or []:
        content.append({"type": "file", "file_id": file_id})
    data = call("POST", "/task.create", key, payload={"message": {"content": content}})
    task_id = (data.get("task_id") or "").strip()
    if not task_id:
        raise ManusError("task.create returned no task_id")
    return task_id, (data.get("task_url") or "").strip()


def upload_file(key, path):
    """Upload one file and return its id, for a File content part.

    A task message carries at most about 5,000 tokens of text, so anything
    bigger than a short note has to travel as an attachment: file.upload makes
    a record and a presigned URL, the bytes go to that URL with a PUT, and the
    returned id is what task.create takes.
    """
    try:
        with open(path, "rb") as handle:
            payload = handle.read()
    except OSError as exc:
        raise ManusError("cannot read %s: %s" % (path, exc))
    data = call("POST", "/file.upload", key, payload={"filename": os.path.basename(path)})
    record = data.get("file") or {}
    file_id = (record.get("id") or "").strip()
    upload_url = (data.get("upload_url") or "").strip()
    if not file_id or not upload_url:
        raise ManusError("file.upload returned no file id or upload url")
    # The upload address comes back inside the API's own response, so it is not
    # ours to trust with a scheme. urllib opens file://, ftp:// and plain http
    # just as happily as https, and this request carries the file's bytes. A
    # presigned URL is allowed to live on another host, so the host is not
    # checked here; the scheme is.
    parsed_upload = urllib.parse.urlsplit(upload_url)
    if parsed_upload.scheme != "https" or not parsed_upload.hostname:
        raise ManusError("file.upload returned an upload url that is not https")
    request = urllib.request.Request(upload_url, data=payload, method="PUT")
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            response.read()
    except urllib.error.HTTPError as exc:
        raise ManusError("uploading %s -> HTTP %s" % (path, exc.code))
    except (urllib.error.URLError, OSError) as exc:
        raise ManusError("uploading %s -> %s" % (path, exc))
    return file_id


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


def wait_for_answer(key, task_id, timeout, interval, settle_seconds):
    """Poll until the task is finished and an assistant message carries content.

    Two things stop a naive wait from working, both seen in testing. The first
    assistant message is usually a one-line plan ("I'll review the packet..."),
    so the first content is not the answer. And a task that has finished can
    keep reporting "running", so a final status is not guaranteed either.

    So: wait for a final status before printing, and if the status never
    settles, print once the newest answer has been unchanged for
    settle_seconds. Returns (answer, credit_usage).
    """
    deadline = time.monotonic() + timeout
    answer = None
    answer_at = None
    status = None
    credits = None
    finished_at = None
    while True:
        now = time.monotonic()
        if now > deadline:
            if answer:
                log(
                    "timed out after %ss; printing the newest answer, which may be incomplete"
                    % timeout
                )
                return answer, credits
            raise ManusError("no answer within %ss (task %s)" % (timeout, task_id))
        page = list_messages(key, task_id)
        newest, event_status, waiting, error = scan(page.get("messages") or [])
        if error:
            raise ManusError("Manus reported an error: %s" % error)
        if event_status:
            status = event_status
        detail = task_detail(key, task_id)
        task = detail.get("task") or {}
        detail_status = (task.get("status") or "").strip() or None
        if detail_status:
            status = detail_status
        if task.get("credit_usage") is not None:
            credits = task.get("credit_usage")
        if newest is not None and newest != answer:
            answer = newest
            answer_at = now
        if answer and status in FINAL_STATUSES:
            return answer, credits
        if answer and answer_at is not None and now - answer_at >= settle_seconds:
            log(
                "status stayed %r but the answer has not changed for %ss; printing it"
                % (status, settle_seconds)
            )
            return answer, credits
        if status in FINAL_STATUSES:
            if finished_at is None:
                finished_at = now
            elif now - finished_at > 30:
                raise ManusError("task finished with no answer text")
        elif waiting is not None and answer is None and status == "waiting":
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
    parser.add_argument(
        "--attach",
        action="append",
        default=[],
        metavar="PATH",
        help="file to upload and attach to the task; repeat for more. Use this for "
        "anything long, because the message text is capped near 5,000 tokens",
    )
    parser.add_argument("--timeout", type=float, default=600.0, help="seconds to wait for an answer (default 600)")
    parser.add_argument("--poll-interval", type=float, default=3.0, help="seconds between polls (default 3)")
    parser.add_argument(
        "--settle-seconds",
        type=float,
        default=120.0,
        help="seconds an unchanged answer may sit without a final status before it is "
        "printed anyway (default 120)",
    )
    parser.add_argument("--json", action="store_true", help="print a JSON object instead of the answer text")
    parser.add_argument(
        "--task-id",
        help="poll an existing task instead of creating one; use it to pick up a task "
        "whose first run was cut off",
    )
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
        task_url = ""
        if args.task_id:
            task_id = args.task_id.strip()
            log("resuming task %s" % task_id)
        else:
            prompt = build_prompt(question, context)
            file_ids = []
            for path in args.attach:
                file_id = upload_file(key, path)
                log("attached %s as %s" % (path, file_id))
                file_ids.append(file_id)
            task_id, task_url = create_task(key, prompt, file_ids)
            log("task %s created" % task_id)
        answer, credits = wait_for_answer(
            key, task_id, args.timeout, args.poll_interval, max(0.0, args.settle_seconds)
        )
        task = task_detail(key, task_id).get("task") or {}
        if task.get("credit_usage") is not None:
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
