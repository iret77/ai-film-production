# Production Bible: Project State Across Sessions (Ch. 22)

**Contents · Read only the part the spine, checklist or routing row names:** 22a rules · 22b template (copy, fill, keep): B1 frame · B1b platform/UI/MCP receipts · B2 style contract · B3 asset registry · B3b storyboard & camera setup system · B4 shot board · B4b render/take log · B5 reroll budget · B6 decision log · B7 scene continuity plan, review ledger and Production checks · B8 handoff · B9 iteration log · ARCHIVE · 22c platform mapping · 22d why this exists · 22e ID grammar (Render ID tokens, instance chain, bootstrap).

One living markdown document per project — the single source of truth for everything a fresh session needs to continue losslessly. Industry ground rule: **if it isn't in the bible, it isn't canon** — a decision that lives only in a chat that ended does not exist. The bible is operational memory; the creative grammar it carries (recipe, style anchor) is decided once and then quoted, not re-litigated. Bible sections are cited as `bible section B3`, never as `ch. 3`.

## 22a. Rules

1. **Session boot:** on any resumed project, read the bible FIRST — before answering, before generating. No bible offered? Ask for it once (once = once per session when no bible exists), or offer to create one from the conversation. EVERY project gets a bible before its first asset order (SKILL rule 12, W1 step 5).
2. **Session close:** update the bible at the end of every work block (statuses, decisions, handoff). The agent proposes the update; wording of decisions stays terse. Shot-list edits follow "update only what changed": rewrite ONLY the named shot (1A, 1B) and reproduce every other shot word for word — never let the rewrite drift into neighbouring prompts [H-off, P47]. A rewritten prompt is a NEW revision, never an overwrite: bump the Render ID (`…__P01` → `…__P02`, SKILL.md ID discipline), set the shot board's `Current Render ID` to it, and append one row to the render/take log (section B4b; full text in the iteration log, section B9) — the earlier revision text stays retrievable so the revision that produced an approved take can be re-run. When a prompt has grown by accretion and contradicts itself, sanitize it from scratch (SKILL rule 15) — that rewrite is also a new P-revision.
3. **Approval is the user's:** statuses move forward (draft → approved → locked) only on explicit user approval; "locked" additionally requires the ten-of-ten stress test of production-pipeline ch. 3 (W2 step 6) to have passed — approval alone yields "approved". The agent never self-approves; a regenerated asset resets to draft. Every generated result — including an edit or extension of an approved take — is a NEW Take ID (TK02 from TK01, the slate's Handoff row names the source) and starts in draft; the source take keeps its status.
4. **The bible mirrors platforms, it does not replace them.** Binary assets live in the platform (Higgsfield Elements/Soul ID, OpenArt characters, Runway tagged References, local files for fal pipelines); the bible holds names, IDs, statuses, and pointers. On conflict, the approved image/element is the visual truth, the bible is the record of WHICH one is approved.
5. **Compact by force:** the whole bible stays pasteable into a fresh chat (target: 2–4 pages). Link full per-scene B7 tables by revision when necessary. Keep the active rows and load the entire relevant scene for changes and review. Superseded decisions and finished shots move to an ARCHIVE section at the bottom or a second file; the active surface stays small; the full iteration log lives outside the active surface (section B9).
6. **One bible per project.** Series/episodic work: one project bible (world, cast, style contract) + one slim episode sheet per episode (shot board, episode decisions). The pole decides the split (story-structures ch. 23d): **episodic** — universe facts live ONLY in the project bible and change only at season boundaries, episode sheets stay throwaway-slim; **serialized** ("the overlong film") — shot board and continuity ledger span the season in the project bible, episode sheets carry only the episode's micro-shape and status.
7. **Platform receipt is mandatory.** Before a generation, edit, or model-choice decision becomes canon, record the RECEIPT line as defined in SKILL.md Scope & version (KEY grammar there; receipt states `live-checked <date>` / `from reference <KEY>`, SKILL rule 17) in section B1b. Never transfer a setting merely because two surfaces share a provider or model name.

## 22b. Template (copy, fill, keep)

