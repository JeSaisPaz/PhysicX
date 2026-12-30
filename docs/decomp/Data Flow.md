---
tags: [decomp, reference]
status: traced
---

# Data Flow — SpecDB → Runtime Physics

Traced through `JeSaisPaz/GT-PSP-Decomp` (read-only analysis).

## Pipeline

```
SpecDB tables (GT.VOL)
  → setup record
  → fn_str_d_ddddd_0013e6c4  (builds R3CarSpec)
  → p2r5_p2r5_b04_00_0013dd74  (converts raw byte curve points → float curves in R3TyreSlot)
  → leaf_00147310_update_car_dynamics  (reads curves at runtime)
```

## Key files

| File | Role |
|---|---|
| `rewrite/r3_rows/leaf_00147310_update_car_dynamics.c` | Physics tick (EBOOT 0x00147310) |
| `rewrite/r3_rows/leaf_001427ac_curve_interp.c` | Curve interpolation — **piecewise-linear** |
| `rewrite/r3_rows/leaf_00157fc4_update_load.c` | Load/weight transfer update |
| `rewrite/r3_leaves/r3_leaves.h` | Struct definitions |
| `rewrite/stubs_real/fn_str_d_ddddd_0013e6c4.c` | Spec builder (SpecDB → R3CarSpec) |
| `rewrite/p2r5_b04_00/p2r5_p2r5_b04_00_0013dd74.c` | Tyre curve builder (bytes → floats) |

## Structs (r3_leaves.h)

| Struct | Size | Line |
|---|---|---|
| R3TyreSlot | 0x268 | 118 |
| R3CarSpec | 0x14A0 | 154 |
| R3WheelState | 0x118 | 432 |
| R3CarPhysics | — | 554 |

## R3TyreSlot curve offsets

| Offset | Curve |
|---|---|
| +0x6c | Slip angle |
| +0xbc | Force scale |
| +0xf8 | Drive force |
| +0x1ac | Friction limit |
| +0x224 | Brake torque |

## Friction clamp

**Friction circle** (not ellipse):
```
limit = grip * value_68
total = sqrt(long² + lat²)
if total > limit: scale both down
```

This is why combined slip feels overly aggressive — relevant to [[Roadmap]] feel targets.

Related: [[GTTS API]], [[TIRECOMPOUND]], [[SUSPENSION]]
