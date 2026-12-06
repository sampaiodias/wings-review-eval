"""Writes the per-eval report.md and appends to the leaderboard."""

from collections import Counter
from pathlib import Path

from .scoring import norm


def pct(x: float) -> str:
    return f"{x * 100:.1f}%"


def ms(stat: dict, fmt=pct) -> str:
    """'mean ± std' for a rate."""
    return f"{fmt(stat['mean'])} ± {fmt(stat['std'])}"


def vals(stat: dict, fmt=pct) -> str:
    return " / ".join(fmt(v) for v in stat["values"])


def cost_per_call(s: dict) -> str:
    """Average cost of one API call, retries included."""
    calls = s["texts"] * s["runs"] + s["retries"]
    return f"${s['cost'] / calls:.7f}" if calls else "-"


def reasoning(model: dict) -> str:
    r = model.get("params", {}).get("reasoning")
    return ", ".join(f"{k}: {v}" for k, v in r.items()) if isinstance(r, dict) else "-"


def _pred(p: dict) -> str:
    return f"L{p['line']} `{p['original']}` → `{p['correction']}` ({p['type']}) {p['explanation']}"


def write_report(path: Path, name: str, model: dict, s: dict, items, results_by_run, scores_by_run, started: str) -> None:
    n = s["runs"]
    num = lambda v: f"{v:g}"
    out = [
        f"# {name} ({model['id']})",
        "",
        f"- Date: {started}",
        f"- Runs: {n}",
        f"- Params: `{model.get('params', {})}`",
        f"- Structured output: {model.get('structured_output', True)}",
        "",
        "## Summary",
        "",
        "Rates show mean ± std across runs, then the value of each run.",
        "",
        "| Metric | Mean ± std | Per run |",
        "|---|---|---|",
        f"| **F1** | **{ms(s['f1'])}** | {vals(s['f1'])} |",
        f"| Precision | {ms(s['precision'])} | {vals(s['precision'])} |",
        f"| Recall | {ms(s['recall'])} | {vals(s['recall'])} |",
        f"| Correct fix (of TP) | {ms(s['correction_acc'])} | {vals(s['correction_acc'])} |",
        f"| Correct type (of TP) | {ms(s['type_acc'])} | {vals(s['type_acc'])} |",
        f"| Found (TP), of {s['expected']} | {s['tp']['mean']:.1f} | {vals(s['tp'], num)} |",
        f"| Missed (FN) | {s['fn']['mean']:.1f} | {vals(s['fn'], num)} |",
        f"| False positives (FP) | {s['fp']['mean']:.1f} | {vals(s['fp'], num)} |",
        f"| Intentional errors flagged, of {s['traps_total']} | {s['traps_hit']['mean']:.1f} | {vals(s['traps_hit'], num)} |",
        f"| Clean texts left untouched, of {s['clean_total']} | {s['clean_ok']['mean']:.1f} | {vals(s['clean_ok'], num)} |",
        "",
        "| Totals (all runs) | Value |",
        "|---|---|",
        f"| Texts × runs | {s['texts']} × {n} |",
        f"| Request/JSON failures | {s['failures']} ({s['retries']} retries) |",
        f"| Cost (incl. retries) | ${s['cost']:.5f} (${s['cost'] / n:.5f} per run, {cost_per_call(s)} per call) |",
        f"| Tokens in / out (incl. retries) | {s['prompt_tokens']} / {s['completion_tokens']} |",
        f"| Wall time | {s['wall_time']:.1f}s |",
        f"| Latency avg / p50 / p95 | {s['avg_latency']:.1f}s / {s['p50_latency']:.1f}s / {s['p95_latency']:.1f}s |",
        "",
        "## Recall by type (mean)",
        "",
        "| Type | Found |",
        "|---|---|",
        *[f"| {t} | {h:.1f}/{total} |" for t, (h, total) in s["recall_by_type"].items()],
        "",
        "## Details per text",
        "",
        f"Counts like (2/{n}) mean the issue happened in 2 of the {n} runs.",
        "",
    ]
    for j, item in enumerate(items):
        runs = [sc[j] for sc in scores_by_run]
        failures = [r[j]["error"] for r in results_by_run if r[j]["error"]]
        missed = Counter(e["original"] for sc in runs for e in sc["fn"])
        wrong = Counter((e["original"], " | ".join(e["corrections"])) for sc in runs for e, _, ok in sc["tp"] if not ok)
        fps, traps, examples = Counter(), Counter(), {}
        for sc in runs:
            for p in sc["fp"]:
                key = (p["line"], norm(p["original"]))
                fps[key] += 1
                examples.setdefault(key, p)
            for p, t in sc["trap_hits"]:
                traps[t] += 1
                examples.setdefault(t, p)

        found = " / ".join(str(len(sc["tp"])) for sc in runs)
        if not (missed or wrong or fps or traps or failures):
            out.append(f"- ✅ `{item['id']}`: {found} of {len(item['errors'])}")
            continue
        out += ["", f"### ❗ `{item['id']}`: {found} of {len(item['errors'])}", ""]
        out += [f"- **Failure:** `{f[:300]}`" for f in failures]
        out += [f"- **Missed** ({c}/{n}): `{o}`" for o, c in missed.items()]
        out += [f"- **Wrong fix** ({c}/{n}): `{o}`, expected `{exp}`" for (o, exp), c in wrong.items()]
        out += [f"- **Flagged intentional error** ({c}/{n}) `{t}`: {_pred(examples[t])}" for t, c in traps.items()]
        out += [f"- **False positive** ({c}/{n}): {_pred(examples[k])}" for k, c in fps.items()]
        out.append("")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def append_leaderboard(path: Path, name: str, model: dict, s: dict, started: str, run_dir: str) -> None:
    if not path.exists():
        path.write_text(
            "F1, precision, recall, correct fix: mean ± std across runs. "
            "Intentional errors flagged and clean texts: mean per run. Failures, cost and time: total of all runs.\n\n"
            "| Date | Config | Model | Reasoning | Runs | F1 | Precision | Recall | Correct fix | Intentional flagged "
            "| Clean OK | Failures | Cost | Cost / call | Wall time | Latency p50 / p95 | Report |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n",
            encoding="utf-8",
        )
    row = (f"| {started} | {name} | {model['id']} | {reasoning(model)} | {s['runs']} | {ms(s['f1'])} "
           f"| {ms(s['precision'])} | {ms(s['recall'])} | {ms(s['correction_acc'])} "
           f"| {s['traps_hit']['mean']:.1f}/{s['traps_total']} | {s['clean_ok']['mean']:.1f}/{s['clean_total']} "
           f"| {s['failures']} | ${s['cost']:.5f} | {cost_per_call(s)} "
           f"| {s['wall_time']:.0f}s | {s['p50_latency']:.1f}s / {s['p95_latency']:.1f}s "
           f"| [{run_dir}]({run_dir}/report.md) |\n")
    with path.open("a", encoding="utf-8") as f:
        f.write(row)
