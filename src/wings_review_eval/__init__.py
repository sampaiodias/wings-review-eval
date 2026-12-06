"""LLM eval: proofreading English-teaching material (pt-BR + en) through OpenRouter."""

import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import httpx
import yaml

from . import dataset, llm, report, scoring


def main() -> None:
    ap = argparse.ArgumentParser(prog="review-eval")
    ap.add_argument("--config", default="config.yml")
    ap.add_argument("--model", nargs="*", help="keys under 'models' in the config (default: default_model)")
    ap.add_argument("--runs", type=int, help="runs per eval (default: 'runs' in the config)")
    ap.add_argument("--ids", nargs="*", help="only these dataset ids")
    ap.add_argument("--limit", type=int, help="only the first N texts")
    ap.add_argument("--validate", action="store_true", help="validate the dataset and exit")
    args = ap.parse_args()

    cfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    items = dataset.load(cfg["dataset"])
    if args.ids:
        items = [i for i in items if i["id"] in args.ids]
    if args.limit:
        items = items[: args.limit]

    print(f"Dataset OK: {len(items)} texts, {sum(len(i['errors']) for i in items)} errors, "
          f"{sum(len(i['traps']) for i in items)} intentional errors, {sum(not i['errors'] for i in items)} clean texts")
    if args.validate:
        return

    key = os.environ.get(cfg["api_key_env"])
    if not key:
        sys.exit(f"Set the {cfg['api_key_env']} environment variable")

    prompt = Path(cfg["prompt"]).read_text(encoding="utf-8")
    runs = args.runs or cfg.get("runs", 3)
    for name in args.model or [cfg["default_model"]]:
        run(cfg, name, cfg["models"][name], prompt, items, key, runs)


def run(cfg: dict, name: str, model: dict, prompt: str, items: list[dict], key: str, runs: int) -> None:
    started = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n▶ {name} ({model['id']}), {runs} runs")

    t0 = time.monotonic()
    headers = {"Authorization": f"Bearer {key}", "X-Title": "wings-review-eval"}
    with httpx.Client(base_url=cfg["api_base"], headers=headers, timeout=300) as client, \
            ThreadPoolExecutor(cfg.get("concurrency", 4)) as ex:
        def one(job):
            k, item = job
            r = llm.review(client, model, prompt, item, cfg.get("retries", 2))
            r["run"] = k + 1
            print(f"  {'✗' if r['error'] else '✓'} run {k + 1} {item['id']}: {len(r['preds'])} flagged")
            return r
        flat = list(ex.map(one, [(k, i) for k in range(runs) for i in items]))
    wall_time = time.monotonic() - t0

    results_by_run = [flat[k * len(items):(k + 1) * len(items)] for k in range(runs)]
    scores_by_run = [[scoring.score_text(i, r["preds"]) for i, r in zip(items, res)] for res in results_by_run]
    per_run = [scoring.summarize(items, res, sc) for res, sc in zip(results_by_run, scores_by_run)]
    s = scoring.aggregate(items, per_run, flat, wall_time)

    results_dir = Path(cfg["results_dir"])
    run_name = f"{datetime.now():%Y%m%d-%H%M%S}_{name}"
    run_dir = results_dir / run_name
    run_dir.mkdir(parents=True, exist_ok=True)
    with (run_dir / "responses.jsonl").open("w", encoding="utf-8") as f:
        for r in flat:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    report.write_report(run_dir / "report.md", name, model, s, items, results_by_run, scores_by_run, started)
    report.append_leaderboard(results_dir / "leaderboard.md", name, model, s, started, run_name)

    print(f"F1 {report.ms(s['f1'])} | P {report.ms(s['precision'])} | R {report.ms(s['recall'])} | "
          f"intentional flagged {s['traps_hit']['mean']:.1f}/{s['traps_total']} | failures {s['failures']} | "
          f"${s['cost']:.5f} | {s['wall_time']:.0f}s total, p95 {s['p95_latency']:.1f}s")
    print(f"Report: {run_dir / 'report.md'}")
