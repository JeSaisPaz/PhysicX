---
tags: [planning, roadmap]
status: active
---

# Roadmap

## Phase 0 — Research & prep (current)

- [x] SpecDB extraction PSP + GT5 (Alkaline, read-only)
- [x] Decode [[TIRECOMPOUND]], [[TIREFORCEVOL]], [[CHASSIS]], [[SUSPENSION]], [[FRONTTIRE-REARTIRE]]
- [x] Decomp [[Data Flow]] traced
- [x] Blocker issues filed ([[Open Issues]])
- [ ] Remaining raw data ([[Data Needed]])
- [x] Curve visualization tooling ([[Curve Tooling]] — PSP vs GT5 SVG overlays + numeric diffs)
- [ ] Finalize [[API Proposal]] draft

## Phase 1 — Unblock

Owner resolves [[Open Issues]] #8–#14 → re-assess [[GTTS API]] → finalize API design.

## Phase 2 — Tire model v1 (MX-5 @ Tsukuba)

Design draft: [[Tire Model Design]]

Goal: progressive breakaway, load sensitivity, refined limit behavior.

- Reshape slip→force curves using GT5 post-peak falloff as reference ([[TIRECOMPOUND]] offsets 35–38 diff)
- Soften combined-slip penalty (friction circle clamp, [[Data Flow]])
- Address snap-back on countersteer
- Test loop: user drives, written feedback, iterate

## Phase 3 — Suspension & diff

- Weight transfer tuning via [[SUSPENSION]] base rates + damper curves
- GT6-style frequency-based damping as behavioral target ([[Community Research]])
- LSD tuning for power-oversteer progression ([[Open Issues]] #12)

## Phase 4 — Validation & release

- Full-car validation across weight classes (MX-5 vs SL65 vs Pescarolo reference points)
- Package as GTTS script mod → GT Beyond Workshop

Related: [[PhysicX]] (home), [[Open Issues]], [[API Proposal]]
