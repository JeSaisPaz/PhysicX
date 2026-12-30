---
tags: [planning, tires, draft]
status: draft-blocked
---
# Tire Model Design — DRAFT

> Design only. Implementation is blocked by [[Open Issues]] #8/#9/#10/#13. Curve byte semantics are still unverified ([[TIRECOMPOUND]]).

## Feel targets → curve levers

| Feel target | Lever | Blocked by |
|---|---|---|
| Progressive breakaway | Soften post-peak slope of slip→force curve. GT5 reference: offsets 35–38 falloff `47 83 ab ab` → `70 b8 c3 c3` ([[TIRECOMPOUND]]) | #10 |
| Load sensitivity | Force-scale curve (R3TyreSlot +0xbc, [[Data Flow]]) reshaping; behavioral reference: AC EVO contact-patch load distribution ([[Community Research]]) | #10, #13 |
| Countersteer snap-back | Past-peak realigning behavior; needs telemetry to observe and tune | #9, #10 |
| Combined-slip aggression | Friction-circle clamp `sqrt(long² + lat²)` vs limit ([[Data Flow]]) — may require clamp logic change, not just data | #13 |
| Wet/dry progression | [[TIREFORCEVOL]] percentages (wet reduction 80→78→76→65) | #10 |

## Proposed Phase 2 workflow

1. Log stock MX-5 @ Tsukuba runs (telemetry per #9).
2. Reshape curves offline using [[Curve Tooling]] overlays (PSP vs GT5) as reference.
3. Apply via proposed `setTireCurve` ([[API Proposal]]), drive, compare logs.
4. Iterate one curve at a time so each change's effect stays attributable.

## Open questions

- Which TIRECOMPOUND segment is slip→force vs load→grip? Needs runtime correlation (#9) or deeper reading of `p2r5_p2r5_b04_00_0013dd74` ([[Data Flow]]).
- Is the friction-circle clamp data-driven or hardcoded? (#13)

Related: [[Roadmap]], [[API Proposal]], [[Curve Tooling]]
