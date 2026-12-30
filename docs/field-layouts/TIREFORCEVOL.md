---
tags: [field-layout, specdb, tires, decoded]
aliases: [Tyre Force Volume]
status: decoded
---

# TIREFORCEVOL

Force-volume rows: percentage-based wet/dry grip scaling per surface condition.

- **PSP:** 5 rows × 18 bytes (table ID 33)
- **GT5:** 6 rows × 18 bytes (table ID 36) — adds `d` row
- Referenced from [[FRONTTIRE-REARTIRE]] (3 force-volume refs per axle row)

## Rows

| Row | Label | PSP | GT5 |
|---|---|---|---|
| 6 | `n` (normal/dry) | ✓ | ✓ |
| 7 | `wn1` (wet 1) | ✓ | ✓ |
| 8 | `wn2` (wet 2) | ✓ | ✓ |
| 9 | `wn3` (wet 3) | ✓ | ✓ |
| 10 | `w` (wet/max) | ✓ | ✓ |
| 11 | `d` (dirt?) | — | ✓ |

## Encoding

- Bytes are **percentages 0–100**
- Wet grip reduction at **byte positions 10–12**: `n`=80 → `wn1`=78 → `wn2`=76 → `w`=65

## Raw rows (PSP)

```text
row_id	label	raw_hex
6	n	645a414150505064646e5050506464646464
7	wn1	645a505050505064646e5050506464646464
8	wn2	645a505050505064646e4e4e4e6464646464
9	wn3	645a505050505064646e4c4c4c6464646464
10	w	645a505050505064646e4141416464646464
```

## Raw rows (GT5)

```text
row_id	label	raw_hex
6	n	645a284150502864646e5050506464646464
7	wn1	645a505050505064646e5050506464646464
8	wn2	645a505050505064646e4e4e4e6464646464
9	wn3	645a505050505064646e4c4c4c6464646464
10	w	645a505050503264646e4141416464646464
11	d	645a504150502864646e5050506464646464
```

Related: [[TIRECOMPOUND]], [[FRONTTIRE-REARTIRE]]
