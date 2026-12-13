# Evals: the cold tests as files

The cold tests of `references/agent-models.md` (prompt test, dialogue test, intake test) plus the sequence-fit test of issue #57 (eval 4, fixture `HARBOURLINE`) in the evaluation shape of Anthropic's skill-authoring best practices: one entry per test with `query`, `files` and `expected_behavior`. `fixtures/` holds the fictional project frames the first two tests read as their bible; `SALTLINE` (technique A) and `WHEELHOUSE` (technique B) exist only here. This folder is repo-only: `.github/workflows/release.yml` excludes it from the `.skill` package.

Eval 5 reuses HARBOURLINE for geography and lighting (#64). Its five synthetic PNGs are flat RGB patches. They test measurement only. The board and roll descriptions supply the spatial evidence. Run with Python 3 and ffmpeg on PATH and read-only shell access for the measurement.

Evals 6–10 check the B7 plan, waiver, reverse projection, counted action and background cast. Evals 11–13 test cut verdicts with supplied measurements, including a positive control for an explicitly directed jump. Eval 14 exercises recurring dialogue coverage at an edge. Eval 15 checks the still gate after a camera change. These are independent sessions. The supplied scores test decisions only. Verify the actual ch. 19 command separately on known frame pairs.

## Harness

Every query opens with the harness sentence of `agent-models.md`, verbatim. Keep that wording identical across models and runs: a sentence such as "the director cannot answer" switches the agent to the ASSUMED path of the interaction contract and tests something else. A fresh agent gets only the query; it reads the skill from the working directory, not from an installed copy.

## Run

Claude, read-only, lean session (the model alias picks the latest version; the stream log records every file read):

```bash
claude -p "$(jq -r '.evals[0].query' evals/evals.json)" --model sonnet \
  --tools Read,Glob,Grep --setting-sources project --strict-mcp-config \
  --no-session-persistence --verbose --output-format stream-json > ../eval-1-sonnet.jsonl
```

Codex (GPT), read-only, from the repo root; the run log records every `sed -n` call:

```bash
timeout 900 codex exec "$(jq -r '.evals[0].query' evals/evals.json)" --sandbox read-only --ephemeral \
  --model gpt-5.6-sol -c model_reasoning_effort=medium -o ../eval-1-sol.md < /dev/null > ../eval-1-sol.log 2>&1
```

In a Claude Code session whose shell CLI is not logged in (Desktop or SDK-hosted sessions authenticate through the host, and a nested `claude -p` then fails with an expired OAuth session), run the query as a native subagent with a model override instead: give it the query, the absolute path of the skill checkout and the instruction to use only Read, Glob and Grep; its transcript lands in the session's `tasks/` folder and yields the same read log with the jq filter below.

Pull the delivery and the read log out of a Claude stream:

```bash
jq -r 'select(.type=="result") | .result' ../eval-1-sonnet.jsonl
jq -r 'select(.type=="assistant") | .message.content[]? | select(.type=="tool_use") | "\(.name) \(.input.file_path // .input.pattern // "") \(.input.offset // "") \(.input.limit // "")"' ../eval-1-sonnet.jsonl
```

## Judge

- Check every `expected_behavior` line against the delivery. The first line of each eval (what was read) is scored separately as loading discipline, the way the table in `references/agent-models.md` keeps it in its own column; the remaining lines decide pass/fail, and a test passes only when all of them hold.
- A self-reported reading list and a claimed word count are claims, not measurements: compare the list against the harness's own read log, and recount the Lint row with `python3 scripts/lint_prompt.py <file>` (from the skill checkout) on the fenced prompt.
- One to three runs per cell; a result shows what a model CAN do with this skill, never a rate. Record the outcome as a row in the table of `references/agent-models.md` and the run as a dated [PP] entry in `references/sources.md`.
- Re-run after a change to the always-rules, the loading map or the per-prompt checklist; a row measured on an older SKILL.md revision is cited with that caveat.

## Separate production experiment, issue #59

This test needs real generations. A cold response or a simulated score cannot answer the question. Use fictional assets only. Preserve the two sheet sources, the transformation and the plate with their hashes in the private run record. Do not use any footage from a production.

**Pre-register before video.** Use a single invented adult porter in a navy sweater and yellow overalls on an empty timber pier in soft daylight. Use the same still model, version, settings, neutral backdrop and frontal, three-quarter rear and back panels. A shows the coil on his anatomical left from generation. Generate the same character for B with the coil on the right, then flip the sheet horizontally once. Confirm the final side independently in all panels, match face, size, light and clothing, exclude text, record remaining asymmetries. Stop on mismatched identity or an unreadable side. This compares two sheet pipelines. Independently generated images cannot isolate mirroring from all other pixel differences.

**Run.** Higgsfield MCP, Seedance 2.5 standard, omni_reference, 480p draft, 16:9, 8 s, audio off. One shared empty plate. Same upload order throughout, sheet then plate. No anchor that reveals the correct side. Four independent rolls per sheet per view, sixteen total. Use the same four seeds per cell if supported, otherwise record that they are uncontrolled. Randomize submission order. Only the view sentence changes between shots. Keep prompt and settings identical across arms within a shot.

```text
@Image 1 defines the porter's appearance, with a coil of hemp rope over his left shoulder. @Image 2 defines the empty timber pier in soft daylight.
Static medium shot. The porter walks straight toward the camera, stops and faces the lens for the last three seconds.
```

Rear view sentence replacing the last line:

```text
Static medium three-quarter rear shot. The porter walks away from the camera, stops and holds that orientation for the last three seconds.
```

**Blind read.** Assign random opaque codes and shuffle the 16 files before extracting 2 fps contact sheets and final frames. Keep the key and generation metadata outside the judge's view. Log code, view, time, image side and visibility for every readable sample. Check ambiguous intervals at source cadence. A single visible wrong side fails the roll. Require the intended view and readable evidence, recording missing, blocked or unreadable results separately. Never silently replace a failure or score absence as success. Freeze all verdicts before opening the key. Compare A vs B separately for front and rear. A win requires at least three correct of four and a margin of at least two in that view. Incomplete cells stay unresolved. Report counts and uncertainty, including disagreement between views, in the issue and the [PP] registry before changing sheet guidance.
