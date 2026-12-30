---
tags: [pending, extraction]
status: pending
---

# Data Needed

Raw rows still required from the local Windows session (`C:\Users\Louis\sandbox\alkaline-new\outputs\`). Paste as TSV (`row_id`, `label`, `raw_hex`) like previous tables. Small subsets are fine.

## Requested

| Table | Game | What | Why |
|---|---|---|---|
| TIRESIZE | Both | 10 rows each (4 B each) | Complete [[FRONTTIRE-REARTIRE]] reference decode |
| LSD | Both | Row byte length + 5 rows each | Diff tuning, [[Open Issues]] #12 |
| BRAKE | Both | Length + 5 rows each | Brake torque curve (+0x224, [[Data Flow]]) |
| WING | PSP only | Length + 5 rows | PSP aero (GT5 moved it into [[CHASSIS]]) |
| DRIVETRAIN | Both | 3 rows each | Driveline losses, 4WD torque split |
| STEER | Both | 3 rows each | Steering geometry/rack |
| FRONTTIRE | Both | 3–5 sample rows each | Decode trailing bytes after the 7 references |

## Already received ✓

- TIRECOMPOUND (full, both games) → [[TIRECOMPOUND]]
- TIREFORCEVOL (full, both games) → [[TIREFORCEVOL]]
- CHASSIS samples (MX-5, SL65, Elise, Pescarolo) → [[CHASSIS]]
- SUSPENSION samples (S2000, Pescarolo, MX-5) → [[SUSPENSION]]
- Full table name lists (PSP 54, GT5 63)

Related: [[PhysicX]] (home), [[Roadmap]] Phase 0
