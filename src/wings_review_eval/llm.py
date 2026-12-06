"""OpenRouter call and response parsing."""

import json
import re
import time

import httpx

TYPES = ["spelling", "grammar", "agreement", "accent", "punctuation", "capitalization", "word_choice", "other"]

SCHEMA = {
    "type": "object",
    "properties": {
        "errors": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "line": {"type": "integer"},
                    "original": {"type": "string"},
                    "correction": {"type": "string"},
                    "type": {"type": "string", "enum": TYPES},
                    "language": {"type": "string", "enum": ["en", "pt"]},
                    "explanation": {"type": "string"},
                },
                "required": ["line", "original", "correction", "type", "language", "explanation"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["errors"],
    "additionalProperties": False,
}


def number_lines(text: str) -> str:
    return "\n".join(f"{i}| {line}" for i, line in enumerate(text.split("\n"), 1))


def parse(content: str) -> list[dict]:
    content = re.sub(r"^```(?:json)?\s*|\s*```$", "", content.strip())
    errors = json.loads(content)["errors"]
    out = []
    for e in errors:
        out.append({
            "line": int(e["line"]) if e.get("line") is not None else None,
            "original": str(e["original"]),
            "correction": str(e.get("correction", "")),
            "type": e.get("type", "other"),
            "language": e.get("language", ""),
            "explanation": e.get("explanation", ""),
        })
    return sorted(out, key=lambda e: (e["line"] or 0, e["original"]))


def review(client: httpx.Client, model: dict, prompt: str, item: dict, retries: int) -> dict:
    body = {
        "model": model["id"],
        "messages": [
            {"role": "system", "content": prompt},
            {"role": "user", "content": number_lines(item["text"])},
        ],
        **model.get("params", {}),
    }
    if model.get("structured_output", True):
        body["response_format"] = {"type": "json_schema", "json_schema": {"name": "review", "strict": True, "schema": SCHEMA}}
    else:
        body["response_format"] = {"type": "json_object"}

    # usage adds up every attempt (retries cost money too); latency is the last attempt's
    usage = {"cost": 0.0, "prompt_tokens": 0, "completion_tokens": 0}
    result = {"id": item["id"], "preds": [], "error": None, "raw": None, "usage": usage,
              "provider": None, "attempts": 0, "latency": 0.0}
    for _ in range(retries + 1):
        t0 = time.monotonic()
        result["attempts"] += 1
        try:
            r = client.post("/chat/completions", json=body)
            result["latency"] = time.monotonic() - t0
            data = r.json()
            for k in usage:
                usage[k] += (data.get("usage") or {}).get(k) or 0
            result.update(raw=data.get("choices", [{}])[0].get("message", {}).get("content"),
                          provider=data.get("provider"))
            if r.status_code != 200 or "error" in data:
                raise RuntimeError(f"HTTP {r.status_code}: {data.get('error', data)}")
            result["preds"] = parse(result["raw"])
            result["error"] = None
            return result
        except Exception as ex:
            result["error"] = repr(ex)
    return result
