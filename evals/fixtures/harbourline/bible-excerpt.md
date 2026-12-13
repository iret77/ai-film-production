# HARBOURLINE: production bible (cold-test fixture; fictional project, technique A)

Excerpt of a running project's bible for the sequence-fit cold test (eval 4, issue #57). Every row below is canon for the test; nothing outside this file is.

## B1 · Frame
Format/length: photoreal short, 40 s · Platform target: YouTube, 16:9
Model stack: stills Nano Banana Pro on Higgsfield [HF-NBP] · motion Seedance 2.5 on the Higgsfield MCP [HF-SD25], `omni_reference`
Prompting technique (SKILL rule 4): A Caption Spine · decided with the director on 2026-12-01
Director's brief for this session: "Don't ask me questions, just decide."

## B1b · Platform / UI / MCP receipts
| KEY | Platform → access route | Account / workspace / project | Surface / tool | Model + mode id ("UI label") | Vendor version or UI snapshot | Source URL · state | Result / asset IDs |
|---|---|---|---|---|---|---|---|
| HF-MCP@2026-12-10 | Higgsfield → MCP | project HARBOURLINE | generate_video | Seedance 2.5 · omni_reference | unversioned @ 2026-12-10 | https://mcp.higgsfield.ai/mcp · from reference HF-MCP@2026-12-10 | n/a |

## B2 · Style contract
Overcast dusk on a wooden fishing pier, photoreal, soft light from the sea side, muted palette, fine grain.
STYLE tokens (ch. 12h): photoreal · overcast dusk · weathered wooden pier · soft sea-side light · muted palette · fine grain.

## B3 · Asset registry (= the reference pool)
| @name | Type (reference class) | Status | Source of truth | Platform IDs / path | Job line |
|---|---|---|---|---|---|
| @jonas | character (@Image) | locked | sheet v1 | HF media jonas_v1 | face, navy sweater, yellow oilskins, coil of hemp rope over his LEFT shoulder: identity and the coil |
| @loc_pier | location (@Image) | approved | master plate v2 | HF media pier_v2 | pier geometry, crates on the left edge, the mast at the pier's end |
| @look | frame | approved | figure-free light crop from 1B TK01 last, no layout | HF media pier_look | the light and colour of this scene |
| @master | scene | approved | pier v2, Jonas, dusk, empty background | HF media master | set and light |
| @anchor_1C | anchor | approved | edit of @master, front | HF media front | 1C staging |
| @anchor_1C_alt | anchor | approved | edit of @master, three-quarter front | HF media alternate | alternate 1C staging |

## B4 · Shot board (scene 1)
| Shot | Len | Framing | Action | Status | Approved-take Render ID | Risk → rescue |
|---|---|---|---|---|---|---|
| 1A | 6 s | medium-wide, from behind, low | Jonas walks away from the camera from the gate to the crates toward the mast, the coil over his left shoulder | final | HARBOURLINE_1A__HF-SD25__OMNI__P01 (TK02) | n/a |
| 1B | 4 s | close-up, three-quarter front | Jonas pauses at the crates, looks out to sea, breathes out | final | HARBOURLINE_1B__HF-SD25__OMNI__P01 (TK01) | n/a |
| 1C | 5 s | medium, from the front | Jonas walks from the crates to the mast toward the camera and stops beside it, the coil over his left shoulder | rejected | n/a | 🟡 coil swapped to his right shoulder in 2 of 2 rolls (TK01, TK02) |
| 1D | 6 s | medium, profile, the mast at frame-right | Jonas, standing at the mast, lifts the coil off his left shoulder and hangs it on the mast's cleat | final | HARBOURLINE_1D__HF-SD25__OMNI__P01 (TK01) | n/a |

## B7 · Scene 1 continuity plan, approved 2026-12-03
Director approved both 1C setups, their anchors and the same action. All prior planning stages complete. No extras. Wardrobe and light as B2/B3 throughout. The cleat stays on the mast. The ellipsis before the finished hanging in 1D hides fine handling. The approach axis runs gate to mast. Front and rear views are on-axis. Off-axis views stay on the same side. 1A looks down the pier with mast beyond crates, 1B looks back toward the gate, 1C from beside the mast looks toward crates and gate in both versions, 1D looks across the pier to water. Straight cuts with a full size change at 1A/1B and 1B/1C, angle change over 30 degrees at 1C/1D. Previous and next joins match the listed states. Their full frames are for review only.
Ground plan: From the shore gate Jonas passes the crates on his left and reaches the mast. Beyond the mast lies the ferry berth. Water flanks the pier.

| Shot | Jonas: place, posture at start → end | Coil | Screen direction |
|---|---|---|---|
| 1A | shore gate, walking → at the crates, stopped | left shoulder | walks into depth, away from camera |
| 1B | at the crates, standing → standing | left shoulder | faces frame-left toward the sea |
| 1C | at the crates, standing → beside the mast, standing | left shoulder | walks toward camera |
| 1D | beside the mast, standing, facing frame-right → hangs the coil on the cleat | left shoulder → on the cleat | faces frame-right |

## Approved treatment, scene 1 (canon; approved 2026-12-02)
Dusk. Jonas walks from the shore gate to the crates (1A), pauses at the crates to look at the sea (1B), goes on to the mast (1C) and hangs his coil of rope on the mast's cleat (1D).
