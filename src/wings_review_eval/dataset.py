"""Loads and validates the dataset. Each error's line is computed from its excerpt."""

from pathlib import Path

import yaml

MAX_CHARS = 1000


def _lines_with(text: str, s: str) -> list[int]:
    return [i for i, line in enumerate(text.split("\n"), 1) if s in line]


def load(path: str | Path) -> list[dict]:
    items = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    problems, ids = [], set()

    for t in items:
        tid, text = t["id"], t["text"]
        if tid in ids:
            problems.append(f"{tid}: duplicate id")
        ids.add(tid)
        if len(text) > MAX_CHARS:
            problems.append(f"{tid}: {len(text)} characters (max {MAX_CHARS})")

        t.setdefault("errors", [])
        for e in t["errors"]:
            c = e.pop("correction")
            e["corrections"] = c if isinstance(c, list) else [c]
            hits = _lines_with(text, e["original"])
            if "line" in e:
                if e["line"] not in hits:
                    problems.append(f"{tid}: '{e['original']}' is not on line {e['line']}")
            elif text.count(e["original"]) != 1:
                problems.append(f"{tid}: '{e['original']}' occurs {text.count(e['original'])}x, set 'line'")
            else:
                e["line"] = hits[0]

        traps = []
        for s in t.get("traps", []):
            lines = _lines_with(text, s)
            if not lines:
                problems.append(f"{tid}: trap '{s}' not found")
            traps.append({"original": s, "lines": lines})
        t["traps"] = traps

    if problems:
        raise ValueError("Invalid dataset:\n" + "\n".join(problems))
    return items
