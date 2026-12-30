---
tags: [field-layout, specdb, tires, decoded]
aliases: [FRONTTIRE, REARTIRE, Tire Rows]
status: decoded
---

# FRONTTIRE / REARTIRE

Relational tire rows — they **reference** shared size/compound/force-volume records rather than storing curves independently.

- **PSP:** FRONTTIRE 8,815 rows × 59 B; REARTIRE 8,815 × 57 B
- **GT5:** FRONTTIRE 34,042 × 61 B; REARTIRE 34,042 × 59 B

## Validated layout: 7× 8-byte typed references

```
TIRESIZE → 3× TIRECOMPOUND → 3× TIREFORCEVOL → trailing bytes
```

| Game | Table IDs (size/compound/forcevol) | Word ordering | Endianness |
|---|---|---|---|
| PSP | 31 / 32 / 33 | `[row_id, table_id]` | Little-endian |
| GT5 | 34 / 35 / 36 | `[table_id, row_id]` | Big-endian |

## Validation results

- Every PSP reference matches its target table + row ID (100%)
- GT5 compound + force-volume references all match
- **Exception:** 72 GT5 generic rows per axle use all-`0xFF` tire-size reference = **sentinel** (`0xFFFFFFFF`), not corruption

## Example — PSP `ft_cappuccino_95_100`

- Size: `sz005`
- Compounds: `gthd_trial_n1`, `gt5_psp_dirt`, `gthd_trial_n1`
- Force volumes: `n`, `n`, `w`

## Open questions

- Meaning of the 3 compound + 3 force-volume slots per row (surface states? wear levels?)
- Trailing bytes after the 7 references (samples requested — see [[Data Needed]])

Related: [[TIRECOMPOUND]], [[TIREFORCEVOL]], [[Data Needed]] (TIRESIZE)
