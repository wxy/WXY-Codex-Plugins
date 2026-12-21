# Model Witness · desktop feasibility probe

Can an external observer recover the model reported for every request in an existing Codex desktop session? **The observed interfaces leave gaps.** On a real desktop session the probe saw sampling starts without any independent model comparisons. A controlled server produced both comparisons and reroute events, with gaps and duplicates even when every response supplied a model name.

This is a standalone, read-only experiment for Codex CLI `0.178.0-alpha.5`. It requires Python 3.10+ with SQLite. It does not register a plugin, change logging, connect to the network or attach to a running process.

## Run

Run from the repository root. Inside a local Codex task, use its thread ID to limit observation to that thread.

```sh
python3 experiments/model-witness/watch.py --thread "$CODEX_THREAD_ID" --seconds 60
```

From a terminal, supply a local thread UUID or explicitly choose all local diagnostic records. The all-threads mode also counts outgoing reroute notifications without a thread ID.

```sh
python3 experiments/model-witness/watch.py --all --seconds 60
python3 experiments/model-witness/watch.py --all --replay
```

The probe uses `CODEX_HOME` or `~/.codex`. Live mode starts at the current end of each source. Replay reads retained records once. The tool prints JSON Lines to stdout. In thread mode it scans the local transcript to count usage entries. It never outputs prompts, tool arguments, response text, full log lines, or session identifiers. Model names and times can still be sensitive.

## Reading the evidence

| Event | Meaning |
| --- | --- |
| `watching` | A nonzero `ignore_triggers` flags SQLite triggers containing `RAISE(IGNORE)`. A local policy can suppress diagnostic writes. The probe leaves it in place. |
| `sampling` | The client entered a sampling attempt with the indicated model. The sample number is local to this run. |
| `comparison` | Codex logged the requested and reported names. The probe groups this line with the latest observed start in the same process, thread, turn and requested model. Missing starts yield a null sample. This is a best-effort association. |
| `model/rerouted` | The App Server logged an outgoing notification. The observed diagnostic line lacked the thread, turn and model pair. Only `--all` counts it. |
| `usage` | A local usage record, independent of the diagnostic stream. Its model comes from client selection. |
| `summary` | `starts_with_comparison` counts distinct observed starts. `comparisons` counts individual log messages. A null counter means the source was outside the selected scope. |

Treat every uncovered request as unknown. A sampling start can fail, retry, or lack a comparison. Diagnostics can arrive in batches or be discarded. The streams have different clocks and no shared per-response ID in the comparison line. Neither matching names nor the absence of a warning proves which weights executed. A different name alone does not establish a downgrade.

## Verification · 2026-12-21

Tested with macOS arm64 and Python 3.14.6. A separate loopback Responses server ran against the desktop-bundled CLI with isolated `HOME`, `CODEX_HOME` and `TMPDIR`. Start `codex app-server --listen stdio://` with that provider, `wire_api="responses"`, WebSockets disabled and no API credentials. Initialize over stdio, start a non-ephemeral thread, then run the watcher above before sending `turn/start` calls. For each request return an SSE stream with a unique response ID, an output item and a completed response with usage. Compare the observer to the live JSON-RPC stream, allowing time for diagnostic writes.

| Input | Result |
| --- | --- |
| Five separate turns with matching, different, absent, different via event headers, then matching `openai-model` metadata | 5 starts, 4 covered, 2 mismatches, 2 outgoing notifications in all-threads mode. All 5 usage records retained the selected model. |
| Three requests in one turn, with two successful dynamic tool calls. Headers reported B, C, then the requested model A. | 3 starts, one comparison and one notification for A → B. |
| The same name in both the HTTP header and event headers | 2 comparisons associated with 1 start. |
| Only `response.model` in the completed response body, without model headers | 1 start and no comparison or notification. |

The existing desktop was observed independently. Even with permission to sample a narrow set of live diagnostics, the session yielded no model comparisons. There was no independently confirmed production reroute. The mock establishes client behavior only. The available evidence does not support continuous per-request verification on desktop.

## Relevant implementation

- [Sampling starts](https://github.com/openai/codex/blob/rust-v0.178.0-alpha.5/codex-rs/core/src/session/turn.rs#L3345-L3388) and [suppression after a mismatch](https://github.com/openai/codex/blob/rust-v0.178.0-alpha.5/codex-rs/core/src/session/turn.rs#L3941-L3953)
- [Model comparisons](https://github.com/openai/codex/blob/rust-v0.178.0-alpha.5/codex-rs/core/src/session/mod.rs#L5347-L5385) and [the local usage model](https://github.com/openai/codex/blob/rust-v0.178.0-alpha.5/codex-rs/protocol/src/protocol.rs#L2673-L2684)
- [Diagnostic batching](https://github.com/openai/codex/blob/rust-v0.178.0-alpha.5/codex-rs/state/src/log_db.rs#L56-L64) and [App Server events](https://learn.chatgpt.com/docs/app-server#turn-events)
