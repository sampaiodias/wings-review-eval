# wings-review-eval

An eval of LLMs (through OpenRouter) proofreading English-teaching material for Brazilian learners, built for [Mentoria Wings](https://mentoriawings.com.br/). The texts mix Brazilian Portuguese and English, and the model must catch typos, grammar, agreement, accent errors and so on. It has to tell real errors apart from intentional ones (didactic examples such as `❌ She don't like coffee`).

## Usage

Requires [uv](https://docs.astral.sh/uv/) and an OpenRouter API key.

```powershell
$env:OPEN_ROUTER_KEY = "sk-or-..."
uv run review-eval                                  # default_model from config.yml, 3 runs
uv run review-eval --model deepseek-v4-flash deepseek-v4-flash-high
uv run review-eval --runs 5
uv run review-eval --ids 07-look-forward-to --limit 5
uv run review-eval --validate                       # only validate the dataset
```

## Files

- `config.yml`: models (OpenRouter id + params such as `reasoning`, `temperature`, `provider`), API key env var name, runs per eval, concurrency.
- `prompt.md`: system prompt.
- `data/dataset.yml`: 86 texts (up to 1000 characters each), 198 real errors, 82 intentional errors (`traps`), 15 texts with no errors. Each error's line is computed from its excerpt. The texts themselves are in Portuguese and English on purpose.
- `results/<date>_<config>/report.md`: report for one eval; `responses.jsonl`: raw responses of every run.
- `results/leaderboard.md`: one row per eval, to compare models.

## Response format

The text is sent with numbered lines (`12| ...`) and the model answers with strict json_schema:

```json
{"errors": [{"line": 5, "original": "becuase", "correction": "because", "type": "spelling", "language": "en", "explanation": "..."}]}
```

## Scoring

- Each eval runs the whole dataset `runs` times (3 by default) because model output varies between calls. Rates are reported as mean ± std, plus each run's value; cost and time are totals.
- A flagged item matches an expected error when their excerpts overlap in the line, on the same line first and then within ±1 line. If the model's excerpt occurs only once in the text, its real line is used instead of the reported one.
- A flagged item that matches a `trap` counts as an intentional error flagged (and as a false positive for precision).
- Metrics: precision, recall, F1, correct fix (applying the model's correction to the line gives the same result as an expected correction), correct type, clean texts left untouched, failures, cost, wall time and latency.
