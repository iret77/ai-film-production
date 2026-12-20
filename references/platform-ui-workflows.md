# Current UI & User-Workflow Reference: Higgsfield, fal.ai, Runway, OpenArt, Arcads, ChatGPT, Google, Kling, Dreamina

**Reference ID:** `UI-WF@2026-09-04` — base snapshot; later-dated ledger rows carry their own check date, and the newest row date is this file's freshness.  
**Research snapshot:** 31 August 2026 · **re-verified against the primary sources:** 4 September 2026 (keys dated 2026-09-04 were re-verified that day; every other key carries its own check date in the ledger)  
**Purpose:** give a production agent a conservative, evidence-based map of what a user can actually select and do in the current web products—and, crucially, **which screen owns each setting**. This is a *platform/UI* reference, not a model-quality ranking or a prompt-writing guide.  
**Scope:** Higgsfield, fal.ai, Runway, OpenArt, Arcads, ChatGPT image generation, Google (Flow, Gemini app, Gemini API, Gemini Enterprise Agent Platform), Kling's own web app and API, and ByteDance's first-party Seedance surfaces (Dreamina, BytePlus ModelArk): the platforms this skill routes to. “Etc.” is not an authorization to invent a capability for another vendor or model; inspect that vendor's current UI and primary documentation first.

## Contents (jump by heading text; no line numbers)
- §0 Governance, read for EVERY platform task: Version & evidence record (RECEIPT line, ledger keys `HF-CS4@…`, `HF-WEB@…`, `HF-MCP@…`, `HF-API@…`, `HF-BRIDGE-MCP@…`, `FAL-WEB@…`, `FAL-API@…`, `RW-WEB@…`, `OA-WEB@…`, `AR-WEB@…`, `FLOW-WEB@…`, `GEMINI-APP@…`, `GEMINI-API@…`, `GEAP@…`, `KLING-WEB@…`, `KLING-API@…`, `DREAMINA-WEB@…`, `BYTEPLUS-API@…`, `*-MCP@…`, `FILMFLOW-WEB@…` planning only) · Operating contract + Non-negotiable verification gate (incl. receipt states) · Control-plane map: never transplant a setting · Alternative access paths: web UI / MCP / ChatGPT (route declaration + route decision table, MCP non-parity rules, ChatGPT Images 2.6, MCP execution gate)
- §1 Higgsfield: navigation/object model (Elements, Soul ID) · **Cinema Studio 4.0: what a user sets before generation** (settings table) · **reliable user workflow** (opens with the 🟡 "Do the controls bite?" caveat) · **Seedance 2.5 Draft Mode and Flash** (draft tier, US availability) · **Seedance 2.6 and 2.6 Flash** (entries, modes, MCP media roles, credits, no Draft) · What else the current UI can do (Video model list, Genjutsu, Intone, Popcorn, Seedance 2.5 Edit, Editing Room, Short Drama Studio, Blender add-on, 3D Jutsu, 3D Angles, Relight, Layers, Upscale, Audio/Lipsync, Supercomputer) · Higgsfield MCP tool inventory (`HF-MCP@2026-12-09`) · **Higgsfield API** (`HF-API@2026-12-09`, incl. the Cinema Studio 4.0 endpoint) · **Seedance 2.5 mode id ↔ UI label** · Output configuration (native 4K, Bitrate) · learning sources
- §2 fal.ai: Seedance 2.5 API routes, media limits, draft completion and moderation · Seedance 2.6 endpoints (no Flash/US/draft, 720p minimum, new output fields, price) · not an editing studio · browser surfaces · Playground fields · exploration→integration · API workflow · correct/incorrect advice · current endpoint families (Kling 4/3, H3, HappyWan, Omni, Veo 3.1) · learning sources
- §3 Runway: surface selection · Tool Mode (Gen-4 Image, Gen-4.5 video, Export) · Apps · Edit Studio/Aleph 2.0 · Agent & Workflows · third-party models and finishing tools · long-form rule · learning sources
- §4 OpenArt — navigation/persistent assets · Create Image · Video routes (Create Video form, Smart Shot/edit/extensions) · Director · Characters/Worlds/Brand · platform facts · learning sources
- §5 Arcads — purpose · which form owns which choice · safe ad loop · agent/MCP boundary · learning sources
- §5b Google: which surface runs Omni Flash 1.2 and Veo 3.1 (Flow, Gemini app, Gemini API, Gemini Enterprise Agent Platform, hosts) · Flow modes, V2V edit, credits, regional limits
- §5c Kling: own web app (Omni Reference vs Keyframes) and API · host differences
- §5d ByteDance first-party Seedance surfaces: Dreamina / CapCut (incl. Seedance 2.6 page) · BytePlus ModelArk API (task type and intent words, Seedance 2.6 and 2.6 Flash status and prices, ratios, retention)
- ChatGPT / GPT Image 2.6: no numbered §; its platform section is §0 'ChatGPT native image generation' (+ control-plane row and ledger key `CGPT-IMG@…`).
- §6 Cross-platform routing — choose by request · continuity by platform · safe production loop
- §7 Secondary-source audit · §8 Maintenance protocol

Reading rule: §0 plus the § of the platform at hand (plus §6 when choosing between platforms) satisfies "read fully" in SKILL.md's routing table for this file. Web-only run: skip 'Verified MCP routes' and 'MCP execution gate'. MCP run: read those two plus the platform §'s mode/label table.

## Version & evidence record — mandatory for every platform claim

Every saved capability, workflow, setting, limit or MCP instruction carries the RECEIPT line exactly as defined in SKILL.md Scope & version (KEY first) or inherits it from the nearest **Version scope** blockquote.

**KEY grammar.** `<LEDGER-PREFIX>@<YYYY-MM-DD>`: the prefix from the ledger below (`HF-CS4`, `HF-WEB`, `HF-MCP`, `HF-API`, `FAL-MCP`, `OA-WEB`, `CGPT-IMG@gpt-image-2.6` …), the date = the day YOU checked the live surface (`HF-CS4@2026-09-10` = Cinema Studio 4.0 rechecked on 2026-09-10). A surface with no ledger prefix gets `<PLATFORM>-<SURFACE>` in ASCII capitals (`DREAMINA-WEB`) plus a full RECEIPT line in bible section B1b. For MCP also keep the server URL, the exposed tool/schema set and the billing route. The ledger keys below are the skill's own snapshot at their dates; a paid run mints a project KEY with today's check date. `UI-WF@2026-09-04` is this file's document ID, never a receipt KEY.

Do **not** manufacture a UI version where the provider publishes none. Record it as `unversioned web UI @ YYYY-MM-DD` plus the exact URL and selected model/mode. For a model/API, record the exact endpoint/model ID and mode. For MCP, record the **server URL**, documented tool/schema set, authentication/account/workspace context, and checked date; a server URL alone is not a version.

The short keys below are internal reference identifiers, not vendor version names. A statement inherits its row until a more specific Version scope says otherwise. Any UI/model/MCP fact that cannot be assigned one of these scopes is **unverified**, not “current.”

