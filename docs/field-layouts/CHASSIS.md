---
tags: [field-layout, specdb, chassis, decoded]
status: decoded
---

# CHASSIS

Chassis dimensions, mass, weight distribution, aero.

- **PSP:** 29 bytes/row, **little-endian u16**
- **GT5:** 68 bytes/row, **big-endian** — same first 18 bytes + track widths + new aero bytes (GT5 dropped the WING table; aero moved into CHASSIS)

## PSP layout (29 bytes, LE u16)

| Offset | Meaning | MX-5 value |
|---|---|---|
| 0–1 | Length (mm) | 3955 |
| 2–3 | Height (mm) | 1235 |
| 4–5 | Wheelbase (mm) | 2265 |
| 6–7 | Mass (kg) | 1070 |
| 8–13 | Display duplicates of above | — |
| 14–15 | performanceF ÷ 1000 | — |
| 16–17 | performanceR ÷ 1000 | — |
| 20 | Weight distribution %F | 50 |
| 21 | Yaw | — |
| 22 | CoG height | — |
| 28 | Constant 100 | 100 |

**Verified against real MX-5 specs** (3955/1235/2265/1070/50%) — layout confirmed.

## GT5 additions (68 bytes, BE)

- Bytes 18–25: **track widths** (front/rear)
- Bytes 26+: **aero** (downforce etc. — formerly WING table in PSP)

## Sample rows

### PSP (29 B)
```text
1918	ch_mx5_18i_eu_00_a	730fd304d9082e04730fd3042e04ca03ca03000032165f00016c010164
2195	ch_sl65_amg_04_a	b7110f05000aec07b7110f05ec07de031a040000372a64000069010164
2191	ch_elise_111r_04_a	c90e5d04fc085c03c90e5d045c031a043804000028125000006c020264
1645	ch_pescarolo_c60_lmp1_04_a	2012fc03e60a84032012fc030000060424040001311346000064000064
```

### GT5 (68 B)
```text
1918	ch_mx5_18i_eu_00_a	0f7304d308d9042e0f7304d3042e03ca03ca058705a006900690000000000000000032165f00016c01016400230000000000000000141400000000000000000000000000
1645	ch_pescarolo_c60_lmp1_04_a	122003fc0ae60384122003fc0000040604240677064a07cc07cc000000000000000131134600006400006400211e3c373255500000050500000000000000000000000000
```

Related: [[SUSPENSION]], [[Data Needed]] (WING rows still needed for PSP aero decode)
