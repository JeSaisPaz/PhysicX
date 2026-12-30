---
tags: [research, rejected]
status: final
---

# Rejected Approaches

Documented so we don't re-litigate them.

## 1. Porting GT5/6/Sport physics code

**No readable decompilation exists.**
- GT6PP: archived as failed
- RyGT (GT Sport/GT7): runs the original x86-64 binary — relinks ELF→PE, **zero readable code**
- GT5 Recomp: machine-translated C++, unreadable

## 2. AC EVO tyre node system (as implementation)

Great concept ([[Community Research]]), but requires **full physics code replacement + new data structures**. Not achievable via data patching or API parameter exposure. Use as behavioral target only.

## 3. Alkaline as the mod distribution path

Explicitly rejected — mod must be **GTTS script** for GT Beyond Workshop release. Alkaline remains useful for **research/extraction only** (SpecDB reads from ISO, verified read-only).

## 4. Committing to GT-Beyond / GT-PSP-Decomp

Strict constraint from project owner: **issues only, no commits**. All PhysicX work lives in this repo.

Related: [[Community Research]], [[Open Issues]]
