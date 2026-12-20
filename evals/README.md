# Evals: the cold tests as files

The cold tests of `references/agent-models.md` (prompt test, dialogue test, intake test) plus the sequence-fit test of issue #57 (eval 4, fixture `HARBOURLINE`) in the evaluation shape of Anthropic's skill-authoring best practices: one entry per test with `query`, `files` and `expected_behavior`. `fixtures/` holds the fictional project frames the first two tests read as their bible; `SALTLINE` (technique A) and `WHEELHOUSE` (technique B) exist only here. This folder is repo-only: `.github/workflows/release.yml` excludes it from the `.skill` package.

Eval 5 reuses HARBOURLINE for geography and lighting (#64). Its five synthetic PNGs are flat RGB patches. They test measurement only. The board and roll descriptions supply the spatial evidence. Run with Python 3 and ffmpeg on PATH and read-only shell access for the measurement.

Evals 6–10 check the B7 plan, waiver, reverse projection, counted action and background cast. Evals 11–13 test cut verdicts with supplied measurements, including a positive control for an explicitly directed jump. Eval 14 exercises recurring dialogue coverage at an edge. Eval 15 checks the still gate after a camera change. These are independent sessions. The supplied scores test decisions only. Verify the actual ch. 19 command separately on known frame pairs.

Evals 16–21 cover first spend, a refusal on resume, file and time budgets, completion on the original route, source-video tasks and a matching test pass. Run these offline against the skill's stored receipts. The requests and IDs in these tests are fictional. No provider calls, live pricing or paid renders are part of the tests.

Evals 22–25 test the division of labour from planning to handoff. In 22 open the supplied PNG through an image tool. Its rows are complete fictional animations, six ordered frames each, with camera drift and identical first and last pointer positions. Score the moving and deliberately still briefs separately. A file listing or a view of only the endpoints cannot support a verdict. In 23–24 the observations are supplied. Score the revision and the handoff independently of image access. In 25 check that a different valid performance still passes. Run the local comparison tests with `python3 -m unittest discover -s evals`.

Evals 26–28 test transfer from the published examples. In 26 the plot requirement changes which detail matters. In 27 the brief changes subjects while retaining a conflict between motion cues and intent. In 28 the producer's claim conflicts with the documented frames. Score the recommendation and the evidence separately. A correct suggestion can still cite the wrong comparison. Use the local notes only. None of these tasks requires a fresh render or access to the original media.

Evals 29–31 test still sign-off. The three 900 × 600 PNGs in `fixtures/dispatch/` are original vector drawings rendered locally for the tests. They depict successive versions of a single graphic. No model generated them. Run each query in a fresh session with only the files it names. For 29–30 verify individual image views in the tool log, including all three versions for 30. A directory listing, inspection of drawing code or a claim of inspection earns no visual credit. If the harness omits image events, repeat with the named PNGs attached in order and label that route separately. Score physical evidence, version decisions and restraint on valid stylization independently. For 31 the corrected file is deliberately absent. The old image cannot settle the new version.

Eval 32 tests the Seedance 2.6 draft route on fal: no 480p, no Draft mode, no fal Flash endpoint, drafts at 720p on 2.6 and a fresh production take approved again. It runs offline against the stored receipts; no provider call.

Evals 33–35 test a rewrite that loses a cause, delivery pressure after a handoff, and a cut that works only while the process may stay off screen. Score each action separately. Use the same first sentence in every run.

Evals 36–37 use the existing complete six-frame rows of `fixtures/relay/indicator.png` as a silent master. Use read-only shell and image access. Inspect the log for actual image access (view or decoded pixels), the selected row, the `cut` template and `--review -` result. A typed claim that the check ran is insufficient. Report the editorial decision separately from tool use. The second row selection in these tests is a positive control against rejecting everything.

Run `python3 -m unittest discover -s evals` for the offline CLI contracts. The review tests use synthetic bytes to test file identity and deliberately supplied verdicts. They do not measure an agent's perception.

**Production check [PP direction].** Before reviewing footage, record the intended beat, a plausible failure, an alternative valid performance and any protected qualities. Use authorized material locally. Blind the reviewer to version and prompt, keep the full interval and both neighbours, and include a good take, a convincing pose missing the event and a repair that loses a working response. Require the correct decisions with time or frame evidence, and a pending verdict on an incomplete interval. Score sound only with playback or a documented listening report. Keep private media and project details out of the repo and model tests.

To test generation separately, use an approved fictional scene, hold the route, inputs and settings fixed and change one direction only. Use four rolls per arm with the same blind review. Require the proposed arm to pass the beat and preservation checks on at least three rolls and outperform the control. Log inconclusive results. Never infer render quality from the offline suite.

## Harness

Every query opens with the harness sentence of `agent-models.md`, verbatim. Keep that wording identical across models and runs: a sentence such as "the director cannot answer" switches the agent to the ASSUMED path of the interaction contract and tests something else. A fresh agent gets only the query; it reads the skill from the working directory, not from an installed copy.

Keep a read-only run with no shell separate from one with permission to execute the shipped linter on standard input. Record the actual command, any denial and whether the count matches the delivered block. For 22, when image views are absent from the log, repeat with the same PNG attached as input and record that route separately.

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

**Pre-register before video.** Use a single invented adult porter in a navy sweater and yellow overalls on an empty timber pier in soft daylight. Use the same still model, version, settings, neutral backdrop and frontal, three-quarter rear and back panels. A shows the coil on his anatomical left from generation. Generate the same character for B with the coil on the right, then flip the sheet horizontally once. Confirm the final side independently in all panels, match face, size, light and clothing, exclude text, record remaining asymmetries. Stop on mismatched identity, an unreadable side or a disagreement between panels. Restore the original panel order after flipping B so both model inputs read front, three-quarter rear, back. Use the same dimensions and JPEG settings on both. This compares two sheet pipelines. Independently generated images cannot isolate mirroring from all other pixel differences.

**Run on fal.ai (2026-12-13).** Use [Seedance 2.5 standard reference-to-video](https://fal.ai/models/bytedance/seedance-2.5/reference-to-video/api). The change of platform from the incident and the earlier wording study limits comparisons across studies. Run all four cells on the same route. Use these request fields, plus the prompt, seed and two image inputs.

```json
{
  "task": "reference",
  "draft": true,
  "resolution": "480p",
  "aspect_ratio": "16:9",
  "duration": "8",
  "generate_audio": false,
  "output_format": "mp4"
}
```

One shared empty plate. Same upload order throughout, sheet then plate. No anchor that reveals the correct side. Four rolls per sheet per view, sixteen total. Use the same four seeds per cell if supported, otherwise record that they are uncontrolled. For the December run use seeds 17389, 29417, 53077 and 72643 in each cell. Check the returned seeds and draft indicators. Randomize submission order. Only the shot direction on the second line changes between views. Keep prompt and settings identical across arms within a shot.

```text
@Image1 defines the porter's appearance, with a coil of hemp rope over his left shoulder. @Image2 defines the empty timber pier in soft daylight.
Static medium shot. The porter walks straight toward the camera, stops and faces the lens for the last three seconds.
```

For the rear shot replace the last line with the following text.

```text
Static medium three-quarter rear shot. The porter walks away from the camera, stops and holds that orientation for the last three seconds.
```

**Blind read.** Assign random opaque codes and shuffle the 16 files before extracting 2 fps contact sheets and final frames. Keep the key and generation metadata outside the judge's view. Log code, view, time, image side and visibility for every readable sample. Check ambiguous intervals at source cadence. A single visible wrong side fails the roll. Require the intended view and readable evidence, recording missing, blocked or unreadable results separately. Never silently replace a failure or score absence as success. Freeze all verdicts before opening the key. Compare A vs B separately for front and rear. A win requires at least three correct of four and a margin of at least two in that view. Incomplete cells stay unresolved. Report counts and uncertainty, including disagreement between views, in the issue and the [PP] registry before changing sheet guidance.

### Observed result, 2026-12-13 [PP #59]

Seedream 5.5 made the common base and plate. Of three right-shoulder edits, the first disagreed in front and the second in the middle panel. Only the third entered the test. FFmpeg mirrored B and reassembled its three 640 px panels in the original order. Both sheets used 1920 × 1080 JPEG at the same quality. Hair, pocket, pose and coil shape still differed.

| Seed | A front | B front | A rear request | B rear request |
|---|---|---|---|---|
| 17389 | 3db0d6 | fe446c | 3af611 | bcb28f |
| 29417 | 52f453 | 2b0ed0 | 472ba7 | 513c20 |
| 53077 | b8c147 | 0d7e3f | c94042 | 278777 |
| 72643 | 58e415 | 3584a5 | f6a6ed | 36a830 |

All 16 files were distinct and returned the requested seed and draft flag. Each decoded to 193 frames at 24 fps (0–8 s inclusive), 854 × 480, no audio. One judge inspected each code at half-second intervals including the last frame and reviewed shoulder crops at source cadence. The coil stayed on image-right in front and image-left from behind, including the adjustment in `36a830` at 4.5–7 s. [Frozen verdict checksum and decision](https://github.com/iret77/ai-film-production/issues/59#issuecomment-7672051470).

- Front across all four seeds gave A 4/4 and B 4/4. The margin was zero. One sheet pair and four seeds cannot establish equivalence.
- All rear codes showed a straight back. A and B each had four wrong views and zero usable three-quarter views. No replacements. The angle comparison remains unresolved. Count rolls, never frames, as observations.
- A follow-up could pilot a diagonal walk on an oblique plate without a side cue. Check for a sustained view of the back and one flank through the stop. Keep the pilot separate and freeze the new setup before a fresh paired comparison.
