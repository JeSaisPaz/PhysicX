---
tags: [moc, physix]
aliases: [PhysicX Home, MOC]
status: active
---

# PhysicX

A **GTTS script mod** for **GT Beyond** (Gran Turismo PSP PC port) that replaces/improves vehicle physics toward GT5/6/Sport-era feel. Must be releasable on the **GT Beyond Workshop**.

**License:** MIT-NC (MIT Non-Commercial) — see `LICENSE` at repo root. Commercial use requires prior written permission from JeSaisPaz.

- **Target car:** Mazda MX-5
- **Target track:** Tsukuba
- **Scope:** full physics, phased — **tire model first**
- **Test loop:** user (JeSaisPaz) drives, gives written feedback

## Feel targets

- Progressive breakaway (no grip cliff past peak)
- Strong, readable weight transfer
- Refined limit behavior (no snap-back on countersteer)
- Proper load sensitivity
- Less aggressive combined slip

## Hard constraints

- **No commits** to `JeSaisPaz/GT-Beyond` or `JeSaisPaz/GT-PSP-Decomp` — issues only
- Mod must be **GTTS script** (Workshop) — Alkaline is research/extraction only, NOT the distribution path
- **Blocked** on [[Open Issues]] #8–#14 until resolved — prep work (docs, decoding, tooling, API design) is allowed; mod code calling not-yet-existing API functions is not

## Map of content

### Field layouts (SpecDB decodes)
- [[TIRECOMPOUND]] — tire grip/curve rows #decoded
- [[TIREFORCEVOL]] — wet/dry force volume percentages #decoded
- [[CHASSIS]] — dimensions, mass, aero #decoded
- [[SUSPENSION]] — springs, dampers, ARB, final drive #decoded
- [[FRONTTIRE-REARTIRE]] — relational tire rows (7 typed references) #decoded
- [[Data Needed]] — raw rows still required from local session #pending

### Tools
- [[Curve Tooling]] — PSP vs GT5 curve-byte comparator (SVG overlays + numeric diffs)

### Decomp reference
- [[Data Flow]] — SpecDB → R3CarSpec → R3TyreSlot → runtime
- [[GTTS API]] — current native mod API and its limits

### Research
- [[Community Research]] — GT5/6/Sport physics knowledge
- [[Rejected Approaches]] — what won't work and why

### Planning
- [[Open Issues]] — blockers #8–#14 on GT-PSP-Decomp
- [[API Proposal]] — DRAFT GTTS API extension (do not implement yet)
- [[Tire Model Design]] — DRAFT Phase 2 feel targets mapped to curve levers
- [[Roadmap]] — phases from prep to Workshop release

## Status

- [x] SpecDB extraction (PSP + GT5, via Alkaline, ISOs untouched)
- [x] Decode TIRECOMPOUND, TIREFORCEVOL, CHASSIS, SUSPENSION, FRONTTIRE/REARTIRE structure
- [x] Decomp data flow traced
- [ ] Remaining raw data ([[Data Needed]])
- [ ] Curve visualization tooling (PSP vs GT5)
- [ ] Issues #8–#14 resolved
- [ ] Tire model v1 implemented
