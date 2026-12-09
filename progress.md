# Progress — u-makoyo-del-the-one-sentence-debugging-rule-b76110ed

## Chosen rule (85 characters)

> When a fix changes nothing, verify the code you edited is the code that actually ran.

## Why it beats generic advice — per judge criterion

1. **On-subject:** one sentence of debugging guidance for developers and AI coding agents, aimed at finding and fixing bugs faster.
2. **Specific, real trap:** the "fix changes nothing" moment — the code that ran was a stale build, a cached deploy, a different copy of the file, or a process never restarted. Not general advice; one named failure mode every developer has hit.
3. **Concrete, same-day move:** verify the running code matches the edited code — print a marker, check the build hash, restart the process. A developer can apply it the moment a fix appears to do nothing.
4. **Crisp and memorable:** 85 characters, one sentence, plain words, easy to recall mid-debug. Shorter is better on the tie-break, and 85 bytes is comfortably short.
5. **High-leverage:** it stops hours of debugging the wrong thing (re-checking logic that was never the problem) with a single cheap check.

Revision history: first draft used "check whether the code you edited is the code that actually ran" (91 chars); tightened to "verify" (85 chars) in a second edit, and the asserts were strengthened at the same time (no double spaces, trimmed).

## Local verification (2026-12-09)

- `MAKEFUN_OUTPUT_DIR=/tmp/debugging-rule-out python3 main.py` run twice: entry.txt byte-identical both runs.
- Default path run (`python3 main.py`, writes `/output/entry.txt`): same content, same hash.
- sha256 of entry.txt: `c976b1b899c3431c8b2f5cf384fe2d4cc37589ce25007ed8f80b6dc85006c70d`
- entry.txt: 85 characters, exactly 1 terminal period, 0 newlines, trimmed.
- main.py asserts (1–200 chars, exactly one period, no double spaces, single line, trimmed) all pass.
- Python standard library only. No repo created, no bundle, no submit — parent handles the pipeline.
