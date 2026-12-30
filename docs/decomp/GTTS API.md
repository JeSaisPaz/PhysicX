---
tags: [decomp, gtts, api]
status: current-state
---

# GTTS API — Current State

Native mod API in GT-PSP-Decomp: `runtime/mod/api/race_physics.cpp` + `host_physics.cpp`.

## How it works

Memory-patches via `GT_RACE_WORLD` hook. No structured physics API — raw offset writes.

## Exposed parameters (5 global multipliers only)

| Parameter | Spec offset | Notes |
|---|---|---|
| Grip | 0x1350 / 0x1354 | Global scalar only — no per-curve access |
| Power | 0x24c | Plus torque curve at 0x1dc (24 points) |
| Downforce | 0x1404 / 0x1408 / 0x141c | — |

## Limitations (→ [[Open Issues]])

- **No tire curve access** — curves are hardcoded lookups (#10)
- **No telemetry API** — cannot read wheel state at runtime (#9)
- **No suspension parameter exposure** (#11)
- **No LSD/diff parameter exposure** (#12)
- **Raw hook capabilities unclear** (#13)
- **Physics tick rate undocumented** (#14) — community says GT5 ~60 Hz

## Implication for PhysicX

Current API can only scale global grip/power/downforce. A real tire model ([[Roadmap]] Phase 2) needs the extensions drafted in [[API Proposal]] — **blocked until #8–#14 are resolved**.

Related: [[Data Flow]], [[API Proposal]], [[Open Issues]]
