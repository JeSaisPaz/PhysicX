---
tags: [research, community]
status: complete
---

# Community Research — GT5/6/Sport Physics

Sources: Nenkai GT Modding Hub SpecDB docs, GTPlanet threads (incl. OdeFinn's parameter-name dump), BoxThisLap AC EVO coverage, RyGT/GT6PP/GT5-recomp READMEs.

## Tire model

- GT tires are **lookup tables, not Pacejka** — matches what we found in [[TIRECOMPOUND]]
- GT Sport shares the **GT6 tire base model**
- GT6 update 1.09 fixed camber behavior

## Physics rate

- GT5 physics ~**60 Hz** (community estimate; PSP tick rate undocumented — see [[Open Issues]] #14)

## Suspension

- GT6 added **KW 7-post frequency-based suspension** + **Yokohama tire data**
- Frequency-based damping is a behavioral target for [[Roadmap]] Phase 3

## AC EVO tyre nodes (behavioral reference only)

BoxThisLap's AC EVO 0.9 coverage: contact-patch divided into **nodes**, each with own load/temp/state; load distribution across patch drives feel.

- Excellent concept for **progressive breakaway + load sensitivity** targets
- NOT portable as code — requires full physics replacement (see [[Rejected Approaches]])
- Use only as **behavioral target** when reshaping [[TIRECOMPOUND]] curves

Related: [[Rejected Approaches]], [[Roadmap]]
