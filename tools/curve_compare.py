#!/usr/bin/env python3
"""SpecDB TIRECOMPOUND curve-byte comparator (PSP vs GT5).

Reads TSV rows (game, row_id, label, raw_hex), splits each row into the
seven curve segments documented in docs/field-layouts/TIRECOMPOUND.md,
prints a numeric diff between games, and optionally writes an SVG overlay.

Byte semantics are UNVERIFIED: values are raw bytes normalized to 0..1
(byte / 255). No physical units are assigned. See docs/Curve Tooling.md.
"""

import argparse
import csv
import html
import sys
from pathlib import Path

SEPARATOR_OFFSETS = (18, 32, 44, 56, 68, 80)
SEGMENTS = ((11, 17), (19, 31), (33, 43), (45, 55), (57, 67), (69, 79), (81, None))
COLORS = ("#1f77b4", "#d62728", "#2ca02c")


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return [
            {
                "game": rec["game"],
                "row_id": rec["row_id"],
                "label": rec["label"],
                "data": bytes.fromhex(rec["raw_hex"]),
            }
            for rec in csv.DictReader(fh, delimiter="\t")
        ]


def split_segments(data):
    result = []
    for start, end in SEGMENTS:
        stop = len(data) if end is None else end + 1
        result.append((start, data[start:stop]))
    return result


def check_separators(data):
    return [o for o in SEPARATOR_OFFSETS if data[o] != 0xFF]


def print_diff(a, b):
    print(f"\nbyte diff: {a['game']} vs {b['game']} (label {a['label']})")
    n = min(len(a["data"]), len(b["data"]))
    diffs = [o for o in range(n) if a["data"][o] != b["data"][o]]
    if not diffs:
        print("  identical for shared length")
    for o in diffs:
        print(f"  offset {o:3d}: {a['game']}=0x{a['data'][o]:02x} {b['game']}=0x{b['data'][o]:02x}")
    if len(a["data"]) != len(b["data"]):
        print(f"  length: {a['game']}={len(a['data'])} {b['game']}={len(b['data'])}")


def write_svg(rows, out):
    width, margin, panel_h, gap, top0 = 960, 70, 110, 30, 80
    segs = [split_segments(r["data"]) for r in rows]
    height = top0 + len(SEGMENTS) * (panel_h + gap) + 20
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'font-family="monospace" font-size="12">',
        f'<rect width="{width}" height="{height}" fill="white"/>',
    ]
    title = rows[0]["label"] + " - " + ", ".join(
        f"{r['game']} row {r['row_id']} grip={r['data'][1]}" for r in rows
    )
    parts.append(f'<text x="{margin}" y="30" font-size="16">{html.escape(title)}</text>')
    lx = margin
    for i, r in enumerate(rows):
        color = COLORS[i % len(COLORS)]
        parts.append(f'<rect x="{lx}" y="46" width="12" height="12" fill="{color}"/>')
        parts.append(f'<text x="{lx + 18}" y="57">{html.escape(r["game"])}</text>')
        lx += 140
    for i in range(len(SEGMENTS)):
        top = top0 + i * (panel_h + gap)
        start = segs[0][i][0]
        seg_max = max(len(group[i][1]) for group in segs)
        scale = (width - 2 * margin) / max(1, seg_max)
        parts.append(f'<text x="8" y="{top + 15}">seg{i + 1} @{start}</text>')
        parts.append(
            f'<rect x="{margin}" y="{top}" width="{width - 2 * margin}" '
            f'height="{panel_h}" fill="none" stroke="#cccccc"/>'
        )
        for j, group in enumerate(segs):
            color = COLORS[j % len(COLORS)]
            _, data = group[i]
            pts = " ".join(
                f"{margin + k * scale:.1f},{top + panel_h - 5 - (b / 255) * (panel_h - 10):.1f}"
                for k, b in enumerate(data)
            )
            parts.append(
                f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"/>'
            )
    parts.append("</svg>")
    Path(out).write_text("\n".join(parts) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("tsv", help="TSV file with columns: game, row_id, label, raw_hex")
    parser.add_argument("--label", required=True, help="tire compound label to compare")
    parser.add_argument("--out", help="write SVG overlay plot to this path")
    args = parser.parse_args()

    rows = [r for r in load_rows(args.tsv) if r["label"] == args.label]
    if not rows:
        sys.exit(f"label {args.label!r} not found in {args.tsv}")
    for r in rows:
        bad = check_separators(r["data"])
        status = "OK" if not bad else f"MISMATCH at {bad}"
        print(
            f"{r['game']} row {r['row_id']}: {len(r['data'])} bytes, "
            f"grip byte={r['data'][1]}, separators {status}"
        )
    if len(rows) >= 2:
        print_diff(rows[0], rows[1])
    else:
        print("only one game has this label; no diff")
    if args.out:
        write_svg(rows, args.out)
        print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
