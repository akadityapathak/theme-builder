#!/usr/bin/env python3
"""Validate WCAG 2.1 AA contrast ratios for theme-builder palettes.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REQUIRED_PAIRS = [
    ("text", "bg", 4.5),
    ("textMuted", "bg", 4.5),
    ("text", "surface", 4.5),
    ("textMuted", "surface", 4.5),
    ("text", "surfaceElevated", 4.5),
    ("primaryText", "primary", 4.5),
    ("secondaryText", "secondary", 4.5),
    ("accentText", "accent", 4.5),
    ("highlightText", "highlightBg", 4.5),
    ("border", "bg", 3.0),
    ("border", "surface", 3.0),
]


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    cleaned = value.strip().lstrip("#")
    if len(cleaned) != 6:
        raise ValueError(f"Expected 6-digit hex color, got {value!r}")
    return (
        int(cleaned[0:2], 16),
        int(cleaned[2:4], 16),
        int(cleaned[4:6], 16),
    )


def relative_luminance(value: str) -> float:
    def channel(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = hex_to_rgb(value)
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def validate_file(path: Path) -> int:
    data = json.loads(path.read_text(encoding="utf-8"))
    themes = data.get("themes", [])
    total = 0
    failures: list[str] = []

    for theme in themes:
        tid = theme["id"]
        for mode in ("light", "dark"):
            tokens = theme[mode]
            for fg_key, bg_key, minimum in REQUIRED_PAIRS:
                total += 1
                ratio = contrast_ratio(tokens[fg_key], tokens[bg_key])
                if ratio < minimum:
                    failures.append(
                        f"FAIL  {tid} [{mode}] {fg_key} ({tokens[fg_key]}) "
                        f"on {bg_key} ({tokens[bg_key]}): {ratio:.2f}:1 < {minimum:.1f}:1"
                    )

    if failures:
        print("\n".join(failures))
        print(f"\n{len(failures)}/{total} checks failed.")
        return 1

    print(f"PASS: {total}/{total} WCAG 2.1 AA contrast checks passed across {len(themes)} themes.")
    return 0


def main() -> int:
    default_path = Path(__file__).resolve().parent.parent / "references" / "palettes.json"
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else default_path
    return validate_file(target)


if __name__ == "__main__":
    raise SystemExit(main())