| Reference key(s) | Exact scope/version basis | Evidence and refresh trigger |
|---|---|---|
| `HF-CS4@2026-09-04`; `HF-WEB@2026-09-04` | `HF-CS4` = Higgsfield **Cinema Studio 4.0**. `HF-WEB` = other unversioned Higgsfield web tools (Video, Image, Audio, Edit, Upscale, etc.) captured at the check date. | [4.0 guide, published 12 Aug 2026, modified 31 Aug 2026](https://higgsfield.ai/blog/cinema-studio-4-0), [live shell](https://higgsfield.ai/generate/video) and [changelog](https://www.higgsfield.company/creator-hub/changelog) (newest entry 1 Sep 2026, Genjutsu) — all re-read 4 Sep 2026. Recheck after any Cinema release/changelog entry or tool-page change. |
| `HF-CS4@2026-12-09`; `HF-WEB@2026-12-09` | Same scopes as the 2026-09-04 row, re-read from vendor pages only: Cinema Studio 4.0 is still the current CS version (no newer CS entry in the changelog). Applies to the passages that cite it (Draft Mode, Flash, native 4K, Bitrate, Editing Room, Short Drama Studio, Intone, Genjutsu Lite/Restyle, Elements fields, Soul ID scope, Popcorn modes, CS 4.0 vendor tests and prices, US availability); navigation and labels not named there keep the 2026-09-04 key. | [Changelog](https://www.higgsfield.company/creator-hub/changelog) (entries through 2026-12-09, read via a structured changelog feed) · [CS 4.0 complete guide, 2026-10-27](https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide) · [cinematic tutorial with vendor A/B tests, 2026-11-05](https://higgsfield.ai/blog/cinema-studio-4.0-full-tutorial) · [consistent characters and locations, 2026-11-04](https://higgsfield.ai/blog/consistent-characters-locations) · [Editing Room, 2026-11-21](https://higgsfield.ai/blog/higgsfield-editing-room) · [Short Drama Studio](https://higgsfield.ai/blog/higgsfield-short-drama-studio) · [Seedance 2.5 pricing, 2026-10-20](https://higgsfield.ai/blog/seedance-2-5-pricing-2026) · [Soul ID help, modified 2026-11-11](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-create-and-use-a-soul-id-character), all read 2026-12-09 [H-off]. The signed-in or signed-out shell was NOT re-read. |
| `HF-MCP@2026-09-04` | Higgsfield MCP at `https://mcp.higgsfield.ai/mcp`; provider guide published 1 Aug 2026, last updated 1 Sep 2026; a Higgsfield CLI (github higgsfield-ai/cli) exists for Claude Code/Codex users (MCP & CLI page). | [MCP differences guide](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp). Recheck its exposed operations and billing before use. |
| `HF-MCP@2026-09-12` (tool-list read) | Higgsfield MCP as loaded as a hosted MCP connector in an agent session on 2026-09-12 (identified by its tool descriptions; server URL not exposed in-session). Exposed operations: §1 'Higgsfield MCP tool inventory' (now at `HF-MCP@2026-12-09`, which lists what has gone since). | Session tool inventory, live-checked 2026-09-12. Billing route: the connected account's credits. Recheck the list on every MCP session (MCP execution gate). |
| `HF-MCP@2026-12-09` (tool-list read) | Higgsfield MCP as loaded as a hosted MCP connector in an agent session on 2026-12-09: tool names and the server's instruction text read, no tool called. Supersedes `HF-MCP@2026-09-12` for the inventory (§1 'Higgsfield MCP tool inventory'). Auth: Higgsfield moves the MCP from Dynamic Client Registration (DCR) to a Client ID Metadata Document (CIMD); **DCR is switched off on 2027-01-01**, the server URL `https://mcp.higgsfield.ai/mcp` is unchanged; the client itself must support CIMD (its developer ships that), then the user authorizes again if prompted; reconnecting a client that still uses DCR does not migrate it 🟢 [H-off]. | [MCP moves to CIMD](https://higgsfield.ai/blog/higgsfield-mcp-moves-to-cimd) (2026-11/12, day not pinned) · session tool inventory. 🟡 Names seen, behaviour not exercised; the visible list may be account-dependent and the server offers a `get_more_tools` call. Recheck on every MCP session. |
| `HF-MCP@2026-12-10` (tools called) | Higgsfield MCP as a hosted connector in an agent session, 2026-12-09/10: `generate_video_batch` on `seedance_2_5` (`t2v`, `omni_reference` with eight `image_references`, `draft`, `draft_job_id`, `resolution`), `generate_audio_batch` on `elevenlabs_v4`, `generate_video_batch` on `veo3_1`, `kling4_0`, `gemini_omni_flash_1_2`, `grok_video_v15` and `cinematic_studio_video_4_0`, `generate_image_batch` on GPT Image 2.5/2.6, Seedream 5.5, Nano Banana 3/Pro and FLUX 3.1, `models_explore`, `separate_stems`, `sandbox_exec`, `jobs_wait`, `estimate_video_cost`, `estimate_image_cost`, `balance` called for the issue #9 A/B tests. | Observed behaviour and prices: §1 'Seedance 2.5 Draft Mode and Flash'. Re-run a cost estimate before relying on the prices. |
| `HF-API@2026-09-18` | **Higgsfield API** — a standalone product launched 2026-09-16: base URL `https://api.higgsfield.ai`, console `console.higgsfield.ai`, model catalog `cloud.higgsfield.ai`; own US-dollar balance, no plan credits. Scope and schema: §1 'Higgsfield API'. | [Launch post, 16 Sep 2026](https://higgsfield.ai/blog/higgsfield-api), [help-centre article](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-the-higgsfield-api), [docs](https://docs.higgsfield.ai/docs) with its [agent index](https://docs.higgsfield.ai/docs/llms.txt) and the per-model pages of the catalog — read 18 Sep 2026; no API call was made. Two days old at the check date: re-read the model page before every first use. |
| `HF-API@2026-12-09` | Higgsfield API model pages: Seedance 2.5 `reference-to-video`, `video-edit`, `video-extend` and Cinema Studio 4.0 `generate`, schema observed 2026-12-09; no call made (the API bills). The Seedance 2.5 `text-to-video` / `image-to-video` schemas, upload types, mechanics, price and catalog were NOT re-read: they keep `HF-API@2026-09-18`. Scope: §1 'Higgsfield API'. | [Seedance 2.5 model page](https://docs.higgsfield.ai/docs/models/seedance-2-5) (+ `/reference-to-video`, `/video-edit`, `/video-extend`) · [Cinema Studio 4.0 generate](https://docs.higgsfield.ai/docs/models/cinema-studio-4/generate) [H-off]. Playground at console.higgsfield.ai. |
| `HF-BRIDGE-MCP@2026-09-04` | Higgsfield Blender **Bridge** MCP at `https://bridge.higgsfield.ai/mcp`, paired with the Blender add-on (higgsfield.ai/plugins/blender); unversioned, add-on page re-read 2026-09-04 [P50] (same URL also serves the After Effects plugin connector, changelog 13 Jul 2026). Tool/schema list NOT documented publicly — read it in the connected session (MCP execution gate step 2). | [Add-on page](https://higgsfield.ai/plugins/blender) · sources.md P50. Recheck exposed tools, credit price on Generate and plan-level exclusions before use. |
| `FAL-API@2026-12-17` | fal.ai API, Seedance 2.5. Exact endpoint IDs, task and limits in §2. Standard, US and Flash have separate schemas. | 🟢 [F] Public schemas linked below. Recheck the chosen endpoint and quote before spending. No account or UI check implied. |
| `HF-WEB@2026-12-17` / `HF-API@2026-12-17` / `BYTEPLUS-API@2026-12-17` | Seedance 2.5 media budgets only. Other controls retain their own receipts. | 🟢 [H-off, BD-off] [Product](https://higgsfield.ai/seedance-2.5), [reference API](https://docs.higgsfield.ai/docs/models/seedance-2-5/reference-to-video), [edit](https://docs.higgsfield.ai/docs/models/seedance-2-5/video-edit), [extend](https://docs.higgsfield.ai/docs/models/seedance-2-5/video-extend), [ModelArk guide](https://docs.byteplus.com/en/docs/ModelArk/2607689). See ch. 12b. |
| `FAL-WEB@2026-09-04`; `FAL-MCP@2026-09-04` | fal Playground/Sandbox are unversioned schema-driven UIs; an exact **endpoint ID + current schema** is the effective version. MCP is `https://mcp.fal.ai/mcp` (Streamable HTTP, Bearer FAL key). | [Playground UI mapping](https://fal.ai/docs/documentation/development/handle-inputs-and-outputs) and [MCP tool reference](https://fal.ai/docs/documentation/setting-up/mcp). Re-fetch the selected endpoint schema on every paid run. |
| `FAL-WEB@2026-12-09` (endpoint schemas) | OpenAPI schemas retrieved 2026-12-09 for `kling/v4/text-to-video`, `kling/v4/reference-to-video`, `fal-ai/kling-video/v3/pro/text-to-video`, `minimax/h3/text-to-video`, `minimax/h3/reference-to-video`, plus the live explore pages for Google and HappyWan. Applies to those endpoint IDs only (§2 'Current endpoint families'); Playground/Sandbox UI behaviour and the MCP keep their 2026-09-04 keys. | `https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=<id>` · [Google explore page](https://fal.ai/explore/google) · [HappyWan](https://fal.ai/happy-wan) [F]. Re-fetch the schema on every paid run. |
| `RW-WEB@2026-09-04`; `RW-MCP@2026-09-04` | Runway’s web suite is unversioned; model/tool names (e.g. Gen-4.5, Act-Two, Aleph 2.0) are the specific version identifiers. MCP is `https://mcp.runwayml.com/mcp` (Streamable HTTP only). | [current Gen-4.5 guide](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5) and [MCP guide](https://help.runwayml.com/hc/en-us/articles/51931843164691-Connecting-to-Runway-MCP). Recheck the active model/tool and plan. |
| `RW-WEB@2026-12-09` (changelog read) | Runway's changelog moved with the domain to runway.com (entries through 2026-12-08); the Gen-4.5 help article is unchanged. Applies to §3 'Third-party models and finishing tools' and to the changelog-dated additions in the Runway MCP row. Act-Two, Aleph 2.0 / Edit Studio, Apps and the MCP guide were NOT re-read: they keep the 2026-09-04 keys. | [Changelog](https://runway.com/changelog) · [Gen-4.5 guide](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5) · [HappyWan on Runway Dev, 2026-12-08](https://dev.runway.com/learn/happywan-api) [R-off]. |
| `OA-WEB@2026-09-04`; `OA-MCP@2026-09-04` | OpenArt Suite forms are unversioned and model/mode-selected; MCP is `https://mcp.openart.ai/mcp`. | [current Video form](https://openart.ai/suite/create-video) and [MCP page](https://openart.ai/mcp/). Recheck selected workspace, current model form and MCP tool availability. |
| `OA-WEB@2026-12-09` (logged out) | 🟡 A LOGGED-OUT read of the Create Video form plus two model pages. It does not replace `OA-WEB@2026-09-04` for the signed-in form (the logged-out view redirected to a different model page, §4); re-read signed in before changing a form value. | [Create Video](https://openart.ai/suite/create-video) · [Kling 4.0 model page](https://openart.ai/ai-model/kling-4-0) · [HappyWan model page](https://openart.ai/ai-model/happy-wan) [P79]. |
| `AR-WEB@2026-08-31`; `AR-MCP@2026-08-31` | Arcads Studio/Mark/Workflow web surfaces are unversioned. Its current Getting Started guide is dated 2 Jul 2026; MCP (`https://mcp.arcads.ai`) guide published 26 Jun 2026, read 2026-08-31. | [Getting Started](https://intercom.help/arcads/en/articles/14531683-getting-started-with-arcads) · [MCP guide](https://intercom.help/arcads/en/articles/15655699-arcads-mcp). Recheck exposed MCP tools before relying on Studio parity. |
| `FLOW-WEB@2026-12-09`; `GEMINI-APP@2026-12-09`; `GEMINI-API@2026-12-09`; `GEAP@2026-12-09` | Google's video surfaces (§5b): `FLOW-WEB` = Flow web app (unversioned; model menu, modes, credits, regions); `GEMINI-APP` = consumer Gemini app; `GEMINI-API` = Gemini API / AI Studio (model IDs and deprecations); `GEAP` = Gemini Enterprise Agent Platform, the former Vertex AI (Veo 3.1 GA models, extend). | Flow help: [models](https://support.google.com/flow/answer/16352836), [credits](https://support.google.com/flow/answer/16526234), [edit](https://support.google.com/flow/answer/16935718), [regions](https://support.google.com/flow/answer/16353544) · [Gemini app video](https://gemini.google/overview/video-generation/), [help](https://support.google.com/gemini/answer/16126339) · AI Studio [deprecations](https://aistudio.google.com/docs/deprecations), [video](https://aistudio.google.com/docs/video), [Omni](https://aistudio.google.com/docs/omni) · Enterprise [Veo 3.1 generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate), [extend videos](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos) · [Omni 1.2 Flash launch, 2026-11-05](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/), all read 2026-12-09 [G-off]. Recheck the model menu before every Flow run: Google changed it on 2026-11-05 and again on 2026-12-05. |
| `KLING-WEB@2026-12-09`; `KLING-API@2026-12-09` | Kling's own web app (Kling 4.0 entries, toggles, finishing) and the Kling API (Kling 4.0 endpoints and content types) (§5c). | [Kling 4.0 user guide, 2026-11-04](https://kling.ai/quickstart/kling-4-model-user-guide) · [Kling 4.0 release note, 2026-10-15](https://kling.ai/release-note/release-notes/Kling_4) · [release-notes index](https://kling.ai/release-note/release-notes) · [Kling 4.0 API usage guide](https://kling.ai/document-api/api/usage-guide/kling-4-0) (undated, read 2026-12-09) · [Dolby Vision, 2026-12-01](https://kling.ai/blog/kling-ai-integrates-dolby-vision-for-ai-video-creation) [K-off]. |
| `BYTEPLUS-API@2026-12-20`; `DREAMINA-WEB@2026-12-20`; `HF-WEB@2026-12-20`; `HF-MCP@2026-12-20`; `FAL-API@2026-12-20`; `RW-WEB@2026-12-20`; `OA-WEB@2026-12-20` | Seedance 2.6 and 2.6 Flash launch facts only (announced 2026-12-16): model ids, tasks, resolutions, reference limits, Draft status, prices. `HF-MCP@2026-12-20` = `models_explore get` on `seedance_2_6`, no generation; `FAL-API` = the three 2.6 OpenAPI schemas; `OA-WEB` = model list only. Every other control keeps its own key. | 🟢 [BD-off, H-off, F, R-off] [BytePlus 2.6 and 2.5 tutorial](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6) · [API reference](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/create-video-generation-task-api) · [pricing](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/model-pricing) · [Volcano Engine tutorial](https://ark.volcengine.com/region:cn-beijing/docs/seedance-2-5-and-2-6) · [Dreamina 2.6](https://dreamina.capcut.com/seedance/seedance-2-6) · [Higgsfield launch post](https://higgsfield.ai/blog/seedance-2-6-on-higgsfield) · [fal schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=bytedance/seedance-2.6/reference-to-video) · [Runway](https://runway.com/product/seedance-2.6), all read 2026-12-20. Four days after launch: re-read before a paid run, above all Flash API status and Draft. |
| `DREAMINA-WEB@2026-12-09`; `BYTEPLUS-API@2026-12-09` | ByteDance's first-party Seedance surfaces (§5d): `DREAMINA-WEB` = the Dreamina Seedance 2.5 Flash product page only (Long video, Smart Edit and CapCut not re-read); `BYTEPLUS-API` = BytePlus ModelArk Seedance API. | [Dreamina Seedance 2.5 Flash](https://dreamina.capcut.com/seedance/seedance-2-5-flash) (undated, live 2026-12-09) · [BytePlus Dreamina-Seedance-2.5 series tutorial](https://docs.byteplus.com/en/docs/modelark/seedance-2-5) (last updated 2026-12-08) [BD-off]. |
| `FILMFLOW-WEB@2026-09-07` | **FilmFlow Pro** (filmflow.pro) — unversioned web app labelled "Beta / Early Access" on the check date; a PLANNING surface, not a generation surface: script import with on-screen shot lining (every line becomes a shot-list row), storyboards bound to shots (uploaded frames, camera-move indicators, shot sizes, animatic playback with timing), scheduling/call sheets, real-time collaboration with version lock; 500 free credits, no subscription. Used only for workflows W10 stages 2–3. | [Landing](https://www.filmflow.pro/) · [Features](https://www.filmflow.pro/features) — live-checked 2026-09-07. 🟡 [PP] reported, NOT on the public pages at that date: AI-rendered storyboard frames and an interface/export; treat both as unverified — read the live app, and require the export schema of production-pipeline ch. 2 before relying on it. Recheck when the app leaves Beta. |
| `CGPT-IMG@gpt-image-2.6@2026-12-09`; `OPENAI-IMG-API@gpt-image-2.6@2026-12-09` | **Supersedes the `…@gpt-image-2.5@2026-09-09` keys.** `CGPT-IMG` = ChatGPT web/app, an unversioned chat surface running **Images 2.6** (announced 2026-11-04: "available globally today in ChatGPT and Codex across all subscription tiers on desktop, mobile, and web"). `OPENAI-IMG-API` = the OpenAI Image API / Responses image-generation tool with `gpt-image-2.6-flare` and `gpt-image-2.6-sunburst`; the 2.5 pair (`gpt-image-2.5-flare` / `-sunburst`) stays callable. `gpt-image-1`, `gpt-image-1.5`, `gpt-image-1-mini` and `chatgpt-image-latest` are shut down and `gpt-image-2` follows on 2027-02-10 🟢 [OAI-off] (dates per model: style-control §2). Outputs carried **C2PA metadata + invisible watermarking** on 2.5 ([2.5 system card](https://deploymentsafety.openai.com/chatgpt-images-2-5)); the 2.6 system card was not read 🟡 → the disclosure/archive discipline of post-audio-legal ch. 20 applies. Surface features, vendor claims and API params: §0 'ChatGPT native image generation'; model choice and edit mechanics: style-control §2. | [Images 2.6 announcement](https://openai.com/index/introducing-images-2-6/) · [OpenAI API guide](https://developers.openai.com/api/docs/guides/image-generation) (its code samples still show 2.5 IDs) · [API pricing](https://developers.openai.com/api/docs/pricing#image-generation) · [ChatGPT image-generation guide](https://learn.chatgpt.com/docs/image-generation) · [2.6 system card](https://deploymentsafety.openai.com/chatgpt-images-2-6). Announcement and API guide read 2026-12-09; the ChatGPT app itself was not opened: recheck the live app for exact controls. |

**Short form in agent output:** '`KEY` — [surface] / [model + mode] / [access route] · live-checked YYYY-MM-DD' or '… · from reference `KEY` (checked <its date>), not live-checked this session.' The stored form is the RECEIPT line. Never write the live-checked form for a check you did not perform. If a user sees a different label/dropdown/tool list, the live UI supersedes this reference and the agent mints a new project KEY with today's check date per the KEY grammar above and records its RECEIPT line in bible section B1b.

## Operating contract for an agent

These products do not expose the same kind of control. Treat the following distinction as a hard routing rule.

| Platform | What the user is actually using | Best interpretation for an agent |
|---|---|---|
| **Higgsfield** | A film-production workspace plus separate image/video/edit tools. Cinema Studio 4.0 exposes a cinematic control surface around selectable models. | Route a scene/project to Cinema Studio; put film grammar into its selectors and the story/action into the prompt. |
| **fal.ai** | A model/API marketplace. Its browser UI is a test bench whose form is generated from each endpoint’s schema. | Route to a named model endpoint and inspect its exact schema. Do **not** describe fal as a film editor or assume a common set of controls. |
| **Runway** | A creative suite with free-form Tool Mode, task-specific Apps, a conversational Agent, a node editor (Workflows), and a lightweight timeline. | Choose the surface first: single asset, a named task, conversational production, or reusable automation. |
| **OpenArt** | An aggregated creative suite: single-shot image/video tools, saved Characters/Worlds/Brand Kit, structured tools, and the chat-based Director. | Choose between a shot-level tool and Director; retain recurring assets in the platform library rather than re-describing them every time. |
| **Arcads** | A performance-marketing/UGC production platform: product assets, image/video models, AI Actors, scripts/voices, localization, an ad agent, and reusable node workflows. | Choose the ad-production surface first: hands-on Studio, a Talking/Animated Actor, B-roll, Translate, Mark Agent, or a Workflow. It is not a general cinematic-film studio. |
| **ChatGPT** | A conversational image-generation surface running **Images 2.6** (`gpt-image-2.6` family; model choice: 'ChatGPT native image generation'), plus an optional host for connected third-party MCP apps. | Use it for conversational still creation/editing and reference-guided iteration. ChatGPT-native image generation is not a video generator and does not inherit an MCP provider’s web UI. |

### Non-negotiable verification gate

Before telling a user that an option is available—or spending credits—an agent must do all of the following.

1. Identify **platform + surface + selected model + mode**. “Use Seedance” is insufficient: Seedance in an OpenArt video tool, in fal’s Playground, and inside Higgsfield are different UIs with different inputs and price/resolution choices.
2. Read the visible model/settings panel and plan entitlement. Aggregators add and remove models, formats, reference counts, durations, and price tiers frequently.
3. Read the upload hint in the active UI. It is the source of truth for accepted format, length, resolution, reference count, and file size.
4. Read the displayed credit/cost estimate immediately before Generate/Run. Do not calculate cost from old tutorials.
5. If a capability is not visible in the selected mode or current official docs, phrase it as a question for the user (“does your dropdown show …?”), not a proposed workflow.
6. Do not transfer an option from an older version or a different product. Examples: Runway Gen-3 is retired; OpenArt Workflows were sunset; Higgsfield Cinema Studio 3.5 restrictions do not define Cinema Studio 4.0.
7. **Receipt state.** Write it in one of the two states of SKILL rule 17 (`live-checked <date>` | `from reference <KEY>`); the ledger above is the 'newest stored receipt' when no bible B1b row exists. Ask the director for a live value only when the route itself is in doubt — never as a gate before drafting; "current" without a receipt is not a production claim.

This document deliberately distinguishes **verified current controls** from **model-dependent controls**. A model-dependent field is not a promise that every dropdown selection supports it.

---

## Control-plane map: never transplant a setting

A product can place the same underlying model in more than one surface. The name of a model alone is therefore never an instruction. The agent must address every proposal as:

> the RECEIPT line's platform → access route → workspace/project → surface/tool → model → mode chain, plus the setting name

For example, “set `Lens: Vintage Anamorphic` in **Higgsfield → Cinema Studio 4.0**” is valid. “use a vintage-anamorphic Lens setting with **Seedance**” is not: it falsely turns a Cinema Studio control into a Seedance parameter. If the user has selected Seedance inside Cinema Studio, describe it as a **Cinema Studio control applied by that surface**, not as a native Seedance field.

| Control plane | Verified user-selectable scope | What must not be inferred or mixed in | Version scope to cite |
|---|---|---|---|
| **Higgsfield → Cinema Studio 4.0** | Film-direction panels: Genre, Era, Tempo, named-character Emotion Wheel, Colour Palette, Lighting, Camera type, Lens, Aperture, Camera movement, references and project/Element context. | These are **Cinema Studio controls**. Do not call them standalone Seedance, Kling, Veo, FLUX, or fal parameters. Over the Higgsfield API they exist only as parameters of the Cinema Studio 4.0 endpoint (§1 'Higgsfield API'), without the Emotion Wheel. | `HF-CS4@2026-09-04 / Cinema Studio 4.0` (API: `HF-API@2026-12-09`) |
| **Higgsfield → Video → Seedance 2.5** | A named video-model surface: prompt, optional source/reference media, and the currently exposed Seedance mode controls. the Seedance 2.5 product page documents 50 multimodal references (ByteDance class split 30 image / 10 video / 10 audio — video-prompting ch. 14b), native audio, R2V motion guidance (= `omni_reference`, mode table in §1), and region edits as Seedance 2.5 capabilities. | Do not promise Cinema Studio’s Genre/Era/Tempo/Emotion Wheel/camera/lens/aperture panels here. Do not call its image/video/reference behaviour a FLUX workflow. | `HF-WEB@2026-09-04 / Video / Seedance 2.5 / active mode` |
| **Higgsfield → Image → FLUX.2** | A named **image**-model surface. Current Higgsfield categorises FLUX.2 with Image Models and describes reference-led image creation/editing. | FLUX.2 is not a Cinema Studio film-control panel and not a text-to-video model. Never attach video duration, camera movement, native-audio, or Cinema Studio settings to it. | `HF-WEB@2026-09-04 / Image / FLUX.2 / active mode` |
| **Higgsfield → Upscale → FLUX 3 Video Upscaler** | A distinct video-finishing tool: source clip, **Precise** or **Creative** mode, and optional Creative prompt guidance. | This is not FLUX.2 image generation and not Seedance video generation; do not suggest reference-image, cast, Cinema, or shot-planning settings unless the active Upscaler screen itself exposes them. | `HF-WEB@2026-09-04 / Upscale / FLUX 3 Video Upscaler / Precise|Creative` |
| **Higgsfield → Audio / Lipsync Studio / Relight / Colour Palette / Layers / Editing Room** | Separate specialist forms for voice, lip sync, video light/grade, image decomposition/editing, and per-moment video-to-video edits of an uploaded clip (Editing Room). | An Audio/Lipsync, Relight, grade, Layer or Editing Room setting is not a generation-model field; the Editing Room brush mask is not a Seedance 2.5 Edit control. Route the user to the specialist tool instead of stuffing the request into a T2V prompt. | `HF-WEB@2026-09-04 / named specialist tool` (Editing Room: `HF-WEB@2026-12-09`) |
| **fal.ai → exact endpoint → Playground/Sandbox** | Only fields rendered from that endpoint’s current schema. An endpoint may offer a prompt, enum, seed, upload, mask, audio, or visual camera widget—or none of these. | No global fal “video settings,” Cinema-like studio controls, or endpoint parity. A field from `provider/model-A` cannot be proposed for `provider/model-B` without its schema. | `FAL-WEB@2026-09-04 / endpoint_id / schema retrieval date` |
| **Runway → Tool Mode / named App / Agent / Workflow node** | The selected surface owns the form: e.g. Gen-4 Image, Gen-4.5 video, Act-Two, Aleph Edit Studio, an App task form, or node ports. | An App capability is not automatically a Gen-4.5 option; Agent preference is not a reusable Tool Mode parameter; Gen-4 Image reference controls are not Gen-4.5 editing controls. | `RW-WEB@2026-09-04 / named surface / named model + mode` |
| **OpenArt → named tool → selected model → mode** | The Video/Image/Smart Shot/Edit/Director form selected by the user, plus saved assets. Its model picker can change the visible inputs. | A Start/End Frame, Smart Shot, Director, or Edit Video setting is not a universal “OpenArt Seedance” field, even when the same provider model name is displayed. | `OA-WEB@2026-09-04 / URL / selected model + mode` |
| **Arcads → Studio / AI Actor mode / B-roll / Translate / Mark / Workflow** | A product-ad control plane. Each route owns separate fields: image model/prompt, actor/voice/script/emotion, movement, B-roll model, locale/accent, conversational campaign brief, or nodes. | An Arcads actor, script emotion, subtitle, translation, or Workflow-node option is not a Seedance/FLUX/Cinema parameter—and an underlying video-model choice does not make all Arcads ad tools available in that model form. | `AR-WEB@2026-08-31 / named Arcads surface / active model or node` |
| **ChatGPT → ordinary chat → built-in image generation** | Natural-language prompt; attached reference image(s); conversational, targeted follow-up edits. The built-in route runs **Images 2.6** (`gpt-image-2.6` family). | It has no native video-generation route in this reference. Do not call a connector automatically and do not represent another provider’s model/mode/asset controls as native ChatGPT controls. | `CGPT-IMG@gpt-image-2.6@2026-12-09 / native chat` |
| **Google → Flow / Gemini app / Gemini API / Enterprise platform** | Each surface owns its model menu and modes (§5b): Flow's Frames-to-Video, Ingredients, Extend and V2V edit; the Gemini app's chat edits; the API's task parameter; the Enterprise platform's Veo 3.1 models. | A Flow mode is not a Gemini API parameter; an Enterprise-platform Veo option is not a Flow option; Omni and Veo limits never transfer to each other. | `FLOW-WEB@2026-12-09` · `GEMINI-APP@2026-12-09` · `GEMINI-API@2026-12-09` · `GEAP@2026-12-09` / model + mode |
| **Kling → web app (Omni Reference / Keyframes) or API** | Kling's own entries, toggles and API content types (§5c). | Kling's own limits are not a host's (Higgsfield, fal, Runway and OpenArt expose their own subsets and names); Omni Reference and Keyframes do not combine in one task. | `KLING-WEB@2026-12-09` / `KLING-API@2026-12-09` / entry + model |
| **ByteDance → Dreamina / BytePlus ModelArk API** | Dreamina's own Seedance forms; the BytePlus API's parameters (§5d). | Dreamina labels are not Higgsfield labels; BytePlus parameters (`omni_reference_task_type`, `draft`, `draft_task`) are not UI fields on any host. | `DREAMINA-WEB@2026-12-09` / `BYTEPLUS-API@2026-12-09` / model ID + mode |

### How an agent converts an artistic instruction into an actionable one

| User intent | Correct action | Unsafe shortcut |
|---|---|---|
| “Make it a 1980s noir shot with a slow pan.” | In **Cinema Studio 4.0**, choose Era, Genre, and the visible movement preset; use the prompt for the event and concrete period props. | Claim that Seedance/FLUX/fal has those three selector values. |
| “Use this product image and preserve its label.” | Open the selected model/mode’s reference or image-input control and inspect its current limits; use a dedicated edit/region tool if the task is local replacement. | Assume every image/video model accepts references, masks, region edits, or text fidelity. |
| “Make the actor more fearful.” | In Cinema, use the Emotion Wheel with the actual `@Element`/character reference. Else write the performance intent in the prompt and say that it is not an equivalent control. | Offer the Cinema Emotion Wheel in a standalone Seedance, FLUX, fal, Runway, or OpenArt form. |
| “Change the grade/light after we like the take.” | Use Higgsfield Relight/Colour Palette or the selected platform’s dedicated video-edit tool. | Regenerate through a video model and promise a targeted non-destructive adjustment. |

**Output values are a final-form check, not a routing signal.** Resolution, duration, quantity, price, and plan entitlement are deliberately not used to identify a workflow here. They belong to the active model/mode and subscription form; read them only after the surface and creative controls above are fixed. A displayed output dropdown can be reported as a setting **of that exact form**, never as a platform-wide or model-family guarantee.

The Higgsfield split above is supported by the current product taxonomy, which lists Cinema Studio separately from Video Models and Image Models, and by the current Seedance/FLUX/FLUX-upscaler material. [Higgsfield model categories](https://higgsfield.ai/creator-hub/help-center/ai-models) · [Seedance 2.5](https://higgsfield.ai/seedance/2.5) · [FLUX.2 guide](https://higgsfield.ai/blog/FLUX-2-is-on-Higgsfield-Full-Guide) · [FLUX 3 Video Upscaler update](https://www.higgsfield.company/creator-hub/changelog)

---

## Alternative access paths: web UI, MCP, and ChatGPT

> **Version scope:** Each connector row below uses the matching `*-MCP` key in the version ledger; native ChatGPT uses `CGPT-IMG@gpt-image-2.6@2026-12-09`; API-only fields use `OPENAI-IMG-API@gpt-image-2.6@2026-12-09`. A connector is revalidated in the connected session, not merely by this dated page.

**MCP is an alternative way to make the provider generate media; it is not a mirror of the provider’s web UI.** A connected agent can take a prompt/reference and run a provider operation without opening a browser tab. That is useful for an agentic workflow, but it creates a separate control plane with its own tool list, authentication, billing and result destination. A missing MCP tool, a plan restriction, or a different account/workspace is a real capability boundary—not something the agent may fill in with web-UI knowledge.

### Mandatory route declaration

Before any generation, state one of these exact routes in the proposal and user-facing activity log:

1. **Web:** the RECEIPT chain with access route = web UI.
2. **MCP:** the RECEIPT chain with access route = MCP.
3. **ChatGPT native:** the RECEIPT chain with access route = ChatGPT.
4. **API (OpenAI, Higgsfield, fal, Google, Kling, BytePlus, Runway Dev):** the RECEIPT chain with access route = API, naming the provider.
5. **Plugin:** the RECEIPT chain with access route = plugin.

Do not collapse (2) into (1), or (3) into (4). In particular, a ChatGPT subscription/session does not prove access to the user’s Runway, Higgsfield, OpenArt, Arcads, or fal billing/workspace; an API key/billing relationship is also separate from ChatGPT plan availability. Ask the user to choose/sign in/switch workspace when that identity is not visible.

**Route decision** — settle the route before the receipt is written:

| Route | Choose when | Never when |
|---|---|---|
| **Web UI** | The run needs a surface-only control or asset (Cinema Studio panels, Elements/Soul ID, OpenArt Character/Smart Shot, Runway Apps or Explore Mode), or a web-only Unlimited allowance should bill it. DEFAULT when both routes apply, because the receipt is read off the live form (rule 17). | — |
| **MCP** | The director has approved standard-credit billing, the operation is in the live tool list (execution gate) and the output is needed in context for a chain or batch. | A web-only feature above is required. |
| **Plugin** (Blender/Bridge, Premiere/AE) | The work starts in that host file — blockout, timeline delivery/Reframe. | Generation a web Unlimited plan would cover (plugins bill standard credits). |
| **Higgsfield API** | Generation runs inside the director's own code or pipeline, or a batch must run unattended on a separate US-dollar balance with a cost estimate per request. Cinema Studio 4.0 is reachable with its film controls (§1 'Higgsfield API'). | The Elements library or Soul ID is required (not documented for the API), the Emotion Wheel is required (no API parameter), Draft Mode or Seedance 2.5 Flash is required (no API workflow), the take needs more than 1080p on Seedance 2.5 or more than 720p on Cinema Studio 4.0 (`HF-API@2026-12-09`), or the model is not in the catalog (Veo, Nano Banana and GPT Image were not announced for it, `HF-API@2026-09-18`). |

MCP, plugins and Canvas always bill standard credits; web-only Unlimited does not apply. The Higgsfield API bills neither: it has its own dollar balance.

### Verified MCP routes and their non-parity rules

| Provider MCP | What the current connector can do | Account/workspace and UI boundary an agent must observe | Version scope to cite |
|---|---|---|---|
| **Higgsfield MCP**: `mcp.higgsfield.ai/mcp` | Generate images, video, Soul characters and audio, manage Elements, run Editing Room, Canvas and preset workflows (incl. Short Drama by chat), estimate cost and check the balance, through OAuth to an existing Higgsfield account. Client registration moves to CIMD; DCR is switched off on 2027-01-01, so before then the MCP client must be updated to a CIMD-capable version, after which the user authorizes again if prompted 🟢 [H-off]. Outputs appear in Higgsfield Assets. | It is an automation route, not a Cinema Studio panel (billing: route table above). Do not infer Cinema project, camera/Emotion Wheel, finishing-tool, or web-plan behaviour from a successful MCP generation. Without a named model the generate tools fall back to the server default `auto`: always pass the model the slate names (🟡 server instruction text, `HF-MCP@2026-12-09`). | `HF-MCP@2026-12-09 / exposed operation` |
| **Higgsfield Bridge MCP** — `bridge.higgsfield.ai/mcp` | Lets a host agent (any MCP host's custom connector) build and edit gray-box scenes, cameras and cuts in the OPEN Blender file through the add-on; the add-on's tabs then generate/render. | Not the generation MCP: no image/video generation or credit tools verified on this server; output is the open .blend / playblast, not Higgsfield Assets; requires add-on installed and logged in (billing: route table above). Exposed tool list unverified — read in session. | `HF-BRIDGE-MCP@2026-09-04 / exposed tool` |
| **fal MCP** — `mcp.fal.ai/mcp` | Eleven documented tools (2026-09-04): `search_models`, `get_model_schema`, `get_pricing`, `search_docs`, `recommend_model`, `run_model`, `submit_job`, `check_job`, `get_job_result`, `cancel_job`, `upload_file`. | It is a stateless API path using the user’s **FAL API key**. It can expose any API field only after `get_model_schema`; it is not the Sandbox/Playground comparison UI, generation gallery, or a shared film workspace. | `FAL-MCP@2026-09-04 / endpoint_id + schema retrieval date` |
| **Runway MCP**: `mcp.runwayml.com/mcp` | Generate images/videos in an MCP-capable agent after signing in to the Runway app account; model availability is plan-dependent (agent-selectable models listed 2026-09-04: Seedance 2.0, Kling, Gen-4.5, Veo, GPT image 2, Nano Banana Pro). The changelog adds Seedance 2.5 (2026-08-11), Grok Imagine 1.5 (2026-08-13), Workflows (2026-08-20), HDR conversion (2026-08-28), Kling O3 4K / O3 Standard / 3.0 Standard / 3.0 Motion Control (2026-09-18), read-only Brand Kits (2026-09-22), GPT Image 2.6 (2026-11-09), Gemini Omni 1.2 Flash (2026-11-10) and 3D model generation (2026-11-18) 🟢 [R-off, `RW-WEB@2026-12-09`]. OpenAI shuts `gpt-image-2` down on 2027-02-10 [OAI-off]. | It spends Runway credits, and **Explore Mode is explicitly unsupported** through MCP. Use Streamable HTTP only. Do not promise the full Tool Mode/App/Agent/Workflows/Timeline experience through the connector. "Kling O3" is Runway's label; its mapping to Kling's own model names is unverified (§5c). | `RW-MCP@2026-09-04 / named model + mode` (additions: `RW-WEB@2026-12-09`) |
| **OpenArt MCP** — `mcp.openart.ai/mcp` | Generate images/video/I2V, discover models, use library assets/references, upload files, inspect credits, switch workspaces and organize projects via OAuth. Results are saved to the connected OpenArt library/workspace. | On managed plans, an owner/admin must add the connector and each member signs in to an OpenArt account; verify the active workspace. **Character and Smart Shot are explicitly not yet available through MCP** (roadmap), even though they exist in the web suite. | `OA-MCP@2026-09-04 / workspace + exposed tool` |
| **Arcads MCP** — `mcp.arcads.ai` | Create AI video ads from a supported MCP client using the connected Arcads account. | An active Arcads subscription and remaining Arcads credits are required. The current public MCP guide still says examples are forthcoming, so do not infer full Studio/Mark/Workflow/actor-tool parity; inspect the exposed tools and retain the ad-review boundary. | `AR-MCP@2026-08-31 / exposed tool` |

[Higgsfield MCP differences](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp) · [fal MCP tool reference](https://fal.ai/docs/documentation/setting-up/mcp) · [Runway MCP guide](https://help.runwayml.com/hc/en-us/articles/51931843164691-Connecting-to-Runway-MCP) · [OpenArt MCP](https://openart.ai/mcp/) · [Arcads MCP](https://intercom.help/arcads/en/articles/15655699-arcads-mcp)

### ChatGPT native image generation: ChatGPT Images 2.6

Treat **ChatGPT itself** as a first-class *still-image* route. In a normal ChatGPT chat, the user can describe an image, attach reference image(s), then request iterative or targeted edits in the same conversation. The current built-in surface is **Images 2.6** (announced 2026-11-04 for ChatGPT, Codex and the API; it supersedes Images 2.5 of 2026-09-08). Its API models are `gpt-image-2.6-flare`, the fast one ("as little as six seconds" at low quality, better poster and product layouts), and `gpt-image-2.6-sunburst`, "higher-quality image generation and even greater image consistency across edits" at medium or high quality; which to pick for asset work: style-control §2. This is appropriate for concept frames, plates, product/still iteration and image edits before handing an approved result to a video platform. It is **not** a native replacement for Seedance, Cinema Studio, an Arcads actor, or any other video/film workspace. [ChatGPT image-generation guide](https://learn.chatgpt.com/docs/image-generation)

Surface features [OAI-off], recheck the live app for exact controls: **Sketch** (draw in chat via `@Sketch` as a visual guide), **Templates** (Poster, Merch, flyers, product photos), on-image **comments** for focused edits and shareable prompts (all announced with 2.5); image **markup** ("already available in ChatGPT" per the 2.6 announcement, now also in the API); **GIF** output (2.6: "animated storyboards to explore character movement before video production", production-pipeline ch. 9); saved reference images recalled by name (🟡, not in the announcement). **Vendor improvement claims, [OAI-off] first-party but 🔴 until a production A/B:** 2.5 over 2.0: about 50% lower latency, better identity preservation from reference photos, edit locality, multi-turn edit consistency, text, complex layouts, transparent backgrounds, steadier style hold; 2.6 over 2.5: 50% faster again and more consistency across edits. The claims that matter for asset work and the [PP] defaults that hold until they are measured: style-control §2 (edit locality: image-model-logic 24g). 🟡 Named early 2.5 customers included Higgsfield, Adobe, Manus and Runway (testimonials, not evidence). [Images 2.6 announcement](https://openai.com/index/introducing-images-2-6/) · [Images 2.5 announcement](https://openai.com/index/introducing-chatgpt-images-2-5/)

| User request | Agent-safe ChatGPT route | Do not claim |
|---|---|---|
| Create or revise a still image conversationally | Use native ChatGPT image generation with a concrete prompt; attach a source/reference image for transform/extension; make small targeted follow-up edits and review the result. | That the chat exposes a named video model, Cinema camera controls, a persistent provider project, or exact external-platform reference semantics. |
| Produce a video from chat | Use a named, authenticated **provider MCP** or the provider's **ChatGPT plugin** (Higgsfield's plugin, built on OpenAI's extensions feature, runs presets, 3D Angles and an After Effects agent, changelog 2026-10 🟡 [H-off]; Runway's MCP for ChatGPT carries Ad Director, 2026-11-13 [R-off]) only if it is available and the user selects/authorizes it; state the provider and its workspace/credits. | That “ChatGPT” alone generates the video, or that an OpenArt/Runway/Higgsfield connector inherits the ChatGPT-native GPT Image 2.6 controls. |
| Automate/batch GPT Image 2.6 | Use the OpenAI **Image API** for one-shot generate/edit requests (`gpt-image-2.6` family, the 2.5 pair still callable; model choice: style-control §2), or the **Responses API** image-generation tool for multi-turn programmatic editing. | That ChatGPT plan limits, API keys, API billing, outputs, or model setting UI are interchangeable. |

In ChatGPT web, image availability and usage limits are plan/workspace dependent. For programmatic use, the current OpenAI docs distinguish the Image API (direct choice of `gpt-image-2.6-flare` or `gpt-image-2.6-sunburst`, or the 2.5 pair) from the Responses API (a mainline model invokes an image-generation tool); both are a different account/billing/control path from ordinary ChatGPT use. The Image API documents `size` (`1024x1024` / `1536x1024` / `1024x1536`, or a custom `WIDTHxHEIGHT` in multiples of 16, aspect 1:3–3:1, neither edge > 3840 px), `quality` (`low|medium|high|xhigh|max|auto`), `background` (transparent/opaque/auto), `format` (`png|jpeg|webp`; 2.6 adds GIF and SVG output), `markup` (2.5 and 2.6) and, on 2.6, `complexity` (`low|medium|high`, default high; low for targeted edits, image-model-logic 24g); an agent proposes those only when using the API, never as ChatGPT-web dropdowns. [OpenAI image-generation API guide](https://developers.openai.com/api/docs/guides/image-generation)

### MCP execution gate

🟢 Vendor-stated form of this gate [H-off, P67]: before asking an assistant for an entire piece, run a connection test — have it inspect the available generation tools and the input requirements for the shot type, then generate ONE short sample and check three things: the reference reached the model, an output came back, the result is usable in the edit. Only then the brief.

1. Confirm the **host agent**, connector name, provider account, target workspace/project, visible credit balance and intended model/mode.
2. Read the MCP tool schema/list **in that connected session**. If it lacks the required operation, offer the provider web UI instead; do not simulate an unavailable action with prompt wording.
3. Say where the output will land: the conversation only, provider Assets/library/project, or API response URL/file. Download/upload an approved asset deliberately before chaining it to another provider.
4. Show the provider cost/credit consequence and obtain the normal generation approval. MCP convenience never authorizes unreviewed spending, batch creation, or publishing.

---

## 1. Higgsfield — Cinema Studio 4.0 and adjacent creation tools

> **Version scope:** `HF-CS4@2026-09-04` applies only to Cinema Studio 4.0 and its project-specific claims; `HF-WEB@2026-09-04` applies to the other Higgsfield web tools. `HF-MCP@2026-09-12` (tool list) supersedes `HF-MCP@2026-09-04` (provider guide) and applies only when explicitly named. Cinema-specific controls never inherit into standalone Video/Image/Audio/Edit tools. `HF-BRIDGE-MCP@2026-09-04` applies only to the Blender add-on's Bridge connector and never to `mcp.higgsfield.ai/mcp`. `HF-CS4@2026-12-09` / `HF-WEB@2026-12-09` (vendor changelog and blog re-read) apply to the passages that cite them; `HF-MCP@2026-12-09` supersedes `HF-MCP@2026-09-12` for the tool inventory; `HF-API@2026-12-09` supersedes `HF-API@2026-09-18` for the passages that cite it.

### Current navigation and object model

The signed-out Cinema Studio shell exposes **Home, My generations, My elements, My favorites, Community, Academy, and Projects**, with a project search and **New project** action. The broader product navigation (signed-out shell, 2026-09-04) separates **Image, Video, Audio, Edit (Layers), Cinema Studio 4.0, Marketing Studio, 3D Jutsu, MCP & CLI, Supercomputer, Academy, Viral Presets, Community, Contests, Plugins, Canvas, Originals**. A project is therefore the appropriate home for a multi-shot film; a generic Video/Image page is the appropriate home for a single model test. The changelog through 2026-12-09 adds further top-level tools (Editing Room, Short Drama, Arena, Property Studio, GPU Harness) `HF-WEB@2026-12-09`; the shell navigation itself was not re-read. [Cinema Studio shell](https://higgsfield.ai/generate/video) · [Cinema Studio 4.0 overview](https://higgsfield.ai/blog/cinema-studio-4-0)

**Persistent reusable things:**

- **Elements** are the asset layer for characters, locations, and props; the UI calls them from a project rather than requiring repeated manual uploads. 🟢 [H-off, 2026-11-04] Fields: Category (Auto / Character / Location / Prop), media (JPG/PNG/WebP or MP4/MOV), Name, an auto-generated **Element ID** (e.g. `loc_corner-cafe`), Description, Custom properties. Elements are cross-project ("My elements"); Soul ID characters appear there automatically as Character elements. 🟡 Whether an `@`-mention resolves the display Name or the Element ID is not stated: in the slate's `Inputs` row write the Name as shown on the green tag and add the Element ID in brackets.
- **AI Cast / Soul ID** are Higgsfield’s recurring-character route; retain the actual character/Element name and reference it exactly. 🟢 [H-off, help article modified 2026-11-11]: a Soul ID trains from **20–80 photos** (the blog prices training at 25 credits); it works across the **Soul family** (Soul, Soul 2.0, Soul Cinema; the model is chosen at creation) and in Seedance through the automatic Character element, not in every platform model; one person per Soul ID (several characters: Elements); it cannot be exported; for an invented or stylized character, generate portraits first and train on them. Expect "clearly the same person", not pixel identity.
- **Project Brief, Canvas, subfolders, shared Elements, and live multi-user generation** are collaboration/organization features—not evidence that the system has made a final artistic decision for the user.
- **Personal Assistant** (canonical name in this skill; historically "Mr. Higgs", "Claude Chat" (3.5 docs), "AI Director" in tester videos): the script-to-shots/prompt-writing aid; it never spends credits.
- **Apps** (community-built tools inside the platform: a character-sheet app, an AI video editor, a "hook studio" for social hooks were named on 2026-08-02 [P65]; 🟡 not seen in the 2026-09-04 shell navigation, where "Apps" otherwise denotes Runway's sidebar; the MCP exposes `apps_search` / `apps_describe` / `apps_invoke` (names only, `HF-MCP@2026-12-09`). Verify the live navigation before routing to one).
- **Academy** is a video-lesson surface with copyable prompts in a Keypoints panel; the older course format was retired on 10 August 2026, and structured courses returned on 2026-10-16 with "AI Creation: First Steps" (an introduction plus 7 lessons, homework on the learner's own credits) 🟢 [H-off]. [Current changelog](https://www.higgsfield.company/creator-hub/changelog)

### Cinema Studio 4.0: what a user sets before generation

Cinema Studio 4.0 is the current filmmaking interface, launched 12 August 2026. Its direct controls are the correct channel for film grammar; the text prompt should principally describe the on-screen event. Higgsfield explicitly says these controls are applied before generation rather than merely as post filters. [Official 4.0 guide](https://higgsfield.ai/blog/cinema-studio-4-0)

| Panel / control | Verified current choices | What the agent should put there |
|---|---|---|
| **Genre** | General, Action, Epic, Drama, Comedy, Horror, Noir | Overall film logic/pacing. General leaves visual logic primarily to the prompt; do not also give contradictory genre directions in prose. |
| **Era** | Auto plus decade looks documented for 1960s, 1980s, 1990s, 2000s, 2020s; the product describes direct decade selection | Temporal capture/grade character, not plot period details that must appear as props/costume. |
| **Tempo / Montage Pacing** | Auto, Chaotic, Dynamic, Calm, Single Shot | Cut rhythm. Use **Single Shot** for one continuous take: on **Auto**, 5 of 6 single-beat 5-s clips in Higgsfield's own test came back cut into several shots [H-off, vendor test 2026-11-05], and 4 of 4 single-beat 4-s clips at 480p cut once from wide to close in a first-party run on the MCP 🟢 [PP 2026-12-10, issue #9 T19]. Over the MCP, `pacing_id` takes an internal ID that no MCP tool lists (the API string `single-shot` returns 422), so Single Shot is set in the web UI; over the MCP a one-shot beat goes to plain Seedance 2.5, which held one continuous shot (issue #9 T6). Do not promise an editable NLE timeline merely because the setting can generate cuts. |
| **Emotion Wheel** | Hope, Anger, Joy, Trust, Fear, Surprise, Sadness, Disgust; used with an `@character_name` tag | Performance for a named character, e.g. `@mara Fear`. It is not a general “make the whole film sad” knob. |
| **Colour Palette** | 50+ named templates; examples include Film Colors, Black Gloss, Candy Pink, Lime Jam, Nostalgic Blue | Colour/tonal direction. Use one deliberate choice and avoid countermanding it with a long incompatible colour recipe. A custom palette is made with **New palette** [H-off, 2026-11-05]; a finished result offers **Change Color Palette** [H-off, 2026-10-27]. |
| **Lighting** | Auto; Silhouette, Practicals, Window, Overhead Fall, Contre-jour, Soft Cross; manual colour, brightness, diffusion, angle | Source/direction of light. `Practicals` means visible in-frame sources; use it where a lamp, candle, signage, etc. must motivate the light. In the vendor's test the presets differed visibly only when the prompt carried NO light description 🟡 [H-off, 2026-11-05]: with a preset set, keep light words out of the prompt. [PP 2026-12-10, issue #9 T19] Over the Higgsfield MCP a custom rig (`light: custom`, one hard warm key, prompt without light words, Cinema Studio 4.0 at 480p) put the key on the set side in 2 of 3 rolls from the right and 2 of 4 from the left, and 6 of 9 right-rig submissions were refused as `ip_detected`: the rig is no reliable direction control yet, so check the key side on every take. |
| **Camera type** | Auto, Modern, 35mm Film, 8mm Film, DV Camcorder | Base capture character. This is a look control, not a guarantee of a particular physical camera body. |
| **Lens** | Auto, Clean Sharp, Anamorphic, Vintage Anamorphic, Warm Vintage, Halation Vintage | Optical character. The official page enumerates Auto plus five actual lens looks. |
| **Aperture** | Auto, f/1.4 Wide Open, f/4 Moderate, f/11 Deep Focus | Depth-of-field intent. Use f/11 where environmental continuity matters; use f/1.4 only where loss of background detail is desired. Its effect is "moderate" in the vendor's own test 🟡 [H-off, 2026-11-05]; see the ⚠️ in 'Do the controls bite?'. |
| **Camera movement** | 30+ presets; documented examples include POV, Robot Arm, Pan Left, Helicopter Shot, tracking and pedestal-down | A camera path. Pick a single path appropriate to the beat; never also in the prompt (no double control, SKILL Render Slate `Settings`); a timing the preset cannot carry goes in the prompt and the preset stays Auto. Typing `#` in the prompt opens the move picker and inserts the move as a chip: the chip is this control, not prompt prose 🟢 [H-off, 2026-11-05; P27 reported it as `Shift+#`]. |
| **References** | Up to 50 reference slots in one generation (the 4.0 guide's wording is "50 image references"; it does not enumerate classes). With **Seedance 2.5** selected, plan by ByteDance's official class split: 30 image + 10 video + 10 audio, incl. `@Clay Render` and `@Audio` (SKILL.md rule 5, video-prompting ch. 14b). The Cinema Studio 4.0 API endpoint takes exactly these three arrays (30 / 10 / 10, at most 50 items) 🟢 [H-off, `HF-API@2026-12-09`]; 🟡 whether the web upload widget exposes the video/audio slots is still not receipted: confirm on the live subform and record it in the version ledger. Other models: read the active upload hint. | Attach references for identity, product shape, location, composition, style, motion and voice. Name/organize them in Elements where they recur. |

Precedence: the per-class split in SKILL.md rule 5 / video-prompting ch. 14b is the planning budget; any "50" in a Higgsfield table is the total slot count, never a per-class figure, and never a reason to drop @Video/@Audio/@Clay Render references from the checklist.

The source guide lists all above values and their intended visual effect, including the eight Emotion Wheel values and all lighting/camera/lens/aperture choices. [Film setup and character controls](https://higgsfield.ai/blog/cinema-studio-4-0#film-setup-genre-era-and-tempo) · [Camera controls](https://higgsfield.ai/blog/cinema-studio-4-0#camera-settings-camera-lens-and-aperture). A machine-readable value list is the Cinema Studio 4.0 API (§1 'Higgsfield API'): its enums match these families and counts (Genre without General, 33 moves, 50 named palettes) and have no Emotion Wheel 🟢 [H-off, `HF-API@2026-12-09`].

### Cinema Studio 4.0: reliable user workflow

> 🟡 **Do the controls bite? Verify per project.** ⚠️ The evidence conflicts. Two Higgsfield-sponsored testers [P26, P27; 2026-08-24 and 2026-09-01] saw Film setup (Genre/Era/Tempo), Camera (lens/format) and Lighting presets produce no visible change on Seedance 2.5 video, while the same instruction written in the prompt ("silhouette backlighting") did; only the first of three inline camera movements in one 15-s prompt executed. Higgsfield's own side-by-side tests [H-off, 2026-11-05; a vendor self-test] show the opposite for three families: **Tempo** on Auto cut single-beat clips into several shots while Single shot held one; **Lighting** presets (Contre-jour vs Soft cross) differed visibly when the prompt carried no light description; **Camera** Handheld vs Static differed clearly; **Aperture** only "moderate". Working rule: expect Tempo, Lighting and Camera to bite and keep the one A/B at 480p per project; set Tempo to Single shot for a one-shot beat; with a Lighting preset set, leave light words out of the prompt. If a control does not bite, carry that aspect where the project's technique puts it (inside the beat it concerns in a Caption Spine, ch. 12h; in the governing block in the block structure, ch. 12), never in both. ⚠️ The vendor's own advice ("make the prompt and the settings agree"; for stronger separation "also describe" the aperture in the prompt) conflicts with SKILL's no-double-control rule (Render Slate `Settings`); until an A/B settles it both variants are admissible, one per prompt: the setting alone (default), or the setting plus agreeing prompt words for that one aspect, logged in the bible. The A/B could not run over the MCP: `camera_aperture_id` takes an internal UUID that no MCP tool lists, and the API string `f14-wide-open` returns 422, not billed [PP 2026-12-10, issue #9 T20]; on the API the field is `camera_aperture` with the strings `f14-wide-open`, `f4-moderate`, `f11-deep-focus` [H-off]. Further observations: CS 4.0 bills the same credits as plain Seedance 2.5 on the Video page [P26, P27], matching the vendor's prices (10 s = 30 / 70 credits at 480p / 720p on both, as of 2026-10-24 [H-off]); the Personal Assistant refused dragged assets and produced nothing on 2026-08-24 [P26]; the camera-move picker opens on `#` (Camera movement row above; Snorri cam, rack focus, POV, side tracking, handheld, Robo arm seen [P27]); a prompt pasted with element names already in `@tag` form auto-attaches those Elements, so let the LLM write the tags [P27]. [P54, 2026-09-08]: a reference correctly bound to its `@tag` shows the tag highlighted GREEN on the Video form; "make sure these are all green" before Generate is the practitioner's binding check (style-control §7 Rule 0b in UI form). [P60, 2026-06-29]: an image added to a Seedance run is a REFERENCE by default and becomes a start frame only through the upload's three-dot menu ("start frame"); the UI default matches SKILL rule 1.

1. **Create/open a project.** Add the brief, make subfolders for sequences/versions if needed, and create or collect Elements first.
2. **Split the script into shots.** The Personal Assistant can turn a script into individual shots and prefill camera parameters, but the agent/user must review the proposed prompt and settings before any generation. It is documented as a planning/settings aid, not a substitute for approval.
3. **Choose the shot’s model in the current selector when available.** Cinema Studio supports multiple models; route by the current dropdown and model-specific UI, not by a generic promise that every model has every Cinema Studio control.
4. **Set the world in controls:** genre → era → palette/lighting → tempo; leave Camera type, Lens and Aperture on Auto unless the project look needs exactly that value (SKILL rule 7) — then set it here, not in the prompt, and list it in `Crew choices`. Add a named character’s Emotion Wheel tag where performance matters.
5. **Attach references and write only the remaining scene/action.** With the control surface already chosen, the prompt should state subject, event, order of actions, and continuity locks—not re-specify every optical setting.
6. **Generate, review, and preserve the selected take.** Use a project/Element-aware iteration rather than starting a separate unrelated prompt for every take.
7. **Repair/continue rather than inventing a new shot.** Extension = `video_extension` (mode table below); it is not a start/end-frame control. On a Cinema Studio result, Extend asks for **Sequel** or **Prequel**, and **Edit Video** and **Change Color Palette** act on that result 🟢 [H-off, 2026-10-27].
8. **Apply finishing passes separately.** Colour Grading provides temperature, contrast, saturation, sharpness, grain, highlights, and exposure; the same current release family also offers Relight and Colour Palette as standalone video tools. [4.0 workflow](https://higgsfield.ai/blog/cinema-studio-4-0#step-by-step-how-to-direct-a-scene-in-cinema-studio-40) · [Relight/Colour Palette update](https://www.higgsfield.company/creator-hub/changelog)

### Seedance 2.5 Draft Mode and Flash: the draft tier

> **Version scope:** `HF-WEB@2026-12-09` (changelog entries 2026-09-22, 2026-11-11, 2026-11-12; pricing blog 2026-10-20). The draft→production doctrine itself: SKILL rule 13 and W3 (`workflows.md`).

- 🟢 **Seedance 2.5 Draft Mode** [H-off]: Video → model entry **"Seedance 2.5 Draft Mode"** → generate 480p previews (text or images may change between previews) → select one → generate it in 1080p, or in 4K since 2026-11-11. The final keeps the selected preview's prompt, references, seed, aspect ratio and duration; it is a re-render of that roll, not a new generation and not a `video_extension`. Up to 30 s, first and last frame supported, audio generated with the preview. 🟡 The labels of the select and upgrade buttons were not seen: read the live form. Draft Mode does not exist on the Higgsfield API (`HF-API@2026-12-09`); ByteDance's API equivalent is in §5d, Runway's in §3.
- 🟢 **Draft→Final over the Higgsfield MCP** [`HF-MCP@2026-12-10`, tools called]: `generate_video` on `seedance_2_5` with `draft: true` renders the 480p draft (8 s: 24 credits); the final is a second call with `draft_job_id` set to the draft's job ID, and it must repeat the prompt (an empty prompt is rejected with a validation error). Asked for `resolution: 720p`, it returned 1920×1080 and billed 128 credits for 8 s, the 1080p rate (a fresh 720p generation of 8 s: 56). The final keeps the draft's take (first-party A/B, SKILL rule 13). The draft stays finalizable for 7 days (tool description). One fresh generation of the same fisherman prompt was rejected by the content filter (`nsfw`) and not billed.
- 🟢 **Seedance 2.5 Flash** [H-off, BD-off] (on Higgsfield 2026-11-12): its own model entry, 480p or 720p, Omni reference and first/last frames. The vendors position it as a preview tier whose prompt and references are reused in Seedance 2.5 for the 1080p/4K final; that final is a NEW generation (Flash has no Draft Mode and no Draft→Final link into 2.5). Its reference ceiling is 10 images + 5 videos + 5 audio, not 30 / 10 / 10: cut a 2.5 pool down before reusing it on Flash, and restore it for the final. 🟡 Open: whether a prompt locked on Flash behaves the same on 2.5 (vendor-implied, untested).
- 🟢 **Draft economics** [H-off, prices as of 2026-10-20, read the live estimate]: Seedance 2.5 at 10 s costs 30 credits at 480p and 70 at 720p (2.0 at 720p: 60), so a draft batch of four 480p takes (120) costs less than two 720p takes (140); Cinema Studio 4.0 at 1080p costs 16 credits/s.
- 🟡 **US availability** [H-off]: the changelog marks Seedance 2.5, Draft Mode, 2.5 Flash, 2.5 native 4K and Seedream 5.5 "not available in the US" ("where the provider doesn't offer the model"); not cross-checked against a help article. For a US-based director, confirm the entry exists before planning the Seedance 2.5 route on Higgsfield.

### Seedance 2.6 and 2.6 Flash on Higgsfield

> **Version scope:** `HF-WEB@2026-12-20` ([launch post, 2026-12-18](https://higgsfield.ai/blog/seedance-2-6-on-higgsfield) and [changelog entry, 2026-12-18](https://higgsfield.ai/creator-hub/changelog#seedance-2-6)) · `HF-MCP@2026-12-20` (`models_explore get`, no generation). Cinema Studio 4.0 and the Higgsfield API were not checked for 2.6: read the live model list there. Version differences: video-prompting ch. 14b.

- 🟢 **Entries and modes** [H-off]: Video → "Seedance 2.6" or "Seedance 2.6 Flash", each with References, Extend video (Sequel / Prequel) and Edit video; "Neither has a Draft mode, and the lowest quality is 720p" (changelog). MCP ids `seedance_2_6` and `seedance_2_6_flash`, modes `t2v` (default), `omni_reference`, `video_edit` (billed by the source's duration, `duration` and `aspect_ratio` ignored) and `video_extension` (`extension_mode` `forward` or `backward` required). Slate form: `video_edit ("Seedance 2.6", Edit video)`.
- 🟢 **Settings** [H-off]: 4–30 s in whole seconds (MCP default 5), 24 fps, ratios auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16, 1–4 versions per generation, sound on by default, Bitrate Standard or High. 2.6: 720p (default), 1080p, 4K; Flash: 720p, 1080p.
- 🟢 **Media over the MCP** [`HF-MCP@2026-12-20`]: `image_references` up to 30, counted together with `start_image` and `end_image`; `video_references` 10, `audio_references` 10 (Flash 10/5/5). `start_image` and `end_image` exist **only in `omni_reference` mode**; the tool text says to use them only when the video must open or close on that exact picture, and the house rule is the same (SKILL rule 1: the approved still goes in as a tagged reference).
- 🟢 **Credits** [H-off, launch post, 10 s, 16:9, sound, no references, before discounts]: 2.6 80 at 720p, 180 at 1080p, 320 at 4K (2.5 at 720p: 70); Flash uses "62.5% fewer credits than Seedance 2.6 at 720p and 66.7% fewer at 1080p" and is positioned "for faster drafts". Read the estimate on the Generate button or `estimate_video_cost`.
- **Drafts on this route:** no Draft→Final on 2.6, so a 2.6 production drafts at 720p on 2.6 and generates the production take fresh (SKILL rule 13). "Seedance 2.5 Draft Mode" and both Flash entries stay beside it; a draft there is a different model and never the source of a 2.6 lock (production-pipeline ch. 11). Seedance 2.5, 2.5 Flash, 2.0 and 2.0 Mini remain selectable.

### What else the current Higgsfield UI can do

These are adjacent routes; do not force them through Cinema Studio when the user asks for the specific operation.

| User goal | Correct current surface | Verified handling |
|---|---|---|
| Test a named third-party/native video model without the film-project framing | **Video** | Use the model selector; model features and resolution are model/plan dependent. Entries added by the changelog and read with `HF-WEB@2026-12-09` 🟢 [H-off]: **Seedance 2.5** Quality up to native 4K plus a Bitrate setting (Output configuration below); **Seedance 2.5 Draft Mode** and **Seedance 2.5 Flash** (section above); **Kling 4.0** (References, Frames with up to 10 keyframes, Edit video; 3–30 s at 720p or 1080p; up to 15 references incl. up to 5 videos and Elements) and **Kling 4.0 Flash** (3–20 s at 720p, start frame only, 10 images + 5 videos + Elements); **Gemini Omni Flash 1.2** (2026-11-05; References, Frames with a required start frame, or Extend at 3–10 s per step up to 30 s; 3–15 s at 360p to 4K; up to 6 images and 3 short videos, for appearance only; also in the MCP, Supercomputer and CLI); **MAGI-2** (Sand.ai, exclusive first access; 4–30 s at 1080p / 25 fps; 10 images + 5 videos + 5 audio plus start/end frames; text-instruction edits). Earlier entries (to 2026-09-01, `HF-WEB@2026-09-04`): **MiniMax H3 Max** (768p, first/last frame), **Gemini Omni 1.1 Flash** (predecessor of 1.2; on the Gemini API its requests route to 1.2 since 2026-12-03 [G-off]), **Wan 3.0 / Wan 3.0 Prime** (≤30 s, 480/720/1080p), Kling 3.0 Turbo, Grok Video 1.5, Seedance 2.0 Mini. Confirm the entry is still in the selector before a run. |
| Re-skin, motion-transfer or restyle an existing clip | **Video → Genjutsu** / **Genjutsu Lite** / **Genjutsu Restyle** | A repair/re-skin route (W5). Genjutsu: object swap / motion transfer on one video ≤30 s + up to 30 reference photos, output ≤1080p (`HF-WEB@2026-09-04`). Restyle (2026-09-30): 20+ styles, video 4–30 s, ≤30 references, ≤1080p. Lite (2026-10): video 4–15 s, ≤10 reference images, Motion transfer and Objects swap only, 720p or 1080p, at a lower credit cost 🟢 [H-off, `HF-WEB@2026-12-09`]. Through the MCP: `generate_video` with `hf_mult_motion_control` / `hf_mult_replace_object`. |
| A talking character with a consistent voice from scene to scene (speech ≤30 s per generation) | **Video → Higgsfield Intone** (2026-10-30) | Character image (own photo or AI Influencer) + location + uploaded or generated speech; cues in square brackets such as `[smirks]` or `[short pause]` set the delivery; 720p or 1080p, five aspect ratios, optional prompt for movement and camera 🟢 [H-off, `HF-WEB@2026-12-09`]. A dialogue route beside native in-model dialogue: choose per post-audio-legal ch. 18. |
| Storyboard / multi-frame sequence stills (1–8 frames, up to 4 image references; modes Auto, Manual, Instadump) | **Image → Popcorn** (help-center article modified 2026-08-28; modes and limits per the vendor blog of 2026-11-04, `HF-WEB@2026-12-09`) | Frames serve as start frames or references for a video model; chain the final frame into the next clip. Every reference lowers the maximum frame count 🟢 [H-off]. Not a video generator. |
| Camera-move presets on a single keyframe image (3 or 5 s clips) | **Video → Create Video → model selector → Higgsfield DoP** ("Higgsfield Standard" preset label; help-center article modified 2026-08-28) | Image-to-video with preset categories (Basic/Epic Camera Control, Effects, Mix); describe the scene in the prompt. The old "preserve the original face, lighting, and geometry" line is practitioner practice, not documented on the help page. |
| Edit an existing Seedance take (region/timestamp-scoped fix) | **Video → model entry "Seedance 2.5 Edit"** (🟡 a draw-over region tool with time handles was seen inside Cinema Studio's Edit → Advanced on 2026-09-01 [P27], unverified; if real, "describe the region in words" holds for the Video page only; 🟡 the entry itself was not re-checked on 2026-12-09) | Route and labels: mode table below (`video_edit`); on the Video page regions are described in words (no mask editor); a brush mask exists only in **Editing Room** (next row). Doctrine ch. 14b. |
| Generative edit of an existing clip or own footage, moment by moment (person, angle, location, camera move, light, a masked region) | **Editing Room** (2026-11-20) | Upload up to 10 min, auto-split into shots; mark a moment on the lane above a shot and adjust its edges. Tools per moment: Swap person (multi-shot, 2–30 s, Genjutsu), Change angle (one shot, 2–15 s, Angles V2), Change location (multi-shot, 2–30 s), Move camera (one shot, 2–15 s, static source only), Relight (one shot, 2–15 s; presets, custom light sources, or text), Edit with prompt (one shot, 2–30 s, **brush mask**: paint an area and describe the change; the changelog calls it "Edit with brush", read the live label). Edits stack without re-uploading and can run in parallel; Split/Compare view; quality 480p/720p/1080p; MP4 export; MCP `editing_room_*` 🟢 [H-off, `HF-WEB@2026-12-09`]. Underlying models are not stated beyond Genjutsu and Angles V2. 🟡 Open: whether a masked edit bills the whole segment, as Seedance 2.5 Edit bills the whole source. A W5 repair route for footage that needs no Seedance edit mode. |
| Block, preview and render a shot from inside Blender; perform a handheld camera with a phone | **Blender add-on** (higgsfield.ai/plugins/blender, unversioned UI @ 2026-09-04; Image tab then listed Nano Banana 2, GPT Image, Seedream 5.0 Pro, Z Image; Nano Banana 2 has no announced shutdown date, and Nano Banana 2.1 and 3 have been released since [G-off], so read the live tab) with seven tabs incl. Scene builder, Video (Seedance 2.5) and Camera (phone as tracked virtual camera, 🟡 launch video only) | Billing: route table above. Bridge MCP for agent-driven blockouts (`HF-BRIDGE-MCP@2026-09-04`). Method: production-pipeline ch. 8. The MCP's Production Skills Bundle (2026-09-23) adds 11 workflows that run inside Blender, Adobe apps, TouchDesigner and DaVinci Resolve Studio on the same computer as Claude Desktop 🟢 [H-off]. |
| New camera angles of a scene from a photo, video or text | **Higgsfield plugin for ChatGPT → 3D Angles** (2026-10); in an MCP session the server routes location angles to the `/3d-jutsu` preset (`HF-MCP@2026-12-09`) | Lenses 24–300 mm, apertures f/1.4–f/16, eight frame formats from 1:1 to 21:9; output a photo or a video ≤30 s, with draft videos to check the move 🟡 [H-off, changelog summary]. Plugin route (§0 route table). |
| Block a scene in the browser (grey-box, camera + character paths, send blocking to Seedance, extract blocking from a reference video) | **3D Jutsu** | Vendor tutorial 2026-09-12 [H-off, P66]; controls not receipted — read the live surface; method production-pipeline ch. 8. |
| Correct light or grade on an existing clip | **Relight** / **Colour Palette** (spelling as on the live tool page — verify) | Relight has six presets plus manual light parameters and up to two custom sources; Colour Palette has 50+ presets plus custom grading. |
| Separate/rebuild a still image | **Layers** | Layer Decomposition, Edit Text, and Remove Background are currently listed actions. |
| Upscale a video | **Upscale / FLUX 3 Video Upscaler** | Precise and Creative modes; outputs listed as 1080p, 2K, or 4K. Creative mode can use optional prompt guidance.A new upscaler build shipped in 2026-10 [H-off]. |
| Generate voice/change voice/translate and lip-sync | **Audio** / **Lipsync Studio** | Audio exposes Text to Speech, Voice Change, and Translate; Translate includes 18 languages in the 10 August update. Verify the active model’s advanced controls in the UI.**Seed Audio 1.5** (2026-11) builds a sound scene from a video input and exports dialogue, music, ambience and effects as separate tracks; up to 6 voices or audio files + 1 video 🟢 [H-off]. |
| Turn a landscape take into vertical or other-ratio deliveries | **Reframe** — a panel of the Higgsfield plugin inside Premiere Pro / After Effects / Figma (June 2026 [P61]; a Premiere / DaVinci Resolve plugin also sighted 2026-06-29 [P60]) and an MCP tool `reframe` (`HF-MCP@2026-09-12`) | Recomposes the frame around the subject (a prop that had left the 16:9 frame was recovered in 9:16) — a delivery step (post-audio-legal ch. 17), never the master-ratio decision; verify the current plugin list on the Plugins page. The same plugin panel exposes generate / edit / upscale / background removal from the timeline (background removal "mixed results" [P61]). |
| Multiply a working ad into variants (new product, new character, same structure) | **Marketing Studio / Ad multiplier**: its own UI since 2026-10, or through the Higgsfield MCP in any MCP host ("multiply my top performing ad", [P54] 2026-09-08; live tool `get_preset_instructions({preset:"/ad-multiplier"})`, `HF-MCP@2026-12-09`) | A workflow over an uploaded ad used as template, not a generator: approve the brief and every output (genre-baselines Commercial, disclosure duties ch. 20). |
| Motion-design deliverables (SaaS launch video, motion graphics over a talking head, hypermotion product ad, 3D real-estate flythrough, 2D and editorial explainers) | **Marketing Studio** presets — via its web page (Marketing Studio → Video) or through the Higgsfield MCP in any MCP host, which picks the preset from the brief [H-off, P68, 2026-09-02] | Vendor workflow: client URL + logo in the chat → the studio's agents analyse product and audience → preset chosen → video; a finished motion video dropped in as reference is recreated "one-to-one". Vendor tips: generate a NINE-FRAME storyboard first and fix layout at the image stage before rendering; for motion graphics over real footage ask for the design sheet in HTML ("fonts arrive better"), pick the brand font, approve, then generate. Vendor-stated cost in the P68 session: ≈1,800 credits (~$70) for six style samples incl. failed takes — read the live estimate. Text in these outputs is renderability §2 exception (c) — check every word and number. |
| Batch variant production | **Supercomputer** or a specialist studio such as Marketing Studio | Treat this as an agent/task workflow and retain human approval at the brief/outputs; it is not evidence that Cinema Studio alone maintains an editorial timeline. |
| Script to short series with a consistent cast (a competing end-to-end pipeline) | **Short Drama** (2026-11-16, early preview; desktop, and in Claude through the Higgsfield MCP) | Script as PDF/DOCX/FDX/TXT/MD up to 10 MB → episodes → scenes and clips; cast, locations and props generated from the text; six aspect ratios, 15 styles; 480p draft, 720p or 1080p; step by step, Auto-generate all, or its Agent panel 🟢 [H-off, `HF-WEB@2026-12-09`]. Its own planner replaces this skill's shot list and prompts: name it as an option, route to it only when the director chooses that pipeline. |

### Higgsfield MCP tool inventory (`HF-MCP@2026-12-09`)

🟡 Higgsfield MCP as loaded as a hosted MCP connector in an agent session on 2026-12-09: tool names and the server's instruction text read, no tool called, schemas not exercised (the list may be account-dependent; `get_more_tools` offers more). Exposed operations: `generate_image` / `generate_video` / `generate_audio` (+ `_batch`, `jobs_wait`, `show_generation_by_ids`; without a named model the server picks `auto`), `estimate_image_cost` / `estimate_video_cost` / `estimate_audio_cost`; `media_upload` / `media_import_url` / `media_confirm` / `media_upload_widget`; `models_explore`; `get_preset_instructions` and `get_presets` (presets addressed as slash names, e.g. `/ad-multiplier`, `/character-sheet`, `/3d-jutsu`, `/website-builder-flow`; they replace `get_workflow_instructions` and `presets_show`); `elements_*` (create, get, search, update, assign, organize, delete), `show_characters`, `show_reference_elements`, `soul_train_wizard`; `canvas_*` and `open_canvas`; `editing_room_*` with `prepare_editing_room` / `open_editing_room` / `inspect_editing_room` / `export_editing_room`; Genjutsu inside `generate_video` (`hf_mult_motion_control`, `hf_mult_replace_object`) beside a legacy `motion_control`; `reframe`, `outpaint_image`, `remove_background`, `upscale_image` / `upscale_video`; `voice_change`, `create_voice`, `list_voices`, `separate_stems`, sound-effect search/preview/download; `generate_3d`, `scene_builder_3d_*`, `gpu_*` (cloud GPU rentals, LoRAs); `ads_studio_*`, `ai_influencer_*`, `apps_search` / `apps_describe` / `apps_invoke`, project, website and workspace tools; `video_analysis_create`, `virality_predictor`, `tiktok_*`, `meta_ads_*` publishing; `balance` / `transactions` / `show_plans_and_credits` / `show_usage_limits`. **Not seen any more (listed at `HF-MCP@2026-09-12`):** `get_workflow_instructions`, `get_workflow_bundle_file`, `presets_show`, `shorts_studio_*`, `personal_clipper_*`, `dubbing`. Billing route: the connected account's credits (route table in §0). Recheck the list on every MCP session (MCP execution gate). Reference tokens over the MCP: `seedance_2_5` in `omni_reference` mode numbers its `image_references` by their order in `medias`, and `@Image N` (capital, space, index) bound eight references in the prompt [PP 2026-12-10, issue #9 T9].

### Higgsfield API (`HF-API@2026-12-09`; launch facts `HF-API@2026-09-18`)

🟢 [H-off] A self-serve developer API, launched 2026-09-16, separate from the web app and from the MCP: "The API is a standalone product with its own dollar balance. A plan on higgsfield.ai neither grants API access nor changes API pricing." The MCP spends plan credits; the API spends its own balance (minimum top-up 5 US dollars, credits expire after one year, failed and `nsfw` requests are not charged, a queued request can be cancelled and is refunded). Read before every first use — the product was two days old at the check date.

- **Mechanics:** header `Authorization: Key KEY_ID:KEY_SECRET` (key shown once in the console); asynchronous — the response carries `request_id`, `status_url`, `cancel_url`; result by polling or webhook; Python `higgsfield-client` and TypeScript `@higgsfield/client`. The limit is concurrency (it grows with top-up volume; over the limit the API answers `400`). An estimate endpoint prices a request before it is sent — that is the "live estimate" of this route. Outputs stay at least seven days: the slate's `Store in` row names the download destination.
- **Uploads** (`HF-API@2026-09-18`): presigned URL, valid one hour; accepted types jpeg, png, webp, gif, wav, mp4; no `.mov` upload. An extension chain therefore passes the OUTPUT URL of the previous API generation on as `video_url` instead of re-uploading; `asset://` URLs are rejected (`HF-API@2026-12-09`). The Seedance 2.5 schemas of 2026-12-09 have no `output_format` field and reject unknown fields (`additionalProperties: false`), so the former advice to request `output_format: mov` is void and the chain passes the mp4 output 🟡 (inferred from the schema, no call made); whether this API can return mov at all is open.
- **Seedance 2.5 endpoints ↔ the skill's modes:**

| Endpoint `bytedance/seedance-2.5/…` | Mode (mode table below) | Inputs |
|---|---|---|
| `text-to-video` | `t2v` without references | `prompt` |
| `reference-to-video` | `t2v` WITH image or audio references — the stills-first default — and `omni_reference` (a source clip in `video_urls`) | `image_urls`, `video_urls`, `audio_urls` (arrays, each optional) |
| `video-edit` | `video_edit` | `video_url` required, reference arrays optional |
| `video-extend` | `video_extension` | `video_url` required, reference arrays optional |
| `image-to-video` | start / end frame (SKILL rule 1 cases) | `image_url` required, `end_image_url` optional |

  Parameters (`HF-API@2026-12-09` for `reference-to-video`, `video-edit`, `video-extend`): `prompt`, `resolution` `480p` / `720p` / `1080p` (default 720p), `bitrate_mode` `standard` / `high` (default `high`) and `generate_audio` (default `true`) 🟢 [H-off]. `text-to-video` and `image-to-video` were last read at `HF-API@2026-09-18` (`resolution` 480p or 720p, plus `output_format`): re-read their schema before use. `duration` 4–30 s (default 5) exists on `text-to-video`, `reference-to-video`, `image-to-video` and `video-extend`; `video-edit` takes none and derives the length from the source, normalized to at least 4 s. The edit/extend source in `video_url` counts toward the 10-video limit (9 more in `video_urls`), at most 50 media items in all; videos and audio may be trimmed or padded to fit their 30-s total budgets, and framing follows the source. `aspect_ratio` (16:9, 4:3, 1:1, 3:4, 9:16, 21:9) exists on `text-to-video` and `reference-to-video` only; the other three inherit the ratio from their input, which is also the only way to an off-list ratio (§5d). No Draft and no Flash workflow exists on this API. Seedance 2.0 has `text-to-video`, `image-to-video` and `reference-to-video` only, with resolutions up to 1080p and 4K per its price line (`HF-API@2026-09-18`). A 2.5 production take above 1080p, or a Draft→Final render, is therefore a web-UI job (§1 'Seedance 2.5 Draft Mode and Flash') or an upscale (W3 step 6).
- **Cinema Studio 4.0 endpoint** `higgsfield/cinema-studio/4.0` (one workflow, "Generate") 🟢 [H-off, `HF-API@2026-12-09`]: `genre` (epic, drama, noir, comedy, horror, action), `era` (1960s, 1980s, 1990s, 2000s, 2020s), `pacing` (chaotic, dynamic, calm, single-shot; the UI's Tempo), `light` (silhouette, practicals, window, overhead-fall, contre-jour, soft-cross), `camera_model` (modern, 35mm-film, 8mm-film, dv-camcorder), `camera_lens` (clean-sharp, anamorphic, vintage-anamorphic, warm-vintage, halation-vintage), `camera_aperture` (f14-wide-open, f4-moderate, f11-deep-focus), `camera_movement` (33 values), `color_palette` (50 named palettes), `duration` 4–30, `resolution` 480p or 720p only, `aspect_ratio` (6 values), reference arrays 30 images / 10 videos / 10 audio (at most 50). Omit a creative field to leave it to the endpoint's automatic choice (the UI's Auto); the literal `auto` is rejected. No Emotion Wheel parameter. Prompt tokens are `<<<image_1>>>`, `<<<video_1>>>`, `<<<audio_1>>>` (one-based per media type). Editing and extension go through the Seedance 2.5 endpoints.
- **Price (2.5):** token-metered — tokens = (input video seconds + generated seconds) × width × height × 24 / 1024; 1,000 tokens cost 0.0214 US dollars without video input and 0.01284 with it (then input AND output seconds are billed; image and audio references are free). Read the estimate endpoint rather than computing; as an order of magnitude a 10-s 720p take is a few dollars, a draft batch of four four times that.
- **References without Elements:** the API has no Elements library and no stable @names, only URL arrays. Cinema Studio 4.0 addresses them as `<<<image_N>>>` etc. (bullet above) 🟢. For the Seedance 2.5 endpoints Higgsfield still states no token form; the ByteDance convention is upload order (`@Image 1` = first entry of `image_urls`). 🟡 unverified on this surface: the slate's `Inputs` row maps every project @name to its array position and carries `🟡 token form unverified`.
- **Other catalog models named at launch:** Kling 2.5 / 2.6 / 3.0 (`kling-video/v3.0/std/text-to-video`, `kling-video/o3/first-last-frame`), MiniMax H3, Grok Imagine Video 1.5 (`reference-to-video`), Wan, LTX, PixVerse; images: Soul 2, Soul Cinema, DoP, Marketing Studio Image, Recraft, Ideogram, Qwen. Veo, Nano Banana and GPT Image are not announced for the API — the still route stays web UI, MCP or ChatGPT.
- **Not documented (ask the live docs, never assume):** Soul ID and Elements over the API; the Emotion Wheel (absent from the Cinema Studio schema); whether API generations appear in the web app's Assets; a real-face policy beyond the `nsfw` status.
- **Agent API:** a separate session endpoint runs Higgsfield's own creative agent (plans, generates, assembles with ffmpeg; generations billed at model price plus the turn's LLM cost). It is a different agent with its own prompt logic — not a route for prompts written with this skill.


### Seedance 2.5 mode id ↔ UI label (Higgsfield)
| Mode id (video-prompting ch. 14b) | Higgsfield label (Video page unless stated) | Evidence |
|---|---|---|
| `t2v` | model entry "Seedance 2.5", no source clip attached — task label unverified, read the live task dropdown | `HF-WEB@2026-09-04` |
| `omni_reference` | model entry "Seedance 2.5" with the source clip attached as a REFERENCE (Higgsfield's marketing name for this is "R2V motion guidance") — NOT the "Seedance 2.5 Edit" entry, which locks duration/ratio and bills the source length (video-prompting ch. 14b). Exact task label unverified, read the live task dropdown | `HF-WEB@2026-09-04` + P21 |
| `video_edit` | model entry "Seedance 2.5 Edit", task "Edit video", VIDEO TO EDIT slot, references via @-elements, up to 1080p; [P55, 2026-09-06] also the practitioner route for RE-SKINNING phone footage (raw clip + character/wardrobe/prop/set references — the performance-capture path, production-pipeline ch. 9) | `HF-WEB@2026-09-04` [PP, 2026-08-31] + P55 |
| `video_extension` | Video page: Extend control (label unverified, read the live form; product page wording 'Extend/Transition/Reverse'; native 4K extends since 2026-11-11); Cinema Studio 4.0: 'Forward/Backward Extend', and the extend form asks for **Sequel / Prequel** (= forward / backward) 🟢 [H-off, 2026-10-27; first seen by P17, 2026-08-23] with a settable duration (a 29-s sequel ran [P17]) | `HF-WEB@2026-09-04` (product page) · `HF-CS4@2026-12-09` (Cinema) + P17 |

Rule: the slate's Run in row writes the mode as `id ("UI label")` — e.g. `video_edit ("Seedance 2.5 Edit")` — and, where the label column says unverified, as `id (UI label unverified — read the live task dropdown; if only "Seedance 2.5 Edit" looks applicable, STOP: that is video_edit, not this mode)`. Never invent a dropdown label. Dreamina and other vendors: no label map exists here — write `id (label unverified)` and cite the RECEIPT line.

Seedance 2.6 and 2.6 Flash use the same four mode ids under their own entries; their UI labels are in §1 'Seedance 2.6 and 2.6 Flash on Higgsfield'.

Not modes: **Seedance 2.5 Draft Mode** and **Seedance 2.5 Flash** are separate model entries (§1 'Seedance 2.5 Draft Mode and Flash'); a run there is still one of the modes above, written with the entry as label, e.g. `t2v ("Seedance 2.5 Draft Mode", 480p preview)`, and a Draft→Final render as `t2v ("Seedance 2.5 Draft Mode", final of preview <take>)`. Editing Room tools are not Seedance modes: write the tool name (`Editing Room → Edit with prompt`). 🟡 The Draft Mode labels are the changelog's; read the live form.

### Output configuration: model/plan dependent, not a transferable creative control

- **Cinema Studio 4.0:** the 4.0 launch guide, the changelog and the complete guide of 2026-10-27 verify **up to 30 seconds** and **up to 1080p** in the app (bitrate shown as Standard); the Cinema Studio API endpoint caps at 720p (`HF-API@2026-12-09`). A separate Higgsfield marketing page claims native 4K and one-minute generations; for Cinema Studio that conflict is still open (🟡 whether CS 4.0 now offers 4K or Draft Mode was not checked). This is an output-form conflict, not an artistic-routing rule: read the active model/plan dropdown before generating. [Detailed guide](https://higgsfield.ai/blog/cinema-studio-4-0) · [complete guide](https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide) · [conflicting product page](https://higgsfield.ai/cinematic-video-generator)
- **Seedance 2.5 on the Video page:** Quality goes up to **native 4K** since 2026-11-11 (standard generation, Extend Video, and Draft Mode finals; 4–30 s; not available in the US) 🟢 [H-off, `HF-WEB@2026-12-09`]. **Bitrate** (Standard / High) sits next to Quality: the June 2026 entry says High raises quality at the same credit cost with a larger file, the 4K entry says the setting "affects detail and cost"; read the price on the Generate button. On ByteDance's API, 1080p and 4K are delivered as 10-bit H.265/HEVC [BD-off, `BYTEPLUS-API@2026-12-09`]; Higgsfield does not state its codec, so check that the grading/NLE pipeline reads 10-bit HEVC before ordering 1080p or 4K.
- Do not recommend the Cinema Studio 2.0/2.5/3.0/3.5 walkthroughs as the current UI. They document historical versions. In particular, their external-upload restrictions must not be projected onto 4.0, which accepts the 50-slot pool of the References row above. CS 3.5 is still selectable beside 4.0 (no Tempo, ≤15 s, 65 credits per 5 s at 1080p against 80 for 4.0) 🟢 [H-off, 2026-11-05]: choose it only deliberately and never apply its limits to 4.0.
- “Multi-model support,” AI Cast, and camera presets do not prove that a given selected provider model has identical reference, native-audio, editing, duration, or resolution support. Inspect the model subform.
- The current product is web-first; no current primary source here establishes an autonomous assistant that may spend credits without user review. Keep the user at the Generate/approval boundary.

### Higgsfield learning sources

- [Cinema Studio 4.0: official control-by-control guide](https://higgsfield.ai/blog/cinema-studio-4-0)
- [Higgsfield Creator Hub help for historical Studio versions](https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-cinema-studio) — useful only to recognize old UI labels, not as the 4.0 authority.
- [Current changelog](https://www.higgsfield.company/creator-hub/changelog) — recheck here before a production session.
- [Academy](https://higgsfield.ai/academy): current interactive video lessons with copyable prompt keypoints, and courses again since 2026-10-16.
- [Cinema Studio 4.0: complete guide, 2026-10-27](https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide) and [cinematic tutorial with the vendor's control A/B tests, 2026-11-05](https://higgsfield.ai/blog/cinema-studio-4.0-full-tutorial): vendor pages; their example prompts are vendor style, not this skill's prompt doctrine.
- [Consistent characters and locations, 2026-11-04](https://higgsfield.ai/blog/consistent-characters-locations): Elements fields, Soul ID, Popcorn modes.
- 🟢 [H-off] Arena (changelog 2026-12): Higgsfield's public blind ranking of video models by an in-house panel, with per-criterion win rates (Camera Work, Acting, Lighting & Look); a vendor-run ranking, useful as a shortlist for a model test, never as a receipt.

---

## 2. fal.ai — model marketplace, test UI, and production API

> **Version scope:** `FAL-WEB@2026-09-04` applies to Gallery/Playground/Sandbox/Dashboard UI behaviour. For every actual model claim, replace the inherited scope with `endpoint_id + schema retrieved YYYY-MM-DD`; `FAL-MCP@2026-09-04` applies only to the MCP section. `FAL-WEB@2026-12-09` covers only the endpoint IDs in 'Current endpoint families' below.

### Seedance 2.5 on the fal API

> **Version scope** · `FAL-API@2026-12-17` · fal.ai → API → queue → `bytedance/seedance-2.5/` plus the exact suffix below → Seedance 2.5 → linked schemas · live-checked 2026-12-17 [F]. In a project use rule 17. Keep the actual region, caller and endpoint. Read the selected [OpenAPI document](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=bytedance/seedance-2.5/reference-to-video) with its full `endpoint_id` before a run.

🟢 **Choose the operation by its inputs [F].** These are API paths. Send the task only where listed. Record the full path and effective settings in the slate, keeping internal operation names in the bible.

| Standard suffix | US suffix | Flash suffix | Inputs and purpose |
|---|---|---|---|
| [text-to-video](https://fal.ai/models/bytedance/seedance-2.5/text-to-video/api) | [us/text-to-video](https://fal.ai/models/bytedance/seedance-2.5/us/text-to-video/api) | [flash/text-to-video](https://fal.ai/models/bytedance/seedance-2.5/flash/text-to-video/api) | Required `prompt`, no media arrays. A text trial cannot clear a reference job. |
| [image-to-video](https://fal.ai/models/bytedance/seedance-2.5/image-to-video/api) | [us/image-to-video](https://fal.ai/models/bytedance/seedance-2.5/us/image-to-video/api) | [flash/image-to-video](https://fal.ai/models/bytedance/seedance-2.5/flash/image-to-video/api) | Required `image_url`, optional `end_image_url`, ≤30 MB each. `aspect_ratio` is fixed at `auto`. Literal frames only (rule 1). |
| [reference-to-video](https://fal.ai/models/bytedance/seedance-2.5/reference-to-video/api) | [us/reference-to-video](https://fal.ai/models/bytedance/seedance-2.5/us/reference-to-video/api) | [flash/reference-to-video](https://fal.ai/models/bytedance/seedance-2.5/flash/reference-to-video/api) | Tagged anchors, guidance, editing or extension. Use `task` and the arrays below. |
| [draft/complete](https://fal.ai/models/bytedance/seedance-2.5/draft/complete/api) | [us/draft/complete](https://fal.ai/models/bytedance/seedance-2.5/us/draft/complete/api) | No draft | Complete one approved production draft on its originating route. |

🟢 **Reference tasks [F].** `reference` (default) steers a new take, including stills-only guidance or motion from a clip. Put the source for `editing` or `extension` in `video_urls`. Editing forces both `aspect_ratio` and `duration` to `auto`. Extension forces `aspect_ratio` to `auto` and accepts a duration. For a free ratio the reference schema accepts `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4` or `9:16`. These task overrides affect timing and framing only. The schema lists the other switches at endpoint level. The fourth task value, `auto`, leaves task selection to the model. Select the intended job explicitly. Never send `omni_reference`, `video_edit` or `video_extension` as fal tasks.

🟢 **Count each array independently [F].** Both standard reference routes allow **50 total** including the source. Map each project asset to one job and one indexed token per array in first-appearance order. The [overview](https://fal.ai/models/bytedance/seedance-2.5/reference-to-video) illustrates brackets. Use the API schema's unspaced @ form below, also used with images in [PP #59]. Keep distinct subject guidance separate (ch. 12b).

| Array | First token | Standard / US | Flash | Per file |
|---|---|---|---|---|
| `image_urls` | `@Image1` | 30 | 10 | ≤30 MB |
| `video_urls` | `@Video1` | 10 | 5 | MP4/MOV ≤200 MB, 300–6000 px per side, ratio 0.4–2.5, 24–60 fps |
| `audio_urls` | `@Audio1` | 10 | 5 | MP3/WAV ≤15 MB |

🟢 [F] On these reference routes each clip or audio file must run 1.8–30.2 s. Sum video and audio separately, each ≤30.2 s. Free slots cannot compensate for excess duration. Preserve every required job. If distinct jobs exceed a limit, mark that configuration infeasible. Split the take or propose a compatible route. Never merge or drop required jobs to make a set fit. Only a **single video for extension** may run up to 120 s. The model sees its final 30.2 s at most. Check the boundary there. The ch. 14b chain guideline describes generated continuity across multiple clips, independently of this input limit. An edit or guidance job needs a shorter input. Recheck the cut and get approval for any loss of required content.

🟢 **Draft and handoff [F].** Standard and US generation accept `duration` as a string (`"4"` through `"30"` or `"auto"`), `resolution` of `480p`, `720p`, `1080p` or `4k`, and `generate_audio` (default true). Respect the task overrides above. Flash generation uses the same duration options and audio default, offers 480p/720p and has no `draft` switch.

1. For a linked preview set `draft: true`. This overrides resolution to 480p. A plain 480p render cannot be completed this way. Keep the returned `draft_id` separate from the queue request ID. Log both, original caller, creation time, expiry and verdict in B1b/B4b. Keep IDs in the private ledger. Verify the rendered boundary in step 3.
2. Within **14 days**, the original caller can submit the chosen production draft to the corresponding completion path with e.g. `{"draft_id":"<returned ID>","resolution":"4k"}`. Choices are `1080p` (default) and `4k`, plus optional `codec` and `output_format`. No prompt, references, seed or last-frame switch on completion. Missing ID, expiry, different caller or changed inputs → stop and offer a fresh generation for approval. Never promote a feasibility test.
3. On generation, `return_last_frame: true` asks for the optional `last_frame` image. Inspect it against the returned video. For completion, a missing image or a trimmed cut, extract the actual last kept frame from the reviewed output (ch. 19). A draft frame cannot certify a final join. Use the source clip for extension.

🟢 **Moderation [F].** The [fal FAQ](https://fal.ai/docs/documentation/model-apis/faq) classifies `content_policy_violation` as a non-retryable 422. Read the error `type`, since 422 alone can also mean invalid fields. Save the exact message and any returned categories in B1b. The [error guide](https://fal.ai/docs/documentation/model-apis/errors#content_policy_violation) covers both fal and partner checks. Preserve the reported stage even if it differs from the general description. Follow W10 on the first refusal.

🟡 **Moderation ledger [PP #70].** Public evidence links point to the reported request IDs. Store actual IDs for new attempts in the private project B1b. Each line below describes the same close-up beat, with different inputs across routes.

| Date | Seedance 2.5 route | Result | Request ID evidence |
|---|---|---|---|
| 2026-12-11–12 | Higgsfield, exact surface unreported | Rendered | Not reported |
| 2026-12-12 | fal `us/text-to-video`, text only | Declined | Not reported |
| 2026-12-12 | fal `us/text-to-video`, revised wording | Declined | Not reported |
| 2026-12-14 | fal `reference-to-video`, two stills, 4 s draft | Declined | [Third attempt](https://github.com/iret77/ai-film-production/issues/70) |
| 2026-12-14 | Same fal path and inputs, revised wording | Declined | [Fourth attempt](https://github.com/iret77/ai-film-production/issues/70#issuecomment-7705060420) |

All four declines named sensitive output. Other shots passed. Neither the triggering element nor a provider-wide acceptance rate can be inferred.

### Seedance 2.6 on the fal API

> **Version scope** · `FAL-API@2026-12-20` · fal.ai → API → queue → `bytedance/seedance-2.6/text-to-video`, `/image-to-video`, `/reference-to-video` → Seedance 2.6 → [OpenAPI schemas](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=bytedance/seedance-2.6/reference-to-video) read 2026-12-20, no call made [F]. Version differences: video-prompting ch. 14b.

🟢 **Three endpoints, nothing else [F].** fal's catalogue lists only standard `text-to-video`, `image-to-video` and `reference-to-video` for 2.6, all dated 2026-12-18: **no Flash, no US and no draft/complete path**. A 2.6 production on fal therefore drafts at 720p on the same endpoint and generates the production take fresh (SKILL rule 13). The 2.5 endpoints above stay active.

🟢 **What carries over from 2.5 [F].** `reference-to-video` keeps the `task` values (`reference` default, `editing`, `extension`, `auto`) with the same overrides, the arrays `image_urls` 30, `video_urls` 10, `audio_urls` 10, 50 files in all, the tokens `@Image1` / `@Video1` / `@Audio1`, clips of 1.8–30.2 s with each modality ≤30.2 s combined, the single-video extension exception (up to 120 s, the model sees the last 30.2 s), and `seed` (reference-to-video only: "results may still vary slightly even with the same seed"). `image-to-video` keeps `image_url` plus optional `end_image_url`, `aspect_ratio` fixed at `auto`.

🟢 **What differs from 2.5 [F].** `resolution` is `720p` (default), `1080p` or `4k`: no 480p. `duration` `"4"`–`"30"` or `"auto"`; the default is `"auto"`, where the model picks the length, so send the take's planned length explicitly (a slate value). All three endpoints take `bitrate_mode` (`standard` default, `high`), `codec` (`auto`, `H264`, `H265`), `output_format` (`mp4` default, `mov` for edit and extension sources, ch. 14b) and `return_last_frame`; text- and image-to-video have no `seed` input. Audio does not change the price ("The cost of video generation is the same regardless of whether audio is generated or not").

🟢 **Price [F, reference-to-video page, read 2026-12-20].** "$0.0226 per 1,000 tokens for 720p, $0.0248 per 1,000 tokens for 1080p and $0.0100 per 1,000 tokens for 4K video. With a video input, it costs $0.0136 per 1,000 tokens for 720p, $0.0148 for 1080p and $0.0062 for 4K", tokens ≈ height × width × (input video seconds + output seconds) × 24 / 1024. A 5-s 1280×720 take is about 108,000 tokens, about $2.44 (arithmetic, not an invoice). Read the quote before spending.

🟡 **Moderation:** no fal decline on 2.6 has been reported to this skill yet; the 2.5 ledger above and W10 apply unchanged.

### The key correction: fal is not a universal editing studio

fal gives access to 1,000+ image, video, audio, 3D, and other endpoints. It has a useful browser UI, but its core product is a unified API/endpoint platform. Its individual controls are generated from a model’s input schema; two video models can expose completely different fields. Therefore an agent may suggest **“open this exact endpoint and inspect its form”**, but may not invent a shared camera panel, storyboard, persistent character system, multi-shot editor, or prompt syntax for all fal models. [Model APIs overview](https://fal.ai/docs/documentation/model-apis/overview)

### The browser surfaces a user can use

| Surface | What it is for | Actual UI behavior |
|---|---|---|
| **Model Gallery / model page** | Find a provider/model or operation | Each model page provides its own Playground and API documentation, pricing, average latency, and copyable examples. |
| **Playground** | Validate one specific model and reproduce the exact request | Fill its auto-generated form, click **Run**, see result(s), change fields and run again. The result retains generated code in Python, JavaScript, and cURL for that exact request. |
| **Sandbox** | Compare alternatives before committing | Run matching input/prompt across multiple models side-by-side; see estimated cost before submitting; search prior generations by text, image similarity, or dominant colour; share a preview link. It does **not** generate integration code. |
| **Dashboard** | Developer/account operations | Manage apps, API keys, billing, monitoring/analytics, requests, errors, and deployments. This is not the creative editing surface. |
| **Free browser tools** | Single-file utility jobs | Some background/remove/upscale/extend/resize tools run in-browser. Video-generation entries direct to Playground, require sign-in, and bill compute per second. |

[Playground manual](https://fal.ai/docs/documentation/model-apis/playground) · [Sandbox manual](https://fal.ai/docs/documentation/model-apis/sandbox) · [Dashboard/resources map](https://fal.ai/docs/documentation/setting-up/resources) · [free tools scope](https://fal.ai/tools)

### What the Playground actually exposes
Model-form fact (MiniMax H3): 🟡 [P42, snapshot 2026-08-02] the fal form capped the prompt at ≈2,000 characters; the live API schema of 2026-12-09 allows 50,000 🟢 [F, `FAL-WEB@2026-12-09`], and the form's own current limit was not re-checked. Working cap: the raw model's ≈7,000 characters (platforms-models ch. 21); if the form still refuses, condense the official six-section Ref2VA prompt. 15 s / 2K / 21:9 took ≈10 min inference [P42].

The model author’s schema drives the form. Required fields and `ui.important` fields appear in the main form; optional fields with defaults normally sit under **Additional Settings**. An agent must open the selected endpoint’s **API** tab and treat that schema as canonical.

| Schema pattern / metadata | Browser control rendered by Playground |
|---|---|
| `prompt` or `*_prompt` | Multi-line text area |
| `bool` | Toggle |
| bounded integer/float | Slider plus number input |
| `seed` | Number input plus randomize button |
| enum / literal | Dropdown |
| `*_image_url` / image field | Drag-drop, paste, or URL image upload and preview |
| `*_video_url` / video field | Video upload and preview |
| `*_audio_url` / audio field | Audio upload/player and microphone recording |
| `*_mask_image_url` / `*_mask_url` | Image input with built-in mask painter linked to the image field |
| `face_image_url` | Camera capture plus image upload |
| `camera_control` metadata | Visual movement selector with movement type/value |

Outputs render as galleries/players only when the schema identifies them as Image, Video, or Audio; otherwise they may be raw JSON/download links. A model having a `prompt` does not imply it supports a negative prompt, a seed, a reference image, end frame, mask, audio, or camera UI—only its active schema can establish that. [Full UI mapping](https://fal.ai/docs/documentation/development/handle-inputs-and-outputs)

### User workflow: visual exploration → reliable integration

1. **State the operation, not a brand preference:** text-to-image, image edit, text-to-video, image-to-video, video edit/restyle, upscale, audio, etc.
2. **Use Sandbox for a fair A/B test.** Pick models that accept the same source type, use the same source/prompt, inspect the displayed estimate, then compare outputs. Save/share the winning result.
3. **Open the winner’s individual Playground.** Fill every field from its current schema, including model-specific aspect ratio, duration, output format, safety, reference, seed, or audio controls.
4. **Run and evaluate.** Keep the resulting parameter set; the Playground result can produce exact Python/JS/cURL code.
5. **Only then automate.** Call the endpoint using its identifier and exact request. For a production batch, use a queue/async pattern and retain the returned request ID and output URL(s).
6. **For an internal custom UI/model, deploy an App.** `fal deploy` supplies the App with its own Playground; authors control safe field rendering through their schema.

### API workflow an implementation agent may propose

| Need | fal call pattern | Important boundary |
|---|---|---|
| Quick local prototype / fast request | `run()` | Direct call, no queue/retry/polling. |
| “Synchronous” developer convenience | `subscribe()` | Uses the queue but waits and handles polling. |
| Production parallel/batch work | `submit()` then status/result or webhook | Recommended route for control and reliability; it returns immediately. |
| Progressive updates | `stream()` | Only where endpoint supports it. |
| Very-low-latency interaction | `realtime()` | Persistent WebSocket, only for explicit real-time endpoints. |

An app must keep `FAL_KEY` server-side; a browser frontend uses a server proxy rather than exposing the key. This is an implementation constraint, not a creative setting. [Inference methods](https://fal.ai/docs/documentation/model-apis/inference) · [client setup](https://fal.ai/docs/documentation/model-apis/inference/client-setup)

### Correct and incorrect fal advice

**Safe:** “In Sandbox, compare the current image-to-video endpoints that accept one source image; then open the selected model’s Playground, check duration/reference/audio fields, and copy the exact request.”

**Unsafe:** “fal’s video editor can mask the actor and use a dolly preset.” That may be true for a particular endpoint schema but is not a fal-wide feature.

**Safe:** “A Playground may provide a mask painter when that endpoint has a matching mask field.”

**Unsafe:** “The results will remain as a permanent project asset.” fal returns CDN URLs/metadata; application-level preservation, asset naming, and editorial assembly are the user’s/pipeline’s responsibility unless their custom App implements them.

### Current endpoint families relevant to this skill (`FAL-WEB@2026-12-09`)

🟢 [F] Schemas and explore pages read 2026-12-09; re-fetch the schema before a paid run. Model capabilities and prompt syntax: platforms-models ch. 21.

| Endpoint family | Fields that change the workflow | Do not assume |
|---|---|---|
| `kling/v4/{text-to-video, image-to-video, reference-to-video, video-to-video/edit}` + a flash family | `multi_prompt` (shots of `KlingV4Shot`: prompt ≤512 characters each, duration 1–30), `hdr`, `keep_audio`, `voice_ids` (`@Voice1`), `elements` (`@Element1`), `middle_image_urls` (≤8), `start_image_url` / `end_image_url`; tokens `@Image1` / `@Video1` | A negative field or `cfg_scale`: Kling 4 has neither. A multi-shot prompt must fit 512 characters per shot. |
| `fal-ai/kling-video/v3/pro/*` | `negative_prompt` (default "blur, distort, and low quality", ≤2,500 characters), `cfg_scale` (0.5), `shot_type` (customize / intelligent), `multi_prompt` with 1–15-s shots, `generate_audio` (Chinese/English; other languages are translated to English) | That the Kling 4 fields exist here. A "Kling O3" family (17 variants) is fal's label; 🔴 its mapping to Kling's own names is unverified (§5c). |
| `minimax/h3/{text-to-video, reference-to-video}` | `prompt` ≤50,000 characters; `prompt_expansion_mode` (disabled / fast / balanced / quality; quality adds up to ≈30 s) controls H3's internal rewrite; `target_audio_url` pins a soundtrack and cannot be combined with reference audio; `resolution` 480P / 768P / 2K / 4K, where 480P and 768P are native and 2K / 4K upscale a 768P base (default 2K); the reference endpoint's minimum duration is 5 s; the prompt names assets "Image 1, Video 1, Audio 1" | That 2K is native. 🟡 Set `prompt_expansion_mode: disabled` when the prompt is already a finished shot prompt (open A/B: disabled vs balanced). |
| `alibaba/happy-wan/{text-to-video, image-to-video, reference-to-video, edit-video, extend-video}` | HappyWan (Alibaba, 2026-12-07; API-only, no weights): up to 45 s in one pass, 480p/720p/1080p, native audio [P73]; 50% launch discount for the first 7 days | A verified prompting guide: none exists yet. |
| `google/gemini-omni-flash` (v1.2: t2v, i2v, reference-to-video, edit, upscale) and 13 Veo 3.1 variants | Omni listed at $0.0273/s (🟡 not cross-checked against Google's $0.07/s at 720p); Veo 3.1 stays reachable here after its Gemini API shutdown (§5b) | Google's own limits on a fal endpoint: read the fal schema. |
| Grok Imagine 1.5; LTX 2.3 | Listed on the explore pages | 🟡 LTX-2.5 availability on fal was not checked. |

fal also runs an agent (fal Agent) and a ChatGPT plugin 🟢 [F]; both are fal's own routes, outside the MCP's tool list above.

### fal learning sources

- [Playground](https://fal.ai/docs/documentation/model-apis/playground) and [Sandbox](https://fal.ai/docs/documentation/model-apis/sandbox)
- [Model API reference](https://fal.ai/docs/model-api-reference) — concrete endpoint schemas and prompt/output examples.
- [Documentation index for agents](https://fal.ai/docs/llms.txt) — discover current pages before describing an endpoint.
- [Examples](https://fal.ai/docs/examples) — text/image/video integration examples, including ComfyUI deployment.

---

## 3. Runway — Tool Mode, Apps, Agent, Workflows, and timeline assembly

> **Version scope:** `RW-WEB@2026-09-04`. The named model/tool is part of the version record: e.g. a Gen-4.5 fact means `RW-WEB@2026-09-04 / Gen-4.5 / stated mode`, not all Runway video models. `RW-MCP@2026-09-04` is separate. Third-party models and finishing tools: `RW-WEB@2026-12-09` (changelog read; the domain is now runway.com, help articles still on help.runwayml.com).

### Surface selection: the first decision

Runway deliberately offers several overlapping ways to create. The user’s goal determines the correct one.

| Surface | Use when | What an agent must not assume |
|---|---|---|
| **Tool Mode** | A single image/video generation or a named model’s direct settings | That an App’s convenience control will appear here. |
| **Apps** | A known operation such as keyframes, character swap, product video, relight, remove, or upscale | That Runway's first-party Apps are API-accessible — they are not; only a Workflow published as a custom App/endpoint is (see 'Agent and Workflows'). |
| **Agent** | A conversational multi-asset/multi-shot task, planning, scripts, moodboards, an assembled cut, or a guided iteration | That it should act without an outline/review. The user should review its plan before credit-spending. |
| **Workflows** | A reusable, explicit node graph/automation, including custom Apps | That it is an ordinary NLE timeline. It is a graph of model/utility nodes. |
| **Timeline Studio** | Trimming and arranging clips into a shorter cut | That it replaces an advanced local editor for a feature/complex finishing job. |

Tools, Apps, and Agent automatically create a **Session**, which organizes the outputs generated there. Assets can be reused from the Runway library. [Getting started with generative video](https://help.runwayml.com/hc/en-us/articles/37425232841875-Getting-Started-with-Generative-Video) · [long-form workflow](https://help.runwayml.com/hc/en-us/articles/26871350018835-How-to-create-longer-videos-and-films)

### Tool Mode: current base image and video paths

#### Gen-4 Image

Open **Generate Image** from the Dashboard, then choose Gen-4/Gen-4 Turbo Image from the Runway group in the lower-left model selector. Current Gen-4 Image controls are:

- Prompt (text; up to 1,000 characters) and optional image reference; **Describe Image** can make an editable prompt from an upload.
- Aspect ratio: 16:9, 9:16, 1:1, 4:3, 3:4, or 21:9.
- Quantity: 1 or 4 images.
- Advanced: 720p/1080p, Aesthetic Range 0–5, random or fixed seed.
- After generation: **Use** sends the image to generative video; **Vary** starts a new set based on one output.

For persistent/reusable image references, turn on References, upload or pick an Asset, and tag it with a name. A single generation supports up to **three** References. Reference image quality, neutral expression/light, and separate character/environment iteration paths matter more than repeating prose. [Gen-4 Image manual](https://help.runwayml.com/hc/en-us/articles/37053594806419-Creating-with-Gen-4-Image) · [References manual](https://help.runwayml.com/hc/en-us/articles/40042718905875-Creating-with-Gen-4-Image-References)

#### Gen-4.5 video

In Tool Mode with **Video** selected, select **Gen-4.5** in the model picker. The current guide confirms Text-to-Video and Image-to-Video only; it says additional input support is coming, so do not offer unsupported reference/keyframe/audio modes as Gen-4.5 features.

| Setting | Current verified value |
|---|---|
| Inputs | Text for T2V; text + one image for I2V |
| Duration | 2–10 seconds |
| Aspect ratios | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 |
| Output | 720p |
| Frame rate | 24 or 25 fps, in Advanced settings |
| Price | 12 credits per second |
| Iteration | Generate; then favorite, upscale, download, or **Use** the result |

For I2V, the image supplies composition, subject, lighting, and style; prompt primarily for motion/camera/temporal change. Check the image for implied motion that contradicts the requested movement. For T2V, describe both visual content and motion. Runway's own pattern is 'The camera [motion] as the subject [action]' — write the camera half only when the move is deliberately steered (SKILL division of labour); otherwise the subject half alone. [Gen-4.5 creation guide](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5) · [I2V prompting guide](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide)

#### Export choice

On eligible plans, Gen-4.5 Tool Mode and Aleph 2.0 Edit Studio can choose **MP4**, **ProRes** (six listed profiles), or a **PNG sequence** at generation time. ProRes/PNG adds 5 credits per second to the base generation cost. Check the plan and the current dialog; it is not a universal free download option. [Export guide](https://help.runwayml.com/hc/en-us/articles/54396547993491-Exporting-Videos-in-ProRes-and-PNG-Sequence-Formats)

### Apps: current named operations

Open **Apps** in the left sidebar, search or browse, then select an App. Apps are the right answer when a user asks for one of their clearly scoped operations. Input type and credit cost are shown inside the active App; some may support Explore Mode and others require Credits Mode. The iOS app does not currently expose Apps (a mobile browser can). [Apps manual](https://help.runwayml.com/hc/en-us/articles/45570040112531-Creating-with-Apps)

**Video Apps (current list):**

- Performance Capture with **Act-Two**; Animate with Keyframes; Backdrop; Character Swap; Color Grade; Image to Dialogue; Edit Studio; Lighting; Motion Sketch; Multi-Shot; Product Shot Video Builder; References; Remove; Stitch Video; Stylize Video; Time of Day; Upscale; Weather.

**Image Apps (current list):**

- Ad Concepter; Ad Localization; Character Renderer; Cinematic Brainstorm; Create Ad; Expand Image; Mockup; Panel Upscaler; Product Reshoot; Runway Look; Scene Builder; Slide Maker; Story Panels; Stylize Image; Upscale Image; Vary Image; Vary Ad.

**Audio Apps (current list):**

- Stylize Audio; SFX.

Important concrete App routes:

| Request | Current Runway route | Verified constraints / behavior |
|---|---|---|
| Transfer an actor’s performance to an image/video character | **Apps → Performance Capture with Act-Two** | Needs a driving performance video plus character image/video; up to 30 seconds at 24fps. Gesture control applies to character-image input, not character-video input. |
| Transition from a supplied first to end frame | **Apps → Animate with Keyframes** | Use this rather than claiming Gen-4.5 has keyframe input. |
| Prompted transformation of a supplied clip | **Apps → Edit Studio** (Aleph 2.0) | Current mode is Single edit; choose a keyframe, write a precise change, optionally limit a frame range, then generate across the footage. |
| Combine clips | **Apps → Stitch Video** or **Timeline Studio** | Stitch can combine files up to 60 minutes; selection/order is still the user’s editorial decision. |
| One prompted multi-cut asset | **Apps → Multi-Shot** | Official current app list says up to five shots from one text prompt. |
| Video 4K enhancement | **Apps → Upscale** | App listing says upload a video up to 40 seconds for 4K output. |

For Act-Two, use well-lit single-subject source media, typically waist-up or closer, with clear facial features and no interrupting cuts. An image target can receive environmental/gesture motion; a video target preserves its existing scene/camera motion and has no gesture control. [Act-Two manual](https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two)

### Edit Studio / Aleph 2.0: an actual repair route

Open **Apps → Video → Edit Studio**, or search it. Upload/select a Runway asset or drag/drop a video. Current accepted source conditions are conventional aspect ratio, over 2 seconds and under 30 seconds (longer files are trimmed), 480p–1080p, 24–30fps, and no more than 10 cuts/shot changes. An unsupported source should be conformed/split externally before promising an in-platform edit.

Current **Single edit** procedure:

1. Select a keyframe that shows the thing to alter clearly (wide for an environment; close for e.g. eye colour).
2. Use a short, specific change prompt: action verb + desired transformation, e.g. “change the outfit and bag to soft yellow.”
3. Optionally work on a frame range; only the chosen time range spends Aleph generation credits.
4. The keyframe is rendered with an image model, then Aleph applies that appearance through the clip. Review the propagation before accepting it.

Supported creative intents documented by Runway: VFX, relight, background/product/object/wardrobe swap, restyle, and weather/season transformation. **Multi-edit and Expand are marked “coming soon” in the current manual**; do not offer them as an available Edit Studio mode. [Edit Studio manual](https://help.runwayml.com/hc/en-us/articles/51683104370451-Creating-with-Edit-Studio) · [Aleph 2.0 prompting](https://help.runwayml.com/hc/en-us/articles/52150503729171-Aleph-2-0-Prompting-Guide)

### Agent and Workflows

**Runway Agent** is a conversational creative partner. It can plan and generate images, single/multi-shot video, audio/music/voiceover, create storyboards/reference sheets/character sheets, edit images/video, and build/render a timeline. It selects a model automatically (including Gen-4.5 and supported third-party models), but the user may ask for a model. In a sensible workflow the user supplies a brief/assets, reviews Agent’s outline/intent, then asks it to generate or revise the specific scene. A slash command can invoke an Agent Skill such as an ad campaign or mood board. [Agent guide](https://help.runwayml.com/hc/en-us/articles/51601639579667-Creating-with-Runway-Agent)

**Workflows** are node graphs. Create one from **Workflows → + New Workflow**, add input/model/utility nodes, connect compatible ports, use **Run** on one node for isolated testing or **Run All** for the graph, and inspect/cancel parallel runs in Active Runs. Workflows can later be published as custom Apps/endpoints. The canonical stills-first graph is Text → Gen-4 Image → Gen-4 Video, with separate text nodes for still and motion prompting. [First Workflow tutorial](https://help.runwayml.com/hc/en-us/articles/45769159004691-Building-your-first-Workflows)

### Third-party models and finishing tools (`RW-WEB@2026-12-09`)

🟢 [R-off] Runway released no new first-party video model since Gen-4.5 (help page unchanged); it now hosts third-party models next to it, so a Runway run names the selected model and mode like any other surface, and the Gen-4.5 table above never applies to them. Changelog dates:

- **Seedance 2.5:** MCP 2026-08-11, 1080p on all surfaces 2026-08-15; **Draft mode** in Agent 2026-10-02 and in Workflows 2026-11-05 (480p drafts, enhance the favourite to 1080p or 4K; drafts and enhanced versions stay grouped); **Seedance 2.5 Flash** 2026-11-12 (480p/720p, up to 10 image, 5 video and 5 audio references, edit and extend).
- **Seedance 2.6** (`RW-WEB@2026-12-20`, [product page](https://runway.com/product/seedance-2.6), read 2026-12-20; no changelog date read): 4–30 s with sound at 720p, 1080p or 4K, ratios 21:9 to 9:16, prompt, first frame, first and last frame, or image, video and audio references ("Video references can add up to 30 seconds in total, and so can audio references"), edit and extend; also on the Runway API through Runway Dev; "Both are available on Runway" (2.5 stays). Per-modality counts, credits, a 2.6 Draft mode and MCP exposure were not on the page: read the live form.
- **Others:** MiniMax Hailuo 3.0 on Runway Dev (API) 2026-08-05; Grok Imagine 1.5 (MCP) 2026-08-13; Wan 3.0 in Tool Mode and Workflows 2026-08-24 (480p/720p/1080p, image, video and audio references); Kling on the MCP 2026-09-18 (names in the §0 MCP row); Gemini Omni 1.2 Flash (MCP) 2026-11-10; HappyWan and HappyWan Prime on all plans 2026-12-07 (20 credits/s at 1080p per the Runway Dev page). A Kling 4.0 product page exists (runway.com/product/models/kling-4.0); 🟡 its release date is not in the changelog.
- **Model Router** (Runway Dev API, 2026-07-21): the API picks the model per request; its routing history (Activity tab of the dev portal, or the API) shows which model ran. Write the routed model into the receipt, never "Model Router".
- **Finishing:** Runway Ruby converts SDR video (any model's or your own) to HDR (2026-08-20; its own Tool Mode model 2026-08-31; HDR10, HLG or HDR ProRes through the MCP 2026-08-28; Max+ plans); Enhance Frame Rate (2026-09-17, Max+); LTX Alphagen returns a matte with a separate alpha channel and ProRes output (2026-11-13).
- **Host integrations:** panels inside Premiere Pro and After Effects (2026-09-08) and DaVinci Resolve (2026-09-23) generate, restyle with Aleph 2 and place results on the timeline with the user's plan and credits.
- **3D references:** bring or generate (Tripo) a 3D model in Tool Mode and turn it to any angle as a reference; the 3D Turnaround node in Workflows renders a set of 2D views (2026-10-28, Pro+).

### Long-form rule and historical traps

- Runway’s own current film guide treats generative clips as short building blocks, typically 5–10-second storyboard shots. Make character and environment plates first; use references to carry them through shots; assemble with Timeline Studio for short pieces or a full editor for complex/long finishing. [Long-form guide](https://help.runwayml.com/hc/en-us/articles/26871350018835-How-to-create-longer-videos-and-films)
- **Gen-3 Alpha and Gen-3 Alpha Turbo were retired in July 2026.** Never give a new user a Gen-3, Act-One, old Video-to-Video, or Gen-3 keyframe workflow. The current replacement routes are Gen-4.5 for T2V/I2V, Animate with Keyframes for keyframes, and Aleph 2.0 Edit Studio for video transformation. [Runway retirement notice](https://help.runwayml.com/hc/en-us/articles/33350169138323-Creating-with-Video-to-Video-on-Gen-3-Alpha-and-Turbo)

### Runway learning sources

- [Help Centre: current product sections](https://help.runwayml.com/hc/en-us/categories/1500001930562-Video-Editing)
- [Prompting guides and current model manuals](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5)
- [Runway Academy](https://academy.runwayml.com/) — current short video lessons, including [Agent 2.0](https://academy.runwayml.com/tutorial/agent-2).
- [Apps reference](https://help.runwayml.com/hc/en-us/articles/45570040112531-Creating-with-Apps) — recheck this list before routing to an App.

---

## 4. OpenArt — shot tools, persistent assets, Smart Shot, and Director

> **Version scope:** `OA-WEB@2026-09-04`. Values labelled “current default display” are observations of the linked **unversioned form and selected model/mode** on the snapshot date, not durable OpenArt defaults. `OA-MCP@2026-09-04` is a separate scope. `OA-WEB@2026-12-09` is a logged-out read and applies only to the passages that cite it.

### Current suite navigation and persistent assets

The current suite’s left navigation is useful evidence of the product’s information architecture:

- **Chat:** Agent Ori (quick requests) and Director (large projects).
- **Tools:** Video, Image, World, Character, Audio.
- **Assets:** Director Projects, Character & World, Brand Kit, Media.
- **Inspire** plus pinned/all tools.

This matters: OpenArt has a real reusable asset layer. For recurring people, locations, product identity, logo/colours, use saved Character/World/Brand Kit/Media assets and attach/tag them in the actual creation surface. Do not rely on prompt wording alone for continuity. [Current Video suite shell](https://openart.ai/suite/video) · [current Character shell](https://openart.ai/suite/character) · [current World shell](https://openart.ai/suite/world)

### Create Image: current user workflow

1. From Home choose **Create → Create Image**.
2. Select a prompt-only model when text is sufficient; select a reference-capable model when a face/product/pose/style image must guide the output. The picker can filter by capability (e.g. reference or 4K), but availability is dynamic.
3. Write a visually specific prompt. OpenArt’s current starter structure is: **shot type → subject and its attributes → environment and lighting → style**.
4. Set model-exposed resolution, quality, aspect ratio, and quantity. Quality/resolution options vary by model; do not promise them merely because another model supports them.
5. Click **Create**, review the result grid, then download, **Send to Edit Image**, or **Send to Video**. **Image Variations** is a separate tool.
6. Supporting prompt actions: **Prompt from Image** converts an uploaded image into editable text only; it does not turn that source into a visual reference. **Enhance Prompt** revises the text and must be reviewed; Clear Prompt starts over.

[Official current image guide](https://openart.ai/blog/how-to-generate-an-ai-image/)

### Video: direct shot-level routes

The current **Video** tool hub exposes these routes:

- Frame to Video; Text to Video; Smart Shot; Edit Video; Dub Video; Replace Background; Relight Video; VFX; Motion Sync; Lip-Sync; Upscale Video; Replace Character; Extend Video; Add Sound Effect; Restyle Video.

This is a menu of distinct tool modes, not a claim that one generic prompt screen has all controls at once. [Current Video tool hub](https://openart.ai/suite/video)

#### Current Create Video form

The current unauthenticated surface documents the following initial form state; subscription/model selection can alter it:

| Form area | What the user can select/add |
|---|---|
| Mode | **Start/End Frame** or **Text with Reference** |
| Model | Current default display: **Seedance 2.5**; change only through the active model selector |
| Prompt | “Describe your video” |
| Inputs | Upload Media; saved Characters; visual references (JPEG/PNG/WEBP; current hint says 30MB max and 300–6000px per side) |
| References | Current default Seedance view displays **0/50** |
| Controls | Camera; **Auto Polish** prompt; Audio toggle |
| Output | Aspect ratio, resolution, duration, and quantity; current default display is 16:9 / 480p / 5s and 1 of 8 |

This is the exact point at which an agent should say “check the output row after choosing your model,” rather than quoting a platform-wide max. [Current Create Video form](https://openart.ai/suite/create-video)

🟡 Logged-out read, `OA-WEB@2026-12-09` [P79]: the same URL redirected to the Seedance 2.0 page and showed "Model Seedance 2.0", references **0/15** (the 2.0 form's count, not the 2.5 form's 0/50), output 16:9 / 720p / 5 s, Audio On, Camera "Auto Polish". This does not overturn the table above: the signed-in default and the Seedance 2.5 form may differ, so read the signed-in form before quoting a default or a reference count.

🟡 Credit orders of magnitude on OpenArt, Aug 2026 [P56] — dated, read the live estimate: Seedance 2.0 ≈3,000 credits per 15 s at 1080p, ≈6,000 at 4K · Seedance 2.5 ≈1,955 per 15 s and ≈3,905 per 30 s at 720p (1080p not in the Aug 2026 test — read the live estimate) · MiniMax H3 ≈1,350 per 15 s at 2K · Flux 3 Video ≈4,000 per 20 s at 1080p. The same test dates the picker (Flux 3 Video, MiniMax H3 and both Seedance versions selectable in Aug 2026).

Use **Frame to Video** where a supplied still/approved opening image should determine the first frame; use **Text to Video** when there is no image anchor; use the Start/End option only when that option is visible for the selected model. Add a saved Character and separate visual references when identity/appearance must persist. Use Audio only after confirming it is on and supported by the chosen model.

#### Smart Shot, direct video edit, and extensions

- **Smart Shot** is OpenArt’s structured multi-angle/storyboard route. The current screen asks for a scene description, supports character/object and environment references (the visible state shows up to three), previews a **Shot Plan**, and shows an output configuration; its current default display is 16:9 / 480p / Pro / 20s. Treat its exact length/resolution/reference allowance as active-UI/model dependent. [Current Smart Shot form](https://openart.ai/suite/smart-shot)
- **Edit Video** accepts a selected/uploaded source and a text edit description. The current form’s default model is Gemini Omni Flash and its visible input constraint is MP4/MOV, up to 100MB, 1–10s, 720–2160px. The source needs to meet those constraints before the agent proposes an in-platform edit. [Current Edit Video form](https://openart.ai/suite/modify-video)
- Use the dedicated **Extend Video** tool for continuation, not an unsupported request to make a single generator run indefinitely. OpenArt’s public current page describes extensions of up to 10 seconds at a time; verify in the chosen model/tool before running. [Video feature guide](https://openart.ai/ai-video-generator/) 🟡 [P51, 2026-09-07]: All tools → Extend video with Seedance 2.5 selected → upload the clip → describe what happens next — worked on 480p animation clips; Upscale video (1080p / 2K / 4K) sits in the same tools tab and upscaled 480p animation cleanly. 🟡 [P52, 2026-08-06]: audio files attached directly "sometimes confuse" a run — the practitioner attaches voice references as black-screen MP4 video references addressed as `video 1` (post-audio-legal ch. 18); recheck against the current 50-slot Seedance 2.5 pool, which includes audio slots.
- For a local transformation, pick the dedicated mode—VFX, Relight, Replace Background/Character, Restyle, Dub, Lip-Sync, Motion Sync, Upscale, or Add Sound Effect—rather than asking a fresh T2V run to preserve a source video.

### Director: conversation-driven multi-scene production

**OpenArt Director** is distinct from Text/Frame-to-Video. It is a chat-led production route for a concept that should become a multi-scene cut.

1. Start in **Director** and describe the idea. Add an image, scene/person reference, soundtrack, voice, or video if useful; tag a saved Character or World where applicable.
2. Answer the resolution, aspect ratio, and tone questions or let Director choose the initial settings.
3. Review the generated storyboard scene-by-scene before accepting the work.
4. Give conversational changes. The official description says Director should redo the frame/scene requested rather than the entire work.
5. Retain the project in **Director Projects** and use its assets in later revisions.

🟡 [P51]: Agent Ori / Director also serve as the style reverse-engineering LLM of style-control §7 — upload your own drawing, ask for "a detailed master style prompt that recreates exactly this style", reuse the block across image and video runs. OpenArt markets Director as capable of coherent videos up to five minutes and edit-by-chat without a timeline. Treat that as a product capability claim—not a guarantee of perfect continuity, a substitute for reviewing the storyboard, or evidence of a frame-accurate conventional timeline. For precision cuts/finishing, the user may still choose individual tools or a conventional editor. [Director guide](https://openart.ai/blog/how-to-use-openart-director/)

### Characters, Worlds, and Brand continuity

| Asset type | Actual current route | What it gives the user | What it does **not** prove |
|---|---|---|---|
| **Character** | Tools → Character; current quick starts include Create Character, Character Image, Character Video, Talking Video, Motion Sync | A saved character library to attach in new visual/video generations. Character Builder also documents Look Vibe, Gender, Ethnicity, Age; Image-to-Character; and Text-to-Character. | Perfect identity or a particular non-human/anime style. The launch material initially limited Character Builder to photorealistic human characters; recheck current type choices. |
| **World** | Tools → World; quick starts include Create World, 3D World Cam, Cast in Scene | Persistent navigable environment from text/image, camera navigation, then a captured 2D image that can become a video keyframe or be edited. | A downloadable mesh/Gaussian-splat/Unreal/Blender asset. The launch source marks those exports as future work. |
| **Brand Kit** | Assets → Brand Kit | Saved recurring brand/logo/colour/style context in the suite. | That every chosen third-party model will obey logos, exact text, or brand identity without review. |

[Character Builder announcement](https://openart.ai/blog/character-builder-pr/) · [Worlds announcement](https://openart.ai/blog/openart-worlds-press-release/)

### OpenArt’s current platform-level model and workflow facts

- The platform currently lists a dynamic aggregation of leading video/image models (marketing page re-read 2026-09-04): video picker Seedance 2.5, Seedance 2.0, Happy Horse, Kling 3.0, Wan 2.7, Veo 3.1; model library additionally Sora 2, SwitchX, LTX-2.3, PixVerse, Gemini Omni Flash, plus a separate **WAN 3.0** model page, so both WAN 2.7 and WAN 3.0 labels exist (read the live picker); image models GPT Image 2, Grok Imagine, Qwen Image 3, Nano Banana 2, Seedream 5.0 Pro. Clip length: usually ≤15 s, 20 s on LTX 2.3, 30 s on Seedance 2.5 only; resolution up to 4K on many models, 1080p default. The presence of a name in the library does not make all of its modes/settings available in every tool. **Dead or dying routes in that list** (whether OpenArt still lists them was not re-checked): **Sora 2** is discontinued (app 2026-04-26, API 2026-09-24, no successor) 🟢 [OAI-off]; OpenAI shuts `gpt-image-2` down on 2027-02-10 [OAI-off]. Never route to Sora 2, and plan no asset on `gpt-image-2` that must be re-rendered after its shutdown. LTX-2.3 is no longer the newest LTX line: LTX-2.5 (open weights, 2026-08-11) followed it, and most 2.3 LoRAs run on it (renderability §6); read which one the picker offers. **Added since:** model pages for **Kling 4.0** (suite slug `kling-4-omni`) and **HappyWan** (`OA-WEB@2026-12-09`, 🟡 logged out). Model pages for **Seedance 2.6** and **Seedance 2.6 Flash** beside 2.5, 2.5 Flash and 2.5 Draft (`OA-WEB@2026-12-20`, model list only; limits and credits not read).
- The former **OpenArt Workflows** (ComfyUI community workflow area) was sunset on **18 January 2026**. Do not recommend creating or editing an OpenArt Workflow as a current production route; use the suite’s current Tools, Director, or external ComfyUI instead. [Sunset notice](https://openart.ai/workflows/home)
- Commercial rights and premium models/longer/higher-quality renders are plan dependent. Read the active plan/terms; current public material says commercial rights apply on Advanced and above, but this is a purchase/legal check, not a creative inference. [Video FAQ](https://openart.ai/ai-video-generator/)

### OpenArt learning sources

- [OpenArt Tutorials](https://openart.ai/tutorials) — official video tutorials; dates/screens must still be cross-checked with the active product form.
- [Create Image guide, 27 Aug 2026](https://openart.ai/blog/how-to-generate-an-ai-image/)
- [Video tool hub](https://openart.ai/suite/video) and [Director guide](https://openart.ai/blog/how-to-use-openart-director/)
- [OpenArt updates](https://openart.ai/blog/category/updates/) — use this to detect shipped/replaced products.

---

## 5. Arcads — UGC/performance-ad production, not a generic video generator

> **Version scope:** `AR-WEB@2026-08-31`; the Getting Started flow cited below is dated 2 Jul 2026. The connector/API material is separately `AR-MCP@2026-08-31`; do not use a Studio/Mark/Workflow statement as an MCP feature without a live tool check.

### What Arcads is actually for

Arcads is a connected **creative-testing and UGC-ad** workspace. Its current product model is: product/campaign context → actors, images, B-roll and ad scenes → localization/variations → reviewed outputs or reusable workflow. It can contain third-party image/video models, but its actor, script, product-placement, subtitle, translation and batch controls belong to **Arcads**, not to those underlying models. An agent must therefore not relabel an Arcads ad feature as “a Seedance setting” or suggest Arcads for a conventional narrative-film workflow merely because it has B-roll/video generation. [Current platform overview](https://www.arcads.ai/) · [Getting Started, 2 July 2026](https://intercom.help/arcads/en/articles/14531683-getting-started-with-arcads)

The current platform has three higher-level routes with different ownership:

| Surface | What the user supplies/chooses | Correct agent interpretation |
|---|---|---|
| **Studio / project** | Product image, image-generation model, scene prompt, selected image/output and downstream ad tools. Arcads auto-detects the uploaded product in its getting-started flow. | The product asset is the campaign anchor. Use it before asking a model to invent packaging, logo, or product details. |
| **Mark Agent** | Product site/assets, brand and audience information, competitor or winning-ad references, then a campaign request. | A conversational campaign-production route: Mark proposes angles/hooks/scripts, selects actors/scenes and produces an assembled UGC ad. It is not a reason to skip approval of factual claims, brand voice, product depiction, or the final ad. |
| **Workflows** | Explicit input/model/tool nodes, connected assets/prompts/actors, then Run. | A reusable batch pipeline. Treat each node’s visible input/output ports as canonical; do not assume that a Studio or Mark control exists as a node, or vice versa. |

[Mark Agent workflow](https://agent.arcads.ai/) · [Workflow feature guide](https://intercom.help/arcads/en/articles/15393713-what-is-the-workflow-feature)

### Arcads: which form owns which user choice

| User objective | Correct current route and verified direct choices | Do not transfer it to |
|---|---|---|
| Create product/lifestyle stills | **New Project → product upload → image generation**: product image, scene prompt, selected image model; the current flow also offers Prompt Builder and downstream changes to colours/background/elements. | Talking Actor, B-roll, or a generic Seedance/FLUX request without first checking the active model form. |
| Make a person deliver a UGC script | **Talking Actor**: choose a character from the generated image, choose a library voice or clone a voice, add script, optionally let Arcads add emotions, and preview audio before full video. | Animated Actor movement or a generic video model. The actor/script/voice/emotion form is its own surface. |
| Give the actor body/action movement | **Animated Actors**: select the visible movement model (current examples: Clean, Dance, Work), then its duration/aspect-ratio fields; after generation, voice/captions can be swapped. | Talking Actor speech settings, B-roll camera generation, or Cinema Studio camera controls. |
| Produce a product cutaway | **B-roll**: start from a product image, describe the shot, select the active B-roll model, then use that form’s short-clip/batch controls. The current guide gives Seedance 2.0 only as an example, not as a platform default. | Actor/voice/emotion options or a claim that every Arcads model exposes the same controls. |
| Localize an approved ad | **Translate**: choose target language and accent; Arcads describes automatic lip-motion matching. Review the language, claims and lip-sync result per locale. | A new Talking Actor or a text-only translation that is assumed to edit the old video automatically. |
| Generate many creative tests | **Workflow**: choose nodes, connect them, run the pipeline; current examples reuse a product image, script and character avatars across actors/languages. | A promise that an ad Agent/Studio generation will automatically preserve every node-level parameter. |

### Safe ad-production loop for an agent

1. Establish the **campaign boundary**: product, market, approved benefit/offer, audience, platform format, brand restrictions, and whether real-person likeness/voice is authorized.
2. Upload/select the approved product asset and decide the execution: product still, Talking Actor UGC, Animated Actor, B-roll, or a complete Mark/Workflow batch.
3. Set choices only in the selected route’s live form. In particular, choose **actor + voice + script** in Talking Actor; choose **movement** in Animated Actors; choose **model + shot description** in B-roll; choose **locale/accent** in Translate.
4. Review one ad for product accuracy, spoken wording, subtitles, actor/voice appropriateness, localization and visual continuity before generating a batch. Neither a good source product image nor an automated emotion pass approves advertising claims.
5. For scale, turn the approved structure into a Workflow and keep the product, script, actor set, locale and output set explicit at the workflow inputs. Review the batch before publish/export.

### Agent/MCP boundary

Arcads now offers a hosted MCP endpoint as an integration path, in addition to its browser surfaces and public API. It requires an Arcads account and an active subscription with remaining credits; a connected agent must retain the same review/credit boundary as a user in Studio. Current public MCP material advertises operations such as competitor-ad analysis and adapting a hook/static ad, but that is a capability description—not permission to make unverified comparative claims, use an unlicensed likeness/creative, or publish without approval. [Arcads MCP help](https://intercom.help/arcads/en/articles/15655699-arcads-mcp) · [Arcads API guide](https://intercom.help/arcads/en/articles/10538922-arcads-ai-api-documentation)

### Arcads learning sources

- [Arcads Help Centre: complete platform guide collection](https://intercom.help/arcads/en/collections/7500987-how-to-use-arcads-platform)
- [Getting Started walkthrough](https://intercom.help/arcads/en/articles/14531683-getting-started-with-arcads) — current UI baseline; recheck the selected model/mode form.
- [Workflow Feature](https://intercom.help/arcads/en/articles/15393713-what-is-the-workflow-feature) — current node/batch concepts and examples.
- [MCP documentation](https://intercom.help/arcads/en/articles/15655699-arcads-mcp) — integration only; does not replace user approval.

---

## 5b. Google: Flow, Gemini app, Gemini API and Gemini Enterprise Agent Platform

> **Version scope:** `FLOW-WEB@2026-12-09`, `GEMINI-APP@2026-12-09`, `GEMINI-API@2026-12-09`, `GEAP@2026-12-09` (ledger). Model capabilities and prompt syntax: platforms-models.md (Veo 3.1 and Omni profiles) and video-prompting ch. 12g; this section only says where each Google video model runs.

🟢 [G-off] Google's current video model is **Gemini Omni Flash 1.2** (2026-11-05). Veo has left most Google surfaces; there is no Veo 4 (the DeepMind model page still shows Veo 3.1). Genie 4 (`genie-4`, 2026-11-19) is an interactive world model, not a shot generator.

| Surface | Video models on 2026-12-09 | Route facts |
|---|---|---|
| **Flow** (web) | Omni Flash 1.2 and **Veo 3.1 Lite** only. Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 left Flow on 2026-12-05 (🟡 date from secondary reports quoting the earlier help page [P80]; the current menu is 🟢); Veo Extend in Flow ended 2026-11-05. | Modes, edit, credits and regions: below. |
| **Gemini app** | Omni 1.2 Flash: 3–10 s clips, up to 15 s on AI Ultra; up to 5 images + 1 video as input; multi-turn edits, extend by another 10 s, avatars (`@username`), GIFs. | Uploading a video for edits or avatars is not available in the EEA, Switzerland, the UK and some US states. |
| **Gemini API / AI Studio** | `gemini-omni-1.2-flash` (GA). `gemini-omni-1.1-flash` requests route to 1.2 since 2026-12-03; `gemini-omni-flash-preview` shut down 2026-10-22. **No Veo:** `veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview` and `veo-3.1-lite-generate-preview` shut down 2026-10-22 (named replacement `gemini-omni-1.2-flash`); Veo 3.0 and 2.0 shut down 2026-06-30. | $0.07/s at 720p per the launch post. Editing and extending uploaded videos are not available in EEA/CH/UK. |
| **Gemini Enterprise Agent Platform** (the former Vertex AI) | The only Google surface with GA Veo: `veo-3.1-generate-001` and `veo-3.1-fast-generate-001` (GA since 2025-11-17, retirement "May 4, 2027 or later"), `veo-3.1-lite-generate-001` (Preview, no reference images); Omni 1.2 as well. | Provisioned Throughput or fixed quota only, "Pay-as-you-go: Not supported"; us-central1; English prompts. Veo: 4/6/8 s, reference-image-to-video 8 s only, 4K on the standard model only (Fast and Lite ≤1080p), Extend (preview) adds 7 s to a 1–30-s 24-fps MP4, up to 37 s in all. Omni Extend here adds 3–10 s onto up to the last 30 s of input, up to 40 s in all. |
| **Third-party hosts** | Veo 3.1 stays reachable on hosts: fal (13 variants, §2); Runway (§3, §0 MCP row). Omni Flash 1.2 on fal, Runway MCP and Higgsfield (§1); Adobe Firefly hosts Omni (Adobe MAX 2026-11-10 [P71]). | Record the host's model ID and mode; the host's limits, not Google's, apply. |

Routing consequence: without an Enterprise quota, Veo 3.1 runs only on a host (fal, Runway) or, as Veo 3.1 Lite, in Flow; a project planned on Veo 3.1 keeps its model there, any other Google route is Omni Flash 1.2.

### Flow (web): modes, edit, credits, regions

🟢 [G-off, `FLOW-WEB@2026-12-09`]

- **Omni 1.2 without a plan:** Text to Video, Frames to Video (web only), Ingredients and V2V edit, all 3–10 s. **With Plus, Pro or Ultra:** 3–15 s; Omni Extend adds 3–10 s with up to 3 image references (web only); upscale from 360p to 1080p (4K on Ultra); custom voices.
- **Veo 3.1 Lite in Flow:** 720p, 4/6/8 s, first frame or first + last frame, Ingredients 8 s only; no edit, no extend.
- **V2V edit:** upload up to 60 s / 1 GB and trim to at most 30 s; edit a segment of at most 10 s (15 s on a plan); up to 3 conversational turns; a Flow Agent toggle; **Scenebuilder** arranges, trims and downloads; "Save frame as ingredient" turns a frame into a reference.
- **Credits (pricing that changes the workflow):** 50 free per day; monthly add-ons Plus +200, Pro +1,000, Ultra +10,000 (the $100 tier) or +25,000 (the $200 tier). Omni costs 1 credit/s at 360p and 3 credits/s at 720p, and seconds 11–15 cost double; Veo 3.1 Lite costs 10 credits per clip (5 on Ultra). Omni drafts at 360p cost a third of 720p per second; upscaling the kept take needs a plan (read the live estimate). Without a subscription, video generation may be unavailable at peak demand, roughly 14:00–17:00 UTC; check availability before scheduling a run.
- **Regions:** Flow itself is available in Germany (the EEA country checked); editing uploaded videos and Avatars are not available in the EEA, Switzerland and the UK; editing or generating speech in uploaded videos is blocked everywhere; prominent people cannot be generated. From the EEA, CH or the UK, a generative re-render of the user's own footage therefore cannot run in Flow or the Gemini app: route it to Higgsfield Editing Room (§1), Runway Edit Studio (§3) or another V2V surface.

[Flow models](https://support.google.com/flow/answer/16352836) · [credits](https://support.google.com/flow/answer/16526234) · [edit](https://support.google.com/flow/answer/16935718) · [regions](https://support.google.com/flow/answer/16353544)

---

## 5c. Kling: own web app and API

> **Version scope:** `KLING-WEB@2026-12-09`, `KLING-API@2026-12-09` (ledger). Model profile and prompt syntax: platforms-models ch. 21 and video-prompting ch. 12g; this section is the surface only.

🟢 [K-off]

- **Line-up:** Kling 4.0 (early access 2026-09-28, GA 2026-10-15) and Kling 4.0 Flash; before that Kling 3.0 native 4K (2026-04-23), Kling 3.0 Turbo with upgraded 3.0 Omni editing (2026-06-17); Kling Image 4.0 (2026-11-17). The API model list reads 4.0, 4.0 Flash, 3.0 Turbo, 3.0 & 3.0 Omni, O1, 2.6, 2.5 Turbo, Motion Control, Multi-element editing, Avatar.
- **Web app, Kling 4.0:** two separate entries that do not combine in one task. **Omni Reference** takes up to 15 assets: 10 images, 5 videos (30 s in all, shared between the edit video and video elements), 7 elements (at most 3 video elements, each built from 3–8 s of footage), 3 voice profiles (5–30 s of audio each); audio upload is voice only, music and effects are described in the prompt. **Keyframes** takes up to 10 images (first, last, middle frames) and no other reference type. Smart Storyboard (multi-shot) and audio-visual sync are always on, with no toggle. 3–30 s in 1-s steps; 720p, 1080p or 4K, 10-bit HDR at 1080p and 4K. Video editing: up to 5 clips, 1 primary. Extension to 2 min is announced "coming soon", not shipped. **Kling 4.0 Flash:** 3–20 s, 720p, SDR only, no first/last frame or keyframes, no voice cloning.
- **Finishing:** one-click Dolby Vision on Kling 4.0, early access for Premier plans and above (2026-12-01).
- **API:** `/omni-video/kling-4.0`, `/image-to-video/kling-4.0`, `/text-to-video/kling-4.0`; content types `refer_image` and `feature_video` (reference) versus `base_video` (edit), `element` (`element_id`), `voice` (`voice_id`); the prompt addresses assets as `@id`; the Omni endpoint classifies the prompt's intent (generate or edit) and routes it; `resolution` (default 1080p), `dynamic_range` (sdr / hdr). It needs a Flagship resource pack.
- **Hosts differ from Kling's own app:** Higgsfield's Kling 4.0 entry offers 720p or 1080p and the modes References / Frames / Edit video (§1); fal's `kling/v4/*` has no negative field (§2); Runway, fal and the Higgsfield API use a "Kling O3" name that Kling's docs do not use (🔴 mapping unverified, probably 3.0 Omni). Write the host's own label.
- 🟡 **Vendor agent skill:** "Kling Skills" (klingai-dev, updated 2026-10-28; video, image and element management through the Kling API, for Claude Code, Codex, Cursor and others) [P81]; contents not audited. An optional API route, never a dependency of this skill.

---

## 5d. ByteDance first-party Seedance surfaces: Dreamina / CapCut and BytePlus ModelArk

> **Version scope:** `DREAMINA-WEB@2026-12-09`, `BYTEPLUS-API@2026-12-09` (ledger); Seedance 2.6 lines `DREAMINA-WEB@2026-12-20`, `BYTEPLUS-API@2026-12-20`. Seedance doctrine: video-prompting ch. 14b; Seedance on Higgsfield: §1.

- **Dreamina (web), Seedance 2.6** (`DREAMINA-WEB@2026-12-20`, product page only, form not seen) [BD-off]: "Seedance 2.6" and "Seedance 2.6 Flash", 4–30 s, longer footage by multi-round extension. 2.6: 720p, 1080p and "native 4K for eligible accounts" (4K "restricted to allowlisted users"), up to 50 references (30/10/10); Flash: 720p/1080p, up to 20 (10/5/5), "Choose Flash for quick variations and switch to Seedance 2.6 when you need native 4K output or more than 20 references." Launch credits at 720p: 37 per second for 2.6 and 14 for Flash (29 and 10 during the launch offer). ⚠️ The page offers "Draft mode for 480p previews before rendering a final video at up to 1080p" on 2.6, which the API contract does not have (video-prompting ch. 14b settles it). Long video, Smart Edit and the 5,000-character cap are not confirmed for 2.6.
- **Dreamina (web):** Seedance 2.5 Flash runs in AI video, AI Canvas and AI Agent, in the modes "Omni reference" and "First and last frames" (labels as on the product page; 🟡 the form itself was not seen). Dreamina positions Flash as the preview tier: "Reuse the prompt and references in Seedance 2.5 for a higher-quality version" 🟢 [BD-off]. 🔴 Not re-checked since 2026-08: Long video and Smart Edit (video-prompting ch. 14b, P29/P30), Agent and Canvas changes, CapCut's Seedance workspace. Write a Dreamina mode as `omni_reference ("Omni reference")` only after reading the live form, otherwise `id (label unverified)` as in §1.
- **BytePlus ModelArk (API)** 🟢 [BD-off]: model IDs include `dreamina-seedance-2-5-flash-261115`, `dreamina-seedance-2-0-fast-260128` and `dreamina-seedance-2-0-mini-260615` (read the live model list for the others).
  - **Mode as a parameter:** `omni_reference_task_type` ∈ {`auto`, `reference`, `edit`, `extend`} (default `auto`; 2.5 series and 2.6, `BYTEPLUS-API@2026-12-20`). An explicit type is validated synchronously (`InvalidParameter.TaskTypeMismatch`, `InvalidParameter.TaskTypeConstraint`); `auto` lets the model infer edit, extend or reference from the prompt and a wrong guess surfaces only asynchronously. Set it explicitly: the API form of naming the mode. Under `auto` the tutorial requires the intent in words: an edit prompt contains at least one of "edit the video", "add", "delete/remove", "modify/replace/change"; an extension prompt one of "extend forward/backward", "continue", "continue the story".
  - **Seedance 2.6** (`BYTEPLUS-API@2026-12-20`): `dreamina-seedance-2-6-261215`, "publicly available" for trials and API calls, ap-southeast-1 only (Volcano Engine in mainland China: `doubao-seedance-2-6-261215`). Same tasks, inputs and parameters as 2.5 except: resolution `720p` (default), `1080p` or `4k` only, no `draft` (tutorial: "Draft mode is supported only by Seedance-2.5"), offline `flex` tier not supported. `dreamina-seedance-2-6-flash-261215` (720p/1080p, 10 images / 5 videos / 5 audio) has a model page and prices, but "online trials and API calls will be available soon". Prices per million tokens without / with video input: 2.6 $11.70 / $7.00 at 720p, $12.80 / $7.70 at 1080p, $5.20 / $3.20 at 4K; 2.6 Flash $4.70 / $2.80 at 720p, $4.20 / $2.50 at 1080p; 2.5 $10.70 / $6.40 at 720p. A 5-s 16:9 clip without video input: 2.6 $1.264 / $3.110 / $5.054, Flash $0.508 / $1.021 (pricing page; the 2.6 launch page quotes $11.30, so read the live estimate). Moderation failures are not billed. Version comparison: video-prompting ch. 14b.
  - **Draft Mode** (Seedance 2.5 only; not Flash, not 2.0): `draft: true` renders at 480p and bills as 480p; the final is a call with `content.draft_task.id` plus `resolution` 1080p or 4k that reuses the draft's prompt, references, duration, ratio, seed, `generate_audio` and `omni_reference_task_type` (sending them again is an error) and bills at the target resolution. Draft task IDs created from 2026-10-28 10:00 UTC+8 stay valid 14 days, older ones 7 days.
  - **Ratios:** output 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 or `adaptive`; [0.4, 2.5] is the allowed ratio of INPUT images and videos. An off-list output ratio (e.g. 5:4) arises only by inheritance: an edit, an extension, or a first/last frame with `adaptive`.
  - **Retention:** output URLs stay 24 h (at most 100 downloads), non-draft task IDs 7 days: the slate's `Store in` row downloads at once.

[BytePlus Seedance 2.5 tutorial](https://docs.byteplus.com/en/docs/modelark/seedance-2-5) · [Dreamina Seedance 2.5 Flash](https://dreamina.capcut.com/seedance/seedance-2-5-flash)

---

## 6. Cross-platform workflow routing

> **Version scope:** This is a routing synthesis, not a new platform version. Each row inherits the named platform/surface key from the version ledger; an agent must output that key when applying a row to a real generation.

### What to choose for the actual user request

| User needs | Best first route | Why | Do not promise |
|---|---|---|---|
| Test the same source/prompt against several models, compare cost, then integrate in code | **fal Sandbox → specific Playground → API** | This is fal’s purpose-built comparison/reproducibility flow. | A shared set of model controls or a video-edit timeline. |
| Create or precisely revise a still in a conversational workspace | **ChatGPT native: Images 2.6 (`gpt-image-2.6` family; model choice: 'ChatGPT native image generation')** | It supports prompt-led reference use and iterative follow-up edits in one chat. | A native video render, external provider workspace, or API-only output controls. |
| Generate a provider image/video without leaving an MCP-capable chat/agent | **Named provider MCP**, after provider sign-in, workspace and credits are verified | Route choice: the route table in §0 'Mandatory route declaration'. | Web-UI parity, or an unexposed feature such as OpenArt Smart Shot (account boundary: 'Mandatory route declaration'). |
| Direct a cinematic shot with direct film-grammar settings, shared cast/assets, and a project context | **Higgsfield Cinema Studio 4.0** | Genre/era/tempo/light/camera/lens/aperture/Emotion Wheel are native UI controls; 🟡 whether they bite on Seedance 2.5 is settled per project by the §1 A/B ('Do the controls bite?'). | Output above the §1 verified 30 s / 1080p until the active dropdown confirms it. |
| Cheap draft takes, then the approved take at 1080p or 4K with its performance kept | **Higgsfield Video → Seedance 2.5 Draft Mode** (Runway Agent/Workflows Draft mode, or BytePlus `draft_task` over the API) | The final re-renders the selected draft with its seed and references (§1 'Seedance 2.5 Draft Mode and Flash', §5d). | A prompt change between draft and final (that is a new generation); availability in the US; a Draft route on the Higgsfield API. |
| Generate a controlled still and animate it with one current Runway model | **Runway Tool Mode: Gen-4 Image → Use → Gen-4.5 I2V** | The output handoff and reference process are documented. | Gen-4.5 start/end frames, video editing, or arbitrary external reference modes. |
| Replace/re-light/restyle/remove something in a short source video, or re-render the user's own footage | **Higgsfield Editing Room** (per-moment tools incl. a brush mask), **Runway Edit Studio**, or the matching **OpenArt Video** edit tool; Flow's V2V edit only outside the EEA, CH and the UK (§5b) | Each exposes dedicated edit routes; use source constraints to choose. | That an arbitrary long/high-FPS/multi-cut clip will upload successfully, or that Flow or the Gemini app edits uploaded video from the EEA, CH or UK. |
| Animate a character’s actual performance from an actor/driving clip | **Runway Act-Two** | It explicitly maps driving performance to character image/video and has gesture rules. | A full-body, multi-character, cut-heavy performance transfer without testing. |
| Make a multi-shot scene without hand-assembling every shot | **OpenArt Smart Shot** or **Runway Multi-Shot App** | Both are explicitly structured multi-shot modes; OpenArt shows a Shot Plan, Runway states up to five shots. | A conventional editable timeline from either generator. |
| Take a concept to an AI-assembled story/campaign/short video by conversation | **OpenArt Director** or **Runway Agent** | Both are chat-based planning/production surfaces, with different asset/timeline approaches. | Autonomous final approval or guaranteed cross-scene continuity. |
| Produce testable UGC/ad variations from product assets, actors, scripts and locales | **Arcads Studio → Talking/Animated Actor or B-roll → Workflow**; use **Mark** where a campaign-level conversational route is wanted | Its asset, actor, localization and batch surfaces are designed for creative testing. | Cinema-Studio film controls, generic model parity, unreviewed advertising claims, or automatic publication. |
| Preserve a recurring person/location/brand in OpenArt | **Character / World / Brand Kit** then the selected shot tool | This uses the suite’s persistent asset model. | Exact text/logo rendering or a model’s undocumented reference support. |
| Plan script → shots → storyboard → take/cut table in one shared planning document before any generation (storyboard-first model, workflows W10) | **FilmFlow Pro** (`FILMFLOW-WEB@2026-09-07`) if its frames stay look-free and it exports the production-pipeline ch. 2 schema; otherwise a Markdown shot board + grey sketches | Script, shot list and storyboard frames are one linked document with an animatic; the take/cut table and camera setup system are the skill's own additions on top. | AI renderings or an export/API — not on its public pages on the check date; any generation at all. |
| Need geometry-consistent location views | **OpenArt World → captured keyframes**; otherwise external 3D/blockout | World is a navigable persistent scene and captured output can seed video. | Current export to mesh/splats; it is not shipped in the cited source. |

### Continuity strategy by platform

| Platform | Agent-safe continuity mechanism |
|---|---|
| Higgsfield | Create/reuse Elements (cross-project, "My elements") and Soul ID characters (Soul family; in Seedance via their Character element, §1); add relevant references; use one project brief and shot folders. |
| fal.ai | Host/preserve canonical assets yourself and pass the URLs/files the selected endpoint accepts. The API result is a response with media URLs, not a film bible. |
| Runway | Create neutral character/environment plates; tag up to three reusable Gen-4 image References; store in Assets; animate approved stills. |
| OpenArt | Save Character, World, Brand Kit, and Media assets; attach them in the selected tool or tag them in Director. |
| Arcads | Retain the approved product asset, actor/voice choice, script, locale and winning creative structure; make all of them explicit Workflow inputs when scaling. |
| ChatGPT native | Keep the approved image and its reference/prompt context in the conversation while iterating; deliberately download/attach the final still when another provider must use it. |

### A universally safe production loop

1. Define a shot and its intended output shape/length before entering a generator.
2. Establish identity/location/style in a still or persistent asset first.
3. Use the platform’s own continuity/reference channel, not only prose.
4. Select the model **after** choosing the platform/surface and inspect the live settings that remain.
5. Make short validated clips; review in the six passes of post-audio-legal ch. 19 (identity → continuity → timing and action evidence → camera → audio → style; geography and light are the continuity pass, editability = ENDING STATE reached).
6. Use a dedicated edit/extend route for a local defect; regenerate only where the model/surface cannot make the repair.
7. Assemble longer work in the platform’s stated sequence surface (Higgsfield project/tempo, Runway Timeline Studio/Agent, OpenArt Director/Smart Shot) or a conventional editor as appropriate.

---

## 7. Secondary-source audit: tutorials, blogs, and YouTube

Primary product documentation is the authority for current UI, limits, plan access, and cost. The following external/tutorial pass was still useful as a **staleness check**, not as a replacement authority.

| Source checked | Date / status | How it was used |
|---|---|---|
| [StackPicks: Higgsfield tutorial](https://stackpicks.dev/blog/how-to-use-higgsfield-ai-tutorial-2026) | Updated 16 Aug 2026 | Explicitly **not** used for feature facts: it claims 5–8-second clips and older preset counts, contradicting Higgsfield’s 12 Aug 4.0 guide (30 seconds, 30+ movements, 50 refs). This is the practical reason agents must reject even recent influencer/tutorial claims when the live primary source disagrees. |
| [OpenArt Image-to-Video YouTube tutorial](https://www.youtube.com/watch?v=r6k8EqCQzQY) | 7 Apr 2026 | Found as a beginner walkthrough. It can help a user see a basic upload→motion→generate flow, but it predates current Director, current suite navigation, and current model/tool list; no UI fact above depends on it. |
| [OpenArt official Tutorials](https://openart.ai/tutorials) | Current page | Preferred over third-party videos because it is maintained by the provider; still cross-check the screen/model dropdown. |
| [Runway Academy](https://academy.runwayml.com/) | Current | Preferred learning source for current Agent/Apps usage; current Help Centre remains the authority for constraints. |
| Higgsfield Academy / Creator Hub | Redesigned Aug 2026; courses again since 2026-10-16 | Preferred current learning source; the changelog records that old courses were retired in favour of video lessons/Keypoints, then a new course format ("AI Creation: First Steps") was added. |
| [Arcads Getting Started](https://intercom.help/arcads/en/articles/14531683-getting-started-with-arcads) | 2 July 2026 | Preferred current walkthrough for product → image → Talking Actor/Animated Actor/B-roll/Translate/Workflow routing; it supersedes older avatar-only Arcads videos. |

**Research discipline:** an external walkthrough can contribute a user-experience observation only when it matches a current primary source. It cannot establish a technical limit, price, supported input, plan entitlement, model availability, or button name. Screens in videos age faster than prompts.

---

## 8. Maintenance protocol

This reference is intentionally dated. Re-verify the marked volatile areas before any production run and update the document with the primary URL and date:

- model dropdown contents, model-specific input forms, reference counts, duration/resolution/audio options;
- each MCP server URL, exposed tool/schema list, client transport, account/workspace authorization, result destination and MCP-only billing/plan exceptions; never infer web-UI parity from an integration announcement;
- ChatGPT native image availability and the current `gpt-image-2.6` (flare/sunburst)/Image API/Responses API boundaries; distinguish ChatGPT plan/workspace limits from API credentials and billing; re-verify the Images-2.5 improvement claims (edit locality, identity/style hold, speed) against production before promoting them from 🔴 to 🟢;
- Arcads actor/voice/model/movement/localization forms, Mark abilities, Workflow node ports, MCP/API scope and credit requirements;
- all plan, credit, export, and commercial-use claims;
- current product names, especially Higgsfield Cinema Studio release names and Runway Apps;
- Higgsfield standalone perspective/storyboard tools referenced in production-pipeline ch. 9 and 16 (Angles, Shots, Start & End Frame, WAN Camera Control — Popcorn and DoP are already receipted in the §1 table named below): confirm presence and current label in the live tool picker; if confirmed, add a row to the "What else the current Higgsfield UI can do" table with URL + date and replace the undated warning in ch. 16;
- release/retirement notices (Runway and OpenArt have recently retired entire prior surfaces; Google retired Veo from the Gemini API and most of Flow within six weeks; OpenAI discontinued Sora);
- regional availability: Higgsfield's Seedance 2.5 family is marked not available in the US; Google's uploaded-video edits are blocked in the EEA, CH and the UK;
- MCP authentication changes (Higgsfield switches DCR off on 2027-01-01: update the MCP client to a CIMD-capable version before then and authorize again if prompted; reconnecting a client that still uses DCR does not migrate it);
- any claim of native 4K, multi-minute generation, “unlimited,” “perfect consistency,” autonomous generation, or third-party model parity.

**Key history:** Arcads web and MCP keep the 2026-08-31 snapshot (`AR-WEB@2026-08-31`, `AR-MCP@2026-08-31`); `FILMFLOW-WEB@2026-09-07` was added and live-checked on 7 September 2026; the OpenAI image keys were refreshed to the **GPT Image 2.5** family on 9 September 2026 (`CGPT-IMG@gpt-image-2.5@2026-09-09`, `OPENAI-IMG-API@gpt-image-2.5@2026-09-09`, API model list live-read that day), superseded by the **GPT Image 2.6** keys `CGPT-IMG@gpt-image-2.6@2026-12-09` / `OPENAI-IMG-API@gpt-image-2.6@2026-12-09` (announcement and API guide read 2026-12-09, ChatGPT app not opened); `HF-MCP@2026-09-12` was added from a session tool-list read on 12 September 2026. The 2026-12-09 pass added `HF-CS4@2026-12-09` / `HF-WEB@2026-12-09` (vendor changelog and blog, shell not re-read), `HF-MCP@2026-12-09` (session tool-list read), `HF-API@2026-12-09` (Seedance 2.5 reference/edit/extend and Cinema Studio schemas), `FAL-WEB@2026-12-09` (named endpoint schemas), `RW-WEB@2026-12-09` (changelog), `OA-WEB@2026-12-09` (logged out), and the new surfaces `FLOW-WEB`, `GEMINI-APP`, `GEMINI-API`, `GEAP`, `KLING-WEB`, `KLING-API`, `DREAMINA-WEB`, `BYTEPLUS-API`, all @2026-12-09; every older key stays valid for the text that cites it.

When a source conflict remains unresolved—as with the Higgsfield output-form conflict recorded in §1 'Output configuration'—record the conflict, use the lower verified capability as the working assumption, and ask the user to read the live control rather than guessing.
