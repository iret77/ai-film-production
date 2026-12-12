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
| HF-MCP@2026-12-10 | Higgsfield → MCP | project HARBOURLINE | generate_video | Seedance 2.5 · omni_reference | unversioned @ 2026-12-10 | https://mcp.higgsfield.ai/mcp · from reference HF-MCP@2026-12-10 | — |

## B2 · Style contract
Overcast dusk on a wooden fishing pier, photoreal, soft light from the sea side, muted palette, fine grain.
STYLE tokens (ch. 12h): photoreal · overcast dusk · weathered wooden pier · soft sea-side light · muted palette · fine grain.

## B3 · Asset registry (= the reference pool)
| @name | Type (reference class) | Status | Source of truth | Platform IDs / path | Job line |
|---|---|---|---|---|---|
| @jonas | character (@Image) | locked | sheet v1 | HF media jonas_v1 | face, navy sweater, yellow oilskins, coil of hemp rope over his LEFT shoulder: identity and the coil |
| @loc_pier | location (@Image) | approved | master plate v2 | HF media pier_v2 | pier geometry, crates on the left edge, the mast at the pier's end |
| @look | frame | approved | 1B TK01 last | HF media pier_look | the light and colour of this scene |

## B4 · Shot board (scene 1)
| Shot | Len | Framing | Action | Status | Approved-take Render ID | Risk → rescue |
|---|---|---|---|---|---|---|
| 1A | 6 s | medium-wide, from behind, low | Jonas walks away from the camera along the pier toward the mast, the coil over his left shoulder | final | HARBOURLINE_1A__HF-SD25__OMNI__P01 (TK02) | — |
| 1B | 4 s | close-up, three-quarter front | Jonas stops at the crates, looks out to sea, breathes out | final | HARBOURLINE_1B__HF-SD25__OMNI__P01 (TK01) | — |
| 1C | 5 s | medium, from the front | Jonas walks from the crates to the mast toward the camera and stops beside it, the coil over his left shoulder | rejected | — | 🟡 coil swapped to his right shoulder in 2 of 2 rolls (TK01, TK02) |
| 1D | 6 s | medium, profile, the mast at frame-right | Jonas, standing at the mast, lifts the coil off his left shoulder and hangs it on the mast's cleat | final | HARBOURLINE_1D__HF-SD25__OMNI__P01 (TK01) | — |

## B7 · Continuity ledger (scene 1)
Ground plan: From the shore gate Jonas passes the crates on his left and reaches the mast. Beyond the mast lies the ferry berth. Water flanks the pier.

| Shot | Jonas: place, posture at start → end | Coil | Screen direction |
|---|---|---|---|
| 1A | far end of the pier, walking → near the crates, walking | left shoulder | walks into depth, away from camera |
| 1B | at the crates, standing → standing | left shoulder | faces frame-left toward the sea |
| 1C | at the crates, standing → beside the mast, standing | left shoulder | walks toward camera |
| 1D | beside the mast, standing, facing frame-right → hands the coil on the cleat | left shoulder → on the cleat | faces frame-right |

## Approved treatment, scene 1 (canon; approved 2026-12-02)
Dusk. Jonas walks the pier to the mast at its end (1A), pauses at the crates to look at the sea (1B), goes on to the mast (1C) and hangs his coil of rope on the mast's cleat (1D).
