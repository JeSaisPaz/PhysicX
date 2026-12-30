---
tags: [field-layout, specdb, tires, decoded]
aliases: [Tyre Compound]
status: decoded
---

# TIRECOMPOUND

Tire compound rows: grip multiplier + slip→force curve data. Raw bytes; physical units **not yet verified** — do not edit as decoded physics curves yet.

- **PSP:** 39 rows × 123 bytes (prefix `specdb/GT_PSP_JP2817`, table ID 32)
- **GT5:** 77 rows × 125 bytes (prefix `specdb/GT5_JP3009`, table ID 35)
- Referenced from [[FRONTTIRE-REARTIRE]] rows (3 compound refs per axle row)

## Layout

| Offset | Meaning |
|---|---|
| 0–1 | Grip ID; **byte 1 = grip multiplier** (gt4_ec `01 64` = 100 … f1 `14 c8` = 200) |
| 3–10 | Common header `32 64 cc c8 c4 bf b7 5a` (all rows) |
| 11+ | Curve points as bytes; single `ff` separator bytes at offsets 18, 32, 44, 56, 68, 80 — curve segments lie between them (the byte after a separator is data, often `00` or `c8`) |

## Curve encoding (hypothesis, matches decomp curve builder)

- **Y = byte / 200.0** (200 = 1.0)
- **X = byte / 255.0**
- Piecewise-linear interpolation at runtime (see [[Data Flow]])

Notable: `gthd_trial_n1` grip byte — PSP `05 69` = 105 vs GT5 `02 64` = 100.

## GT5 vs PSP differences

- GT5 changed **post-peak falloff** (offsets 35–38: `47 83 ab ab` → `70 b8 c3 c3`) — softer decline past peak, matches "progressive breakaway" target
- GT5 appends **2 bytes** (`64 64` or `64 5f`) at end of row
- GT5 adds rain/dirt/snow tarmac variants (`gt5_rain_*`, `gt5_dirt_tarmac`, …)

## Example (PSP `gthd_trial_n1`, row 222)

```
0569003264ccc8c4bfb75a000b121f2c8095ff00acbdc5c8c8c8c700304b80ceff00004783abab000a121c28ff00629fbfc8c8000a121c28ffc8c8c8c0b34a000a121c28ff00629fbfc8c8000a121c28ffc8c8c8c0b34a0000020000304b8097cde6ffc8c878342400000000304b8097cde6ff0000000000000000
```

## Open questions

- Exact axis meaning of each curve segment (slip angle vs force? load vs grip?)
- Physical units of grip multiplier byte
- Meaning of GT5's appended 2 bytes

Related: [[TIREFORCEVOL]], [[FRONTTIRE-REARTIRE]], [[Data Flow]]
