#!/usr/bin/env python3
"""Watch Codex model evidence locally. Requires Python 3.10+ and no packages."""

import argparse
import json
import os
from pathlib import Path
import re
import sqlite3
import time
from uuid import UUID


# Keep only the sampling span and the beginning of its diagnostic message.
# The rest of feedback_tags may contain unrelated configuration.
ROWS = """
SELECT id, ts, ts_nanos, process_uuid, thread_id, target,
       CASE WHEN target = 'codex_app_server::outgoing_message' THEN ''
            ELSE substr(feedback_log_body,
                        instr(feedback_log_body, 'try_run_sampling_request{'), 340)
       END
FROM logs
WHERE id > ? AND id <= ? AND (? IS NULL OR thread_id = ?) AND (
    (target = 'feedback_tags' AND module_path = 'codex_core::session::turn'
     AND feedback_log_body LIKE '%}: model="%')
 OR (target = 'codex_core::session' AND feedback_log_body LIKE '%}: server reported model %')
 OR (target = 'codex_app_server::outgoing_message'
     AND feedback_log_body GLOB 'app-server event: model/rerouted targeted_connections=*')
)
ORDER BY id
"""
SPAN = re.compile(r'try_run_sampling_request\{turn_id=([0-9a-f-]+) model=([a-zA-Z0-9./:_-]+)\}: ')
REPORT = re.compile(r'server reported model ([a-zA-Z0-9./:_-]+) '
                    r'(?:\(matches requested model\)|while requested model was \S+)$')


def emit(event, **fields):
    print(json.dumps({"event": event, **fields}), flush=True)


def read_db(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, isolation_level=None)


def watch(args):
    home = Path(os.environ.get("CODEX_HOME", "~/.codex")).expanduser()
    db = read_db(home / "logs_2.sqlite")
    thread = str(args.thread) if args.thread else None
    rollout = None
    if thread:
        state = read_db(home / "state_5.sqlite")
        row = state.execute("SELECT rollout_path FROM threads WHERE id = ?", (thread,)).fetchone()
        state.close()
        if not row:
            raise SystemExit("Thread not found in local state")
        rollout = open(row[0], "rb")
        if not args.replay:
            rollout.seek(0, os.SEEK_END)

    def latest_id():
        return db.execute("SELECT coalesce(max(id), 0) FROM logs").fetchone()[0]

    cursor = 0 if args.replay else latest_id()
    ignores = db.execute("""SELECT count(*) FROM sqlite_schema WHERE type='trigger'
                         AND tbl_name='logs' AND upper(sql) LIKE '%RAISE(IGNORE)%'""").fetchone()[0]
    emit("watching", scope="thread" if thread else "all", ignore_triggers=ignores,
         replay=args.replay)
    # A log span identifies a turn, not a response. Group observations by
    # consecutive sampling starts in the same process, thread and turn.
    active = {}
    observed = set()
    starts = reports = mismatches = notifications = usages = 0
    until = time.monotonic() + args.seconds
    while True:
        end = latest_id()
        if end > cursor:
            for _, sec, ns, process, tid, target, body in db.execute(ROWS, (cursor, end, thread, thread)):
                when = sec * 1000 + ns // 1_000_000
                timing = {"ts_ms": when}
                if not args.replay:
                    timing["delay_ms"] = time.time_ns() // 1_000_000 - when
                if target == "codex_app_server::outgoing_message":
                    # This log has no thread or turn. Never infer those from proximity.
                    notifications += 1
                    emit("model/rerouted", scope="unattributed", **timing)
                    continue
                span = SPAN.match(body)
                if not span:
                    continue
                turn, requested = span.groups()
                key = process, tid, turn, requested
                message = body[span.end():]
                if target == "feedback_tags" and message.startswith('model="'):
                    starts += 1
                    active[key] = starts
                    emit("sampling", sample=starts, requested=requested, **timing)
                elif target == "codex_core::session" and (match := REPORT.fullmatch(message)):
                    sample = active.get(key)
                    if sample is not None:
                        observed.add(sample)
                    reported = match[1]
                    different = requested.lower() != reported.lower()
                    reports += 1
                    mismatches += different
                    emit("comparison", sample=sample, requested=requested, reported=reported,
                         different=different, **timing)
            cursor = end

        # This independent counter is a local baseline, never a server attestation.
        if rollout:
            while True:
                pos = rollout.tell()
                line = rollout.readline()
                if not line.endswith(b"\n"):
                    rollout.seek(pos)
                    break
                if b'"token_usage_record"' not in line[:140]:
                    continue
                obj = json.loads(line)
                if obj["type"] == "token_usage_record" and obj["payload"]["thread_id"] == thread:
                    usages += 1
                    emit("usage", recorded_model=obj["payload"].get("model"), time=obj["timestamp"])
        if args.replay or time.monotonic() >= until:
            break
        time.sleep(0.25)

    emit("summary", sampling_starts=starts, starts_with_comparison=len(observed),
         comparisons=reports, mismatches=mismatches,
         unattributed_notifications=notifications if not thread else None,
         local_usage_records=usages if thread else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--thread", type=UUID, help="Limit to a local thread and count its usage records")
    scope.add_argument("--all", action="store_true", help="Read diagnostic metadata across local threads")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--seconds", type=int, default=60, help="Observation window in seconds (default 60)")
    mode.add_argument("--replay", action="store_true", help="Read retained evidence once, including older records")
    watch(parser.parse_args())
