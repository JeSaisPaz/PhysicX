---
tags: [tooling, tires]
status: active
---
# Curve Tooling

`tools/curve_compare.py` — dependency-free (Python stdlib only) PSP vs GT5 [[TIRECOMPOUND]] byte-curve comparator.

## Usage

```
python3 tools/curve_compare.py tools/data/tirecompound_samples.tsv --label gthd_trial_n1 --out n1.svg
```

- **Input TSV:** columns `game`, `row_id`, `label`, `raw_hex` (one row per line, lowercase hex).
- **Prints:** grip byte (offset 1), single-`ff` separator validation at offsets 18/32/44/56/68/80, and a per-offset numeric byte diff between games.
- **SVG output:** overlay plot of the 7 curve segments, raw bytes normalized to 0..1 (byte/255). **No physical units** — segment semantics are unverified (see [[TIRECOMPOUND]]).
- **Sample data:** `tools/data/tirecompound_samples.tsv` — `f1`, `gt4_ec`, `gthd_trial_n1` in both games; `gt5_rain_01` GT5-only.

## Full exports

Complete row sets live on the local machine at `C:\Users\Louis\sandbox\alkaline-new\outputs\` (`psp_queries/tirecompound.json`, `gt5_queries/tirecompound.json`). Convert rows to the TSV format above to analyze all 39 PSP / 77 GT5 rows.

## Verified against sample data

- `gthd_trial_n1`: grip byte 105 (PSP) vs 100 (GT5); post-peak falloff at offsets 35–38 changes `47 83 ab ab` → `70 b8 c3 c3` — matches the documented GT5 softening.
- `f1`, `gt4_ec`: identical curve bytes across games; GT5 appends `64 64`.

Related: [[TIRECOMPOUND]], [[Tire Model Design]], [[Data Needed]]