```markdown
# <PROJECT> — Production Bible          last update: <date> · by <session/user>

## B1 · Frame
Format/length: … · Platform target(s) + aspect ratio(s): …
Model stack: stills … [token] · motion … [token] · edit/post … [token] — Render-ID tokens in brackets, fixed once here (SKILL.md ID discipline; e.g. `motion Seedance 2.5 on Higgsfield [HF-SD25]`)
Dialogue language: … · Route: native in-model / audio dub / video dub (test-take result + date) · AI-disclosure duty: … (post-audio-legal ch. 20)
Prompting technique (SKILL rule 4): A Caption Spine / B block structure / C Master Style Block + story · decided with the director on <date> (draft-batch result, if any) — every video prompt of this project uses it; a change is a dated decision-log entry

## B1b · Platform / UI / MCP receipts (one RECEIPT line per row, SKILL.md Scope & version order)
| KEY | Platform → access route | Account / workspace / project | Surface / tool | Model + mode id ("UI label") | Vendor version or UI snapshot | Source URL · state (live-checked <date> / from reference <KEY>) | Result / asset IDs |
|---|---|---|---|---|---|---|---|
| HF-CS4@<check date> | Higgsfield → web UI | … | Cinema Studio | Seedance 2.5 · t2v ("…") | Cinema Studio 4.0 | … · live-checked <date> | … |

For an unversioned web form write `unversioned UI @ YYYY-MM-DD`; for MCP also retain its server URL and the exposed tool/schema. Every actual generation/edit cites its KEY in the shot board and in the delivery's Render Slates. The live selected form and connected workspace always outrank an old receipt.

**Route tests and moderation history** 🟡 [PP #70]. Append one row per attempt, including refusals without footage. Tie the KEY to the full receipt above. A date prefix alone cannot distinguish multiple endpoints. Keep provider IDs in the private project record. Keep the requested setup and the actual test inputs side by side, including any job a proxy omitted. Number attempts locally even when an ID is missing. Before handing over the ledger, reconcile the row count with the reported attempts. Two identical refusals require two rows. Mark absent details unknown, including task and region. An endpoint default is not evidence of a past setting. Keep observed messages separate from suspected causes.

| Attempt # / date / shot / plan revision | KEY, provider, surface, region, account, model, endpoint and task | Prompt revision, reference IDs and roles, settings | Request ID / draft ID / expiry if returned | Result, exact error and reported stage | Decision, affected orders, B6 link |
|---|---|---|---|---|---|
| 1 | … | … | … | pending / passed / declined / inconclusive | … |

🟡 [PP #70] On resume match the intended route, risk and inputs before relying on an earlier pass. Keep earlier decisions visible. Link any production result to B4b. A refusal has no Take ID.

## B2 · Style contract (decided — quote, don't re-litigate)
Premise (one sentence the ending proves): …
Container: <structure from ch. 23, one line> · Series pole (if series): episodic / serialized / anthology
Recipe: <name or synthesis, one line why>
Style anchor (project style contract — distributed per SKILL.md Workflow step 4, never pasted as a prefix):
> …
Look tokens (Caption Spine STYLE line 8–10 · block structure / image style section 4–8 · none in technique C — SKILL.md Workflow step 4): …
Verify line (QA gate for every still/take; recipe's line, or DEFAULT line derived from style anchor + genre baseline — never empty; W1 step 5): …
Genre baseline: <genre> — deviations: …

## B3 · Asset registry (= the reference pool)

🟡 [PP still review] Keep one ch. 19 review note per still output, including rejected drafts, beside the registry. On resume match the actual file revision and current brief. A reused tag or filename alone cannot carry a verdict. Every correction starts in draft with a fresh full review due. Preserve earlier versions and their decisions. Only the director approves a cleared version.

`Asset / shot + file revision · views inspected · whole scene and physical evidence · canon and continuity · fix and other changes · reject / pending / clear · director decision if given`

| @name | Type (reference class) | Status | Source of truth | Platform IDs / path | Job line (exclusion only after a logged non-transfer, SKILL rule 5) |
|---|---|---|---|---|---|
| @hero | character (@Image) | locked | sheet v3 (link/element) | HF element …, Soul ID … / file … | face+outfit — identity only |
| @loc_bar | location (@Image) | approved | master plate v2 | … | light side left; reverse: @loc_bar_rev |
| @anchor_1A | anchor (@Image) | approved | still 1A final | HF element … / file … | reference anchor shot 1A |
| @clay_sc3 | clay-render (@Clay Render) | approved | blockout v2 | HF element … / file assets/clay/clay_sc3_v2.mp4 | camera move + staging + subject trajectory only |
| @voice_hero | voice/audio (@Audio) | approved | voice ref v1 (<30 s) | HF element … / file assets/audio/voice_hero_v1.mp4 | "@Audio 1 defines @hero's voice — timbre and manner only" |
Types (column 2 = asset type + the ch. 14b reference class it is attached as): character (@Image) · location (@Image) · prop (@Image) · wardrobe (@Image) · style-ref (@Image) · anchor (@Image) · layout-schematic (@Image, production-pipeline ch. 8) · motion-clip (@Video — motion/pacing only unless the job line says otherwise) · voice/audio (@Audio; on surfaces without an audio slot attached as @Video black-screen MP4, post-audio-legal ch. 18) · clay-render (@Clay Render — staging/camera only, never lighting). Every approved shot still becomes an @anchor_* entry (production-pipeline ch. 1). Every element of the W2 reference pool gets a row — a reference without a row is not canon.

## B3b · Storyboard & camera setup system (W10, link the approved version here)
Storyboard: <link/file or FilmFlow project + export file> · version: <n> · signed off by the director: <date> · export schema: production-pipeline ch. 2
Camera setups per location (the setup line is the numeric source, SKILL rule 7; in the prompt it becomes shot-size words and relations — the one camera line in a Caption Spine, CAMERA + FIRST FRAME/BLOCKING in the block structure — never its metre/mm values):
| Location | Setup | Position (floor plan) | Axis side | Height | Focal | Move | Shots on it |
|---|---|---|---|---|---|---|---|
| @loc_lamproom | K1 | door corner, 3 m from the lamp | left of axis | 1.6 m | 24 mm | static | 1A, 2C (recurring wide = anchor composition) |
State ladders (one line per changing object): `@lamp: intact → cracked (1B, cause: @hero's lantern hits it) → dark (2A) — state sheets ordered: …`
Rule: prompts are written from panel + setup line + take row, never from prose; where a panel deviates from the setup, the panel is marked ("sketch deviates — setup rules"), never redrawn. A storyboard not linked in this section does not exist for the next session.

## B4 · Shot board
| Shot | Seq. take | Internal TC | Cut type (model / manual) | Continuity lock | State | Len | Status | Anchor | Current Render ID | Approved-take Render ID | Platform receipt (KEY) | Risk → rescue (from the delivery risk registers) | Takes used (= Take IDs in B4b) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1A | S1 (1A+1B) | 0:00–0:08 | model (HARD CUT 0:08) | @hero at the lamp, facing the door; lantern in left hand | @lamp intact | 8s | in edit | @anchor_1A | LIGHTHOUSE_1A__HF-SD25__T2V__P02 | …__T2V__P02 (TK03) | HF-CS4@2026-09-04 | — | 4 |
| 1B | S1 (1A+1B) | 0:08–0:14 | manual (ellipsis to 2A) | same positions, @hero's gaze to the lamp | @lamp cracked (cause in frame) | 6s | in edit | @anchor_1B | LIGHTHOUSE_1A__HF-SD25__T2V__P02 (via S1) | …__T2V__P02 (TK03) | HF-CS4@2026-09-04 | hands close-up → cut to reaction · ACCEPTED by user <date> | 4 |
Status ladder: planned → stills (approved still exists) → take (approved take) → in edit (selected for the assembly). 🟡 [PP review] Read a legacy shot status of `final` as `in edit`. Reserve FINAL for an exact export that cleared B7 and received director approval. Columns `Internal TC` (timecode range inside the take), `Cut type` (model cut inside the take / manual cut in the edit, every ellipsis is manual), `Continuity lock` (position lock + gaze carried over all internal shots) and `State` (state-ladder step of any changing object) come from the W10 take/cut table (production-pipeline ch. 2); record any director waiver in B6.
ID discipline (SKILL.md Render Slate): Shot ID = canon here; Shot IDs enter this board verbatim from the delivered shot table (22e Bootstrap) — Shot/Len/Risk → rescue mirror the treatment shot table; Framing/Action/Assets stay in the approved treatment (canon per SKILL Precedence 2) and are not repeated here (SKILL.md Workflow step 5). Seq. take = the generation unit (SKILL rule 2: 1–3 internal shots per take); label `S<n>` = sequence take, never `TK` (that is a Take ID of a generated result). Render IDs (`…__P01`) identify prompt-package revisions; Take IDs (`TK01`…) exist only for generated results — "Takes used" counts Take IDs, never prompt revisions. `Current Render ID` = the latest prompt package; `Approved-take Render ID` = the revision that produced the approved take (with its TK) — never overwrite this once status ≥ take. Risk → rescue holds one entry per kept red/yellow element of the shot, copied from the delivery risk register at session close (`<risk> → <rescue>`), plus heard warnings as `ACCEPTED by user <date>`; there is no separate register section in the bible.

## B4b · Render / take log (one row per prompt package; move a shot's rows to ARCHIVE after final approval)
🟡 **Before a revision [PP direction].** Link one short note below the table to the affected Render ID. Reuse it through a rewrite, changed input, final render or handoff. Keep the last working version accessible.
`Shot · Keep: source Render ID / Take ID + moment + what worked + exact working words if any · Fault: observed vs intended · Hypothesis: possible cause · Change: smallest intervention and risk · Check: what must improve and survive`
Example: `1A · Keep P01 TK03 2 s: both porters react, "Both porters run for cover." · Fault: empty arch on reverse · Hypothesis: crop · Change: widen framing only, may lose expressions · Check: both visible and reacting, faces still readable`

Use the best evidenced moment for each strength, even in a rejected roll. Label it comparison only. Keep the approved take ID separate. If nothing has worked yet, use B7 targets and say unproven. After review, append the candidate ID, matching moments, gain, loss and verdict. Carry only the current comparison into the next session. B9 holds history.

| Render ID | KEY | Changed vs previous | Take IDs | Verdict / approved take |
|---|---|---|---|---|
| LIGHTHOUSE_1A__HF-SD25__T2V__P01 | HF-CS4@2026-09-04 | first package | TK01–TK02 | TK02 lever pre-lit; TK01 face drift |
| LIGHTHOUSE_1A__HF-SD25__T2V__P02 | HF-CS4@2026-09-04 | rewrite: lever lock moved next to the action line | TK03 | TK03 approved |
| LIGHTHOUSE_1A__HF-SD25__EDIT__P01 | HF-CS4@2026-09-04 | region edit 5–7 s, lever only (source TK03) | TK01 | in edit |
Counting rule (SKILL rule 15): 3 failed iterations with the same operation on one shot = clean rewrite + channel change; 10–15 iterations (batches of 4) on one shot = simplify the shot (production-pipeline ch. 10).

## B5 · Reroll budget & spend priorities
🟡 [PP #70] Track one authorized route test separately from production batches. Link the quote and observed charge, if known, to B1b. Leave unknown charges open even on a refusal.
🟡 [PP review] Before the first spend, price the route through delivery, including assets, drafts, finals and retry reserve. Name the least proven essential action and test it early within the approved draft order. A successful route test covers only what it showed. If the plan exceeds the cap, quote the shortfall and propose a feasible alternative before committing funds. Fewer rolls, an extra generation or spending a reserved retry elsewhere needs authority for that change. With questions barred, hold unauthorized work in B8.
Planned takes per shot class: standard … · face/emotion peaks … · long takes/oners …
Spend the budget where the recipe says (its AI note); stop rule = the SKILL rule-15 ladder: 3 failed iterations → clean rewrite + channel change; 2 clean failures on at least 2 channels per rule 15 → model limit; 10–15 iterations per shot → simplify the shot.
Spent so far: … (update per block)

## B6 · Decision log (append-only, one line each)
<date> — <decision> — <why / alternative rejected>
<date> — ASSUMED: <item> = <value> — confirm
<date> — feedback-to-skill offer: made / declined

## B7 · Scene continuity plan and review ledger (W10 stage 3, ch. 19)
🟡 [PP #40, #57, #64, #66, #67, H-off, P123] One plan per scene, even for one shot. Scale the row length to the scene. Reference B3 assets, B3b setups and B4 shot IDs directly. Build this from approved canon. Recover an older project's missing fields from approved material, mark gaps as proposals and seek sign-off before motion. Never infer approval from existing footage.

**Scene ... · revision ... · shots requested ... / rows planned ... · draft / approved by director on ... · B6 decision ...**
🟡 **First route test [PP #70, P39]** · Shot ID and suspected risk … · selected motion route and task … · smallest representative test and required inputs … · estimate and spend authority … · outcome plan for pass / decline / inconclusive … · B1b result and dependencies on hold … Record an applicable prior result or why no test is needed. Under a planning waiver use B6 for this decision.

Ground plan in words per location: fixed landmarks, props, light sources, access, working groups, axis and routes. Name each figure's marks, facing and path. Trace camera → subject → background per setup. Project each fixed prop and light to frame-left/right, centre, hidden or outside, including the occluder or crop. Example: lamp east of a post. Looking north it sits right of the post, looking south it sits left. The fixture stays put. Record the axis transition separately.

🟡 **Action evidence [PP direction].** In a few words per required beat, identify what the audience must see or hear between entry and exit, including any consequential background response. What would look right in a still but fail in motion? For a published example see `direction-examples.md` under Crowd (deliberate hold), Dance (gesture) or Diner (cause before reaction). A recoil and recovery can end where they began. For deliberate restraint, record what holds through which cue. For an ellipsis, name the visible intent and result on either side. Use existing canon under a waiver, record the check on B4b and leave unapproved story open. Keep these checks out of the prompt. A deliberate hold allows natural movement. Continuing a task through a disturbance can include a flinch unless the brief requires stillness.

🟡 **One-beat draft [PP direction].** When asked for a compact planning note, return only this one row in ordinary language. Stop there. Save full planning, risks and approval for the scene. Treat examples as alternatives, never extra conditions. An attempt can miss entirely. A final state alone says nothing about earlier contact. Keep incidental reactions free.

| Required | Leave free | Check in the take |
|---|---|---|
| A traveller tries to stop a taxi. It passes. | Gesture, driver reaction and final pose. Use the end sketch only for the exit. | As the taxi approaches, the traveller tries to signal it. A wave or a shout can work. Simply watching it go fails. |

| Shot / setup / size | View, sightline, background, fixed sides | Blocking, route, gaze and screen direction per person | Extras seen (count, place, activity) | In → out (state sheets, emotion, prop owner, body side, attachment, count, wardrobe) | Time, weather, key and look target | Action evidence | Risk and visible alternative | Cut to next, phase, dependency |
|---|---|---|---|---|---|---|---|---|
| 1A / K1 wide | gate looking north, arch behind courier, lamp right of post | courier gate → post, faces north, into depth | two porters sorting sacks by arch | intent, loose cord on left shoulder → lifted toward post, coat dry throughout | dusk, clear, lamp east, @court | cord leaves shoulder and rises toward post, porters move sacks into groups | exact wrapping → cut before first turn | manual ellipsis to 1B, no source take needed |
| 1B / K2 detail | same axis, post fills frame, lamp outside right | courier holds at post, gaze down | zero, arch cropped | intent, cord secured to same post throughout, coat unchanged | same dusk and lamp | cord stays secured as courier holds position | show finished turns on approved state sheet | sequence end |

🟡 [PP #67] Derive visible extras from the map, lens coverage and elapsed action. Account for entries, exits and occlusion. Trace persistent details even outside the crop. For every unreliable count, interaction or simulation record model, version, route, date, evidence and confidence. Mark unknowns as unverified. Show the cause or intent, cut before the process and open on the approved result. 🟡 [PP review] This example assumes the process may be skipped. If the audience must witness the process, propose a feasible alternative before committing. A raised prop can show intent. A prop hanging at rest cannot substitute for that cue. Never ask the model to count turns. A persistent change needs a new sheet. Apply this again after any change.

**Review against this revision** (one result per shot and cut, linked to B4b): take and frame IDs | actual vs planned per cell | W5 verdicts and measurements | directed cut exception if any (show boundary, source and date in both B6 and slate `Crew choices`) | reject / pending / clear | affected neighbours and repair. Keep observations separate from canon. Revise via B6, reapprove affected rows, rebuild stale anchors and recheck dependent takes and cuts. For a directed planning waiver use the remaining canon and observed frames for the same checks, mark unknowns explicitly.

### Production checks

🟡 [PP review] **One list, three decisions.** In B7 keep the original required actions, holds and consequences in shot order. List separately each event that could fail on its own. Include consequential extras. Preserve the difference between *tries*, *does* and *succeeds*. For example, aiming at a target and hitting it are different obligations. Keep the approved wording and B6 revision through repairs. Only a director change revises the target. Under a planning waiver index the remaining canon. These are review notes, never extra prompt prose.

Use the list itself as the ordered JSON below when working with local files. Link it from B7 once. Keep the scene map, constraints and approvals in the bible. A single shot can have a single entry. For planning or advice alone, use the existing rows.

```json
{
  "1A": ["A gust scatters the sheet music."],
  "1B": ["The pianist loses her place.", "The drummer keeps the beat."]
}
```

| Decision | Inspect | Evidence per requirement |
|---|---|---|
| `prompt` before an executable video prompt or a production call | W3 preflight on the exact body, actual inputs, settings, B5 and both neighbours. Compare B4b on every change. | Where the beat fits, what establishes it and what carries into the next shot. Check the prompt and each actual reference separately against the brief. If both encode the same error, correct both before spending. |
| `take` before ranking | Entire candidate, all six passes in ch. 19, protected moments and edges against the plan. | File-relative interval and what visibly or audibly happened. A planned edge check cannot clear an unseen cut. |
| `cut` before delivery | Entire exported version in sequence, including sound, all shots and actual joins. Check B6 method, selected source IDs, changed timing and both sides of each cut. | Fresh intervals in this export. Require the cause and consequence to survive the edit. Even a single-shot export needs its own review. |

🟡 [PP review] **Check the requested step.** For writing alone, use the approved B3 descriptions, exact IDs and recorded sign-offs when remote assets are unavailable. Say what was checked. Hold for missing approval, stale versions or contradictions. A valid prompt can be delivered before a quote or live route check. Mark spend unapproved in the scope note. Before generating, verify the actual attachments, live settings, cost, remaining B5 and authorization. A writing check never clears that step.

🟡 [PP review] **Record once in B7.** With shell and files run the installed `scripts/check_review.py` from the project. Use the record as the review ledger. Keep it internal. Example commands use the skill directory in `$SKILL`.

```sh
python3 "$SKILL/scripts/check_review.py" prompt B7.json P02.txt --shots 1A --input anchor.png --init > P02.json
python3 "$SKILL/scripts/check_review.py" prompt B7.json P02.txt --shots 1A --input anchor.png --review P02.json
python3 "$SKILL/scripts/check_review.py" take B7.json TK01.mp4 --shots 1A --init > TK01.json
python3 "$SKILL/scripts/check_review.py" cut B7.json V03.mp4 --take TK01.mp4 TK01.json --take TK04.mp4 TK04.json --init > V03.json
```

- Start with `--init` once per version. Supply only IDs in this file, in order (for example `--shots 1A 1B`). The checker adds adjacent edges automatically. A cut always uses all shots. Repeat `--input` for each local attachment and settings file in order. Record remote IDs, selected ranges, actual settings and B6 authority in the checks. A change to any of these also resets review. With no prior performance, identify the first attempt and compare to B7 in the preservation row. Match the linter's documented `--music-bleed` flag when applicable.
- For an assembly from local takes include `--take SOURCE RECORD` for **each** selected take, in order (here TK01 covers 1A, TK04 covers 1B). A new cut verdict cannot override their failures. For salvaged coverage first review the actual retained passage as a new version. Only for a standalone master supplied without any local source takes use `--master-only` instead. Never use it to bypass a missing review. Review that master in full. Keep unresolved source findings open.
- Fill each pair with `["clear", "specific observation"]`, `["reject", "conflict"]` or `["pending", "missing evidence"]`. For take and cut actions and joins start a clear note with a span such as `F28-F42 loose pages blow off the stand` or `1.2-1.8s the pianist falters`. Record every fault in its row. The worst finding wins within a row and across rows. Do not copy a previous conclusion or demote a failed requirement to a caveat.
- Repeat **each** command with `--review FILE` in place of `--init > FILE`. Only a successful review of the current files clears the record check. Initialization, counts and literal preservation alone never do. The tool checks coverage, file identity, verdicts and prompt count failures. It cannot verify truthful observations, detect an incomplete brief or grant approval. For read-only files print the template to stdout and pipe the completed JSON to `--review -`. If the plan or target exists only in chat, or there is no shell, use the same rows and decision by hand. Do not fabricate files to run a tool. Unavailable media remain unverified.

🟡 [PP review] **Decide.** Any rejection blocks that version. Otherwise any gap, stale record or failed check holds it. Report the first blocking moment, its consequence and the smallest viable next step. Keep defects available for diagnosis only. A complete review allows the next authorized step. Only the director approves. Preserve old records. After a change repeat the full affected stage and all dependent reviews, including the cut. For a newly available observation finish the pending checks against the same files. In B8 link the active revision, blocked rows and next comparison.

## B8 · Handoff
Last state: … · Next: 1) … 2) … · Open questions for the user: … · Keep and next comparison (B4b link): … · Remaining spend (B5): … · Reviews pending: `TKnn · review pending (director)` · 🟡 [PP still review] `still ID + revision · missing view or check · B3 note · dependent work on hold`

## B9 · Iteration log (pointer)
Lives OUTSIDE the active bible surface (22a rule 5): file `<PROJECT>-iteration-log.md` next to the bible, or the ARCHIVE section if the project is small. One line per run, append-only:
`<Render ID> · <TK or 'no result'> · what changed (one line) · verdict (reject/tell/coverage/approved)`
Keep the full prompt text of every P-revision that produced an approved take or coverage verbatim in that file (production-pipeline ch. 10). 🟡 [PP direction] Keep the same record for any B4b comparison source, even a rejected take. Append the current comparison note on revision, including source IDs, hypothesis, gain or loss and any pending checks. B4b is the per-shot summary.

## ARCHIVE
<superseded decisions, finished-and-delivered shots>
```

## 22c. Platform mapping (what the registry means per platform)

**Version boundary:** these are storage/continuity patterns, not promises about the current selector set of a platform. For live UI or MCP choices, first record a RECEIPT line in section B1b and consult `platform-ui-workflows.md` for the matching dated reference key.

- 🟢 **Higgsfield / Cinema Studio:** Elements (characters, locations, props — and registered anchors, platforms-models ch. 13b) and Soul ID persist platform-side; the registry's "Platform IDs" column records the element names verbatim so prompts and bible use identical tags (tag token rule: video-prompting ch. 12b). The platform's own shared Project Brief may exist for teams — the bible remains the agent-facing source of truth and must not contradict it.
- 🟢 **Runway (RW-WEB@2026-09-04, platform-ui-workflows §3):** tagged Gen-4 Image References persist in the Runway Assets library (max three per generation); Gen-4.5 video takes text or text + one image only, no References. The registry's "Platform IDs" column records the Reference tag name verbatim; "Source of truth" still points to the local file so the asset survives a plan/library change. Session boot: confirm the tagged References still appear in Assets — if not, re-upload from the local file and record a new receipt. The live UI outranks this line; do not ask the user to verify beyond what the panel shows.
- 🟡 **OpenArt:** character objects persist but community reports drift; keep the sheet-based anchor discipline (production-pipeline ch. 3) as the real lock, the platform character as convenience.
- 🟢 **fal via MCP/API, local pipelines:** treat the local file tree as the durable asset store unless the selected, version-recorded fal endpoint/workspace says otherwise. The registry's path column is canonical; keep one folder per asset type (`assets/characters/`, `assets/locations/`, `assets/props/`, `assets/wardrobe/`, `assets/style/`, `assets/anchors/`, `assets/layouts/`, `assets/motion/`, `assets/audio/`, `assets/clay/`, `takes/`), filenames = @names + version (`anchor_1A_v2.png`). The bible lives at the project root next to them. Every reference is re-attached per run and addressed by the upload-order form the surface shows (video-prompting ch. 12b tag token rule).
- **Mixed stacks** (e.g. stills local via fal, motion on Higgsfield): one registry row can carry both a path and an element ID; the status column is shared — an asset is approved once, everywhere.

## 22d. Why this exists

Working studio pipelines converge on the same shape: script → shot breakdown → references → generation with planned retakes → review → post, with a shared brief and a reusable asset store carrying consistency. The failure mode this file prevents: project knowledge scattered across chat histories, loose anchor images, and platform sessions — each resumed session rebuilding context from memory, drifting a little each time. The bible is the fixed point; sessions come and go.

## 22e. ID grammar — Render ID tokens, instance chain, bootstrap

The Render Slate's `Render ID` (SKILL.md) is `<PROJECT>_<Shot ID>__<platform-model>__<operation>__P<nn>`. This section holds the full grammar; SKILL.md carries the one-line token summary.

**Token rules (fixed, ASCII, no dots):** `PROJECT` = the bible's title slug in CAPITALS, no spaces (`LIGHTHOUSE`). `platform-model` = `<platform>-<model>` where the platform token is the prefix of the platform's reference key in platform-ui-workflows (`HF`, `FAL`, `RW`, `OA`, `AR`, `CGPT`, `FLOW`, `GEMINI`, `GEAP`, `KLING`, `DREAMINA`, `BYTEPLUS`; `HF-CS4-…` when the run goes through Cinema Studio) and the model token is the model name compressed to letters+digits with the version digits kept (`SD25` Seedance 2.5, `SD20`, `NBP` Nano Banana Pro, `GPTI26` GPT Image 2.6 (`GPTI25` for 2.5); add `F`/`S` when the API variant matters (`GPTI26F` flare, `GPTI26S` sunburst), `SEEDR5`, `FLUX2`), e.g. `HF-SD25`, `HF-CS4-SD25`, `FAL-SD25`, `CGPT-GPTI26`, `FLOW-OMNI12`. `operation` = `T2V` · `OMNI` (omni_reference) · `EDIT` (video_edit) · `EXT` (video_extension) · `STILL` (shot anchor still) · `SHEET` · `PLATE` · `ANGLE` (reverse/coverage still) · `UPSCALE`. The first use of any new platform/model token is written once into the bible section B1 "Model stack" line in brackets (`motion Seedance 2.5 on Higgsfield [HF-SD25]`) and reused verbatim from then on. **Asset prompts** (sheets, plates, props, style refs) have no Shot ID: use the asset's @tag without the `@` in the Shot-ID slot: `LIGHTHOUSE_cat__HF-NBP__SHEET__P01`, `LIGHTHOUSE_loc_lamproom__CGPT-GPTI26__PLATE__P02`. **Multi-shot take:** one slate for the take, carrying the Render ID of its FIRST internal shot; the further internal shots are named in the `Intent` row and share that ID on the shot board (`… (via S1)`). **Variant token** `_v<letter>` directly after the Shot ID, only for a deliberate creative alternative (`1A_vB`), never for a rerun. **Take ID** is written as a suffix of the Render ID that produced it (`…__P01__TK03`) in the bible and review notes, never in a slate, because a slate precedes the result.

**Instance chain:** shot board `1A` → still `LIGHTHOUSE_1A__HF-NBP__STILL__P01` → director approves → registered `@anchor_1A` → `LIGHTHOUSE_1A__HF-SD25__T2V__P01` → batch of 4 → `…__T2V__P01__TK01…TK04`, TK03 approved → local fault → `LIGHTHOUSE_1A__HF-SD25__EDIT__P01` (Handoff row: edit source `…__T2V__P01__TK03`) → `…__EDIT__P01__TK01` final. A rewrite of the t2v prompt is `…__T2V__P02`; rerunning the same text yields a new Take ID, never a new P.

**Bootstrap (no bible / no shot board yet).** The numbered shot table you deliver (Workflow steps 2/5) IS the shot board — copy it into bible section B4 unchanged when the bible is created (W1 step 5, before the first asset order). Shot-ID scheme when the script carries none: `<scene number><shot letter>` — `1A, 1B … 2A` — numbered in delivery order; add `SQ`/`SC` prefixes only when the user's script already numbers sequences/scenes (that is what "never invent sequence/scene data" means). `<PROJECT>` = the working title from the bible header as an ASCII slug (`LIGHTHOUSE`); no title yet → ask once (production-bible 22a rule 1) and hold the Render ID row until answered — do not substitute a placeholder. A one-off prompt outside any project omits the Render ID row (slate rule: omit unknown rows) and says so in one line. Prompt-package revisions start at `P01`.

**Filled instance:** worked-example.md §3b (Caption Spine) and §3 (block structure) each show one complete slate + prompt + risk register; copy their row labels and value shapes (translate labels when the deliverable language is not English; IDs and @tags stay ASCII).
