---
tags: [field-layout, specdb, suspension, decoded]
status: decoded
---

# SUSPENSION

Spring/damper/ARB/final-drive rows. **147 bytes, same layout both games** (PSP little-endian, GT5 big-endian for multi-byte values).

- PSP: 837 rows; GT5: 3,580 rows

## Section 1 — Base rates (offsets 0–11, 6× u16)

| Offset | Meaning | PSP MX-5/S2000 | PSP Pescarolo | GT5 MX-5/S2000 | GT5 Pescarolo |
|---|---|---|---|---|---|
| 0–1 | Front spring | 110 | 50 | 130 | 40 |
| 2–3 | Front damper bump | 140 | 60 | 130 | 60 |
| 4–5 | Front damper rebound | 130 | 50 | 130 | 50 |
| 6–7 | Rear spring | 110 | 65 | 130 | 40 |
| 8–9 | Rear damper bump | 140 | 85 | 130 | 60 |
| 10–11 | Rear damper rebound | 130 | 80 | 130 | 80 |

> **Key finding:** GT5 normalized all road-car base rates to **130**. PSP varied (110/140/130). Race cars keep distinct values in both games.

## Section 2 — Reserved (offsets 12–27)

All zeros across all cars.

## Section 3 — Configuration (offsets 28–35)

| Offset | MX-5 PSP | Pescarolo PSP | MX-5 GT5 | Pescarolo GT5 | Likely meaning |
|---|---|---|---|---|---|
| 28 | 50 | 3 | 0 | 4 | Front ARB level |
| 31 | 50 | 80 | 0 | 100 | Rear ARB level |
| 32–35 | 0 | varies | 0 | varies | Reserved |

## Section 4 — Common curve template (offsets 36–55)

Identical across **all rows, both games**:

```
36–43: 80 a2 ff a0 c8 c7 a4 00
44–51: 80 a2 ff a0 c8 c7 a4 XX   (XX: 00 road / ce PSP race / 9c GT5 race)
52–55: varies by car/game
```

Shared damper-curve template all suspensions start from. Decoded with [[TIRECOMPOUND]] scaling (X=/255, Y=/200): `80`→0.502, `a2`→0.635, `ff`→1.0, `c8`→1.0.

## Section 5 — Car-specific damper curves (offsets 56–69)

| Offset | MX-5 PSP | S2000 PSP | Pescarolo PSP | Meaning |
|---|---|---|---|---|
| 56–59 | `14 1b 1b 28` | same | `14 0a 11 0f` | Damper velocity thresholds |
| 60–63 | `28 73 73 00` | `28 7d 7d 00` | `19 69 69 00` | Bump force at v1/v2 |
| 64–67 | `19 37 1c 11` | `1d 3d 20 1a` | `6c 84 78 7a` | Rebound force at v1/v2 |
| 68–69 | `26 13` | `39 1d` | `95 87` | High-speed bump |

## Section 6 — Shared constants (offsets 70–83)

Identical all cars: `4b 4b 24/30/54 1c/25/41 32 32 1e 1e 46 46 1e 1e 46 46` — i.e. 75, 75, 50, 50, 30, 30, 70, 70, 30, 30, 70, 70. Global damper curve shape parameters.

## Section 7 — Damper curve definitions (offsets 84–125)

Triplet pattern `(X, Y, flag)`. Flag = **`01` road cars / `08` race** (Pescarolo) — likely points-per-segment or damper type.

## Section 8 — Final drive / diff (offsets 126–145)

| Car | Bytes (decimal) | Likely meaning |
|---|---|---|
| MX-5 | 166, 166, 1, 108, 108, 1, 1, 83, 83, 1 | Final drive, LSD settings |
| S2000 | 180, 180, 1, 136, 136, 1, 1, 106, 106, 1 | Stiffer LSD |
| Pescarolo | 152, 152, 7, 80, 250, 6, 7, 60, 200, 6 | Race diff |

Offset 144: constant 100 (1.0× global multiplier).

## Sample rows

### PSP — MX-5 (row 4223)
```
6e008c0082006e008c0082000000000000000000000000000000000000320000320000000080a2ffa0c8c7a40080a2ffa0c8c7a4ce3200ce32141b1b282873730019371c1126134b4b241c32321e1e46461e1e46460a222c014260010a3648016896010a1e2a013859010a323f01648901a6a6016c6c010153530100000000000000000000000000000000000000000000640000
```

### GT5 — MX-5 (row 4223)
```
00820082008200820082008200000000000000000000000000000000000000000000000080a2ffa0c8c7a40080a2ffa0c8c7a4000000141414141428287373001c1c1c1313134b4b241c32321e1e46461e1e46460122220142420101363601686801011e1e0138380101323201646401a6a6016c6c010153530100000000000000000000000000000000000000000000640000
```

Related: [[CHASSIS]], [[Data Flow]], [[Open Issues]] #11 (suspension params not exposed to GTTS)
