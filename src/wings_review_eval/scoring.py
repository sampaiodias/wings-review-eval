"""Matches predictions against the answer key and computes metrics."""

import re
import statistics
from collections import Counter

STRIP = " .,;:!?\"'“”‘’()"


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.lower()).strip(STRIP)


def spans(line: str, s: str) -> list[tuple[int, int]]:
    """Every occurrence of s in the line (case-insensitive)."""
    if not s:
        return []
    return [(m.start(), m.end()) for m in re.finditer(re.escape(s.lower()), line.lower())]


def overlapping_pair(line: str, a: str, b: str):
    return next(((sa, sb) for sa in spans(line, a) for sb in spans(line, b)
                 if sa[0] < sb[1] and sb[0] < sa[1]), None)


def overlaps(a: str, b: str, line: str | None = None) -> bool:
    # When both excerpts are in the line, compare positions (handles partial overlap and punctuation-only excerpts)
    if line is not None and spans(line, a) and spans(line, b):
        return overlapping_pair(line, a, b) is not None
    a, b = norm(a), norm(b)
    return bool(a and b) and (a in b or b in a)


def near(pred_line, line: int) -> bool:
    return pred_line is None or abs(pred_line - line) <= 1


def correction_ok(p: dict, e: dict, line: str) -> bool:
    # Apply both corrections to the line and compare the results
    if pair := overlapping_pair(line, p["original"], e["original"]):
        sp, se = pair
        light = lambda s: re.sub(r"\s+", " ", s.lower()).strip()
        got = light(line[:sp[0]] + p["correction"] + line[sp[1]:])
        return any(got == light(line[:se[0]] + c + line[se[1]:]) for c in e["corrections"])
    po, pc, eo = norm(p["original"]), norm(p["correction"]), norm(e["original"])
    for c in map(norm, e["corrections"]):
        if eo in po and po.replace(eo, c, 1) == pc:
            return True
        if po in eo and eo.replace(po, pc, 1) == c:
            return True
    return False


def real_line(lines: list[str], p: dict):
    """If the model's excerpt occurs exactly once in the text, use its real line instead of the reported one."""
    hits = [(n, len(spans(l, p["original"]))) for n, l in enumerate(lines, 1) if spans(l, p["original"])]
    return hits[0][0] if len(hits) == 1 and hits[0][1] == 1 else p["line"]


def score_text(item: dict, preds: list[dict]) -> dict:
    lines = item["text"].split("\n")
    line_of = lambda e: lines[e["line"] - 1]
    preds = [dict(p, line=real_line(lines, p)) for p in preds]
    errors, matched, left = item["errors"], {}, list(preds)
    # 1st pass: same line; 2nd pass: ±1 line tolerance
    for same_line in (True, False):
        for p in list(left):
            i = next((i for i, e in enumerate(errors)
                      if i not in matched and overlaps(p["original"], e["original"], line_of(e))
                      and (p["line"] == e["line"] if same_line else near(p["line"], e["line"]))), None)
            if i is not None:
                matched[i] = p
                left.remove(p)

    def trap_of(p):
        return next((t["original"] for t in item["traps"]
                     if overlaps(p["original"], t["original"]) and any(near(p["line"], l) for l in t["lines"])), None)

    return {
        "tp": [(errors[i], p, correction_ok(p, errors[i], line_of(errors[i]))) for i, p in sorted(matched.items())],
        "fn": [e for i, e in enumerate(errors) if i not in matched],
        "fp": [p for p in left if not trap_of(p)],
        "trap_hits": [(p, trap_of(p)) for p in left if trap_of(p)],
    }


def percentile(xs: list[float], q: float) -> float:
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))] if xs else 0.0


def summarize(items: list[dict], results: list[dict], scores: list[dict]) -> dict:
    """Metrics for a single run."""
    tp = sum(len(s["tp"]) for s in scores)
    fn = sum(len(s["fn"]) for s in scores)
    fp = sum(len(s["fp"]) for s in scores)
    trap_preds = sum(len(s["trap_hits"]) for s in scores)
    clean = [s for i, s in zip(items, scores) if not i["errors"]]

    precision = tp / (tp + fp + trap_preds) if tp + fp + trap_preds else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    by_type_hit = Counter(e["type"] for s in scores for e, _, _ in s["tp"])
    return {
        "tp": tp, "fn": fn, "fp": fp, "trap_preds": trap_preds,
        "traps_hit": sum(len({t for _, t in s["trap_hits"]}) for s in scores),
        "precision": precision, "recall": recall,
        "f1": 2 * precision * recall / (precision + recall) if precision + recall else 0.0,
        "correction_acc": sum(ok for s in scores for *_, ok in s["tp"]) / tp if tp else 0.0,
        "type_acc": sum(e["type"] == p["type"] for s in scores for e, p, _ in s["tp"]) / tp if tp else 0.0,
        "clean_ok": sum(not s["fp"] and not s["trap_hits"] for s in clean),
        "failures": sum(r["error"] is not None for r in results),
        "retries": sum(r.get("attempts", 1) - 1 for r in results),
        "cost": sum(r["usage"].get("cost") or 0 for r in results),
        "prompt_tokens": sum(r["usage"].get("prompt_tokens") or 0 for r in results),
        "completion_tokens": sum(r["usage"].get("completion_tokens") or 0 for r in results),
        "recall_by_type": dict(by_type_hit),
    }


def aggregate(items: list[dict], runs: list[dict], all_results: list[dict], wall_time: float) -> dict:
    """Combines the per-run metrics: mean/std/values for rates, totals for cost and time."""
    def stat(k):
        vals = [r[k] for r in runs]
        return {"mean": statistics.mean(vals), "std": statistics.pstdev(vals), "values": vals}

    latencies = [r.get("latency", 0) for r in all_results]
    type_total = Counter(e["type"] for i in items for e in i["errors"])
    return {
        "runs": len(runs),
        "texts": len(items),
        "expected": sum(len(i["errors"]) for i in items),
        "traps_total": sum(len(i["traps"]) for i in items),
        "clean_total": sum(not i["errors"] for i in items),
        **{k: stat(k) for k in ["f1", "precision", "recall", "correction_acc", "type_acc",
                                "tp", "fn", "fp", "trap_preds", "traps_hit", "clean_ok"]},
        **{k: sum(r[k] for r in runs) for k in ["failures", "retries", "cost", "prompt_tokens", "completion_tokens"]},
        "wall_time": wall_time,
        "avg_latency": statistics.mean(latencies) if latencies else 0.0,
        "p50_latency": percentile(latencies, 0.5),
        "p95_latency": percentile(latencies, 0.95),
        "recall_by_type": {t: (statistics.mean(r["recall_by_type"].get(t, 0) for r in runs), n)
                           for t, n in sorted(type_total.items())},
    }
