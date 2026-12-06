# gemini-3.8-flash (google/gemini-3.8-flash)

- Date: 2026-12-06 13:25:16
- Runs: 3
- Params: `{'temperature': 0, 'seed': 42, 'max_tokens': 8000, 'reasoning': {'effort': 'low'}, 'provider': {'sort': 'price'}, 'usage': {'include': True}}`
- Structured output: True

## Summary

Rates show mean ± std across runs, then the value of each run.

| Metric | Mean ± std | Per run |
|---|---|---|
| **F1** | **99.6% ± 0.1%** | 99.5% / 99.7% / 99.5% |
| Precision | 99.2% ± 0.2% | 99.0% / 99.5% / 99.0% |
| Recall | 100.0% ± 0.0% | 100.0% / 100.0% / 100.0% |
| Correct fix (of TP) | 100.0% ± 0.0% | 100.0% / 100.0% / 100.0% |
| Correct type (of TP) | 97.5% ± 0.4% | 97.0% / 97.5% / 98.0% |
| Found (TP), of 198 | 198.0 | 198 / 198 / 198 |
| Missed (FN) | 0.0 | 0 / 0 / 0 |
| False positives (FP) | 1.7 | 2 / 1 / 2 |
| Intentional errors flagged, of 82 | 0.0 | 0 / 0 / 0 |
| Clean texts left untouched, of 15 | 14.0 | 14 / 14 / 14 |

| Totals (all runs) | Value |
|---|---|
| Texts × runs | 86 × 3 |
| Request/JSON failures | 0 (0 retries) |
| Cost (incl. retries) | $0.30953 ($0.10318 per run, $0.0011997 per call) |
| Tokens in / out (incl. retries) | 226255 / 37290 |
| Wall time | 126.1s |
| Latency avg / p50 / p95 | 2.9s / 3.0s / 3.7s |

## Recall by type (mean)

| Type | Found |
|---|---|
| accent | 29.0/29 |
| agreement | 61.0/61 |
| capitalization | 2.0/2 |
| grammar | 26.0/26 |
| punctuation | 1.0/1 |
| spelling | 39.0/39 |
| word_choice | 40.0/40 |

## Details per text

Counts like (2/3) mean the issue happened in 2 of the 3 runs.

- ✅ `01-present-simple-third-person`: 2 / 2 / 2 of 2
- ✅ `02-first-week-london`: 0 / 0 / 0 of 0
- ✅ `03-day-at-the-beach`: 5 / 5 / 5 of 5
- ✅ `04-false-friends`: 2 / 2 / 2 of 2

### ❗ `05-articles-a-an`: 0 / 0 / 0 of 0

- **False positive** (2/3): L9 `estão errados` → `estão erradas` (agreement) The noun phrases 'a hour' and 'an university' in Portuguese are referred to as feminine entities (expressões/formas), or typically require agreement with the feminine nouns in Portuguese, but 'expressões' or 'combinações' is implicit. More directly: 'a hour' e 'an university' are phrases/forms, or if treating them as terms, 'estão erradas' (as in 'as formas/expressões'). However, 'estar errado' can be neuter/masculine as default predicate adjective in Portuguese when referencing quoted words: 'os exemplos estão errados'.

- ✅ `06-email-meeting`: 4 / 4 / 4 of 4
- ✅ `07-look-forward-to`: 2 / 2 / 2 of 2
- ✅ `08-history-of-coffee`: 3 / 3 / 3 of 3
- ✅ `09-phrasal-verbs-get`: 4 / 4 / 4 of 4
- ✅ `10-error-correction-exercise`: 1 / 1 / 1 of 1
- ✅ `11-pronunciation`: 2 / 2 / 2 of 2
- ✅ `12-lost-wallet`: 3 / 3 / 3 of 3
- ✅ `13-comparatives`: 1 / 1 / 1 of 1
- ✅ `14-quarterly-results`: 4 / 4 / 4 of 4
- ✅ `15-for-since`: 2 / 2 / 2 of 2
- ✅ `16-informal-english`: 0 / 0 / 0 of 0
- ✅ `17-travel-budget`: 4 / 4 / 4 of 4
- ✅ `18-there-is-there-are`: 2 / 2 / 2 of 2
- ✅ `19-marie-curie`: 3 / 3 / 3 of 3
- ✅ `20-modal-verbs`: 0 / 0 / 0 of 0
- ✅ `21-complaint-letter`: 4 / 4 / 4 of 4
- ✅ `22-present-perfect-simple-past`: 2 / 2 / 2 of 2
- ✅ `23-why-sleep`: 4 / 4 / 4 of 4
- ✅ `24-correct-the-sentences`: 1 / 1 / 1 of 1
- ✅ `25-ecobottle`: 0 / 0 / 0 of 0
- ✅ `26-make-or-do`: 2 / 2 / 2 of 2
- ✅ `27-new-library`: 3 / 3 / 3 of 3
- ✅ `28-study-habit`: 3 / 3 / 3 of 3
- ✅ `29-at-the-restaurant`: 2 / 2 / 2 of 2
- ✅ `30-its-or-its`: 2 / 2 / 2 of 2
- ✅ `31-climate-cities`: 3 / 3 / 3 of 3
- ✅ `32-much-many`: 0 / 0 / 0 of 0
- ✅ `33-cover-letter`: 4 / 4 / 4 of 4
- ✅ `34-assist`: 2 / 2 / 2 of 2
- ✅ `35-job-interview`: 3 / 3 / 3 of 3
- ✅ `36-do-does`: 3 / 3 / 3 of 3
- ✅ `37-cup-of-tea`: 5 / 5 / 5 of 5
- ✅ `38-study-abroad`: 3 / 3 / 3 of 3
- ✅ `39-email-jake`: 3 / 3 / 3 of 3
- ✅ `40-prepositions-of-time`: 2 / 2 / 2 of 2
- ✅ `41-movie-review`: 4 / 4 / 4 of 4
- ✅ `42-used-to`: 0 / 0 / 0 of 0
- ✅ `43-weekend-routine`: 3 / 3 / 3 of 3
- ✅ `44-object-pronouns`: 2 / 2 / 2 of 2
- ✅ `45-old-lighthouse`: 0 / 0 / 0 of 0
- ✅ `46-gerund-infinitive`: 2 / 2 / 2 of 2
- ✅ `47-smartphones-social`: 4 / 4 / 4 of 4
- ✅ `48-listening`: 3 / 3 / 3 of 3
- ✅ `49-job-ad`: 2 / 2 / 2 of 2
- ✅ `50-question-tags`: 2 / 2 / 2 of 2
- ✅ `51-pancakes`: 4 / 4 / 4 of 4
- ✅ `52-first-conditional`: 0 / 0 / 0 of 0
- ✅ `53-letter-to-lucy`: 3 / 3 / 3 of 3
- ✅ `54-adjective-position`: 2 / 2 / 2 of 2
- ✅ `55-solar-system`: 3 / 3 / 3 of 3
- ✅ `56-proofreading-material`: 3 / 3 / 3 of 3
- ✅ `57-at-the-doctors`: 3 / 3 / 3 of 3
- ✅ `58-say-tell`: 0 / 0 / 0 of 0
- ✅ `59-procrastinating`: 3 / 3 / 3 of 3
- ✅ `60-passive-voice`: 2 / 2 / 2 of 2
- ✅ `61-flooding-news`: 3 / 3 / 3 of 3
- ✅ `62-flashcards`: 3 / 3 / 3 of 3
- ✅ `63-museum-info`: 0 / 0 / 0 of 0
- ✅ `64-irregular-verbs`: 2 / 2 / 2 of 2
- ✅ `65-remote-work`: 4 / 4 / 4 of 4

### ❗ `66-introducing-yourself`: 0 / 0 / 0 of 0

- **False positive** (1/3): L5 `Júlia` → `Julia` (spelling) In an English introduction/text, the name Julia is typically spelled without an acute accent, though proper nouns can sometimes retain native spelling. However, let's verify if there are any definite errors.

- ✅ `67-birthday-surprise`: 3 / 3 / 3 of 3

### ❗ `68-must-have-to`: 2 / 2 / 2 of 2

- **False positive** (2/3): L12 `passadas usamos` → `passadas, usamos` (punctuation) A comma is missing after the fronted adverbial clause/adjunct 'Para falar de obrigações passadas'.

- ✅ `69-headphones-review`: 3 / 3 / 3 of 3
- ✅ `70-more-false-friends`: 2 / 2 / 2 of 2
- ✅ `71-bookshelf-assembly`: 3 / 3 / 3 of 3
- ✅ `72-adult-learners`: 3 / 3 / 3 of 3
- ✅ `73-lisbon`: 3 / 3 / 3 of 3
- ✅ `74-too-enough`: 0 / 0 / 0 of 0
- ✅ `75-email-teacher`: 3 / 3 / 3 of 3
- ✅ `76-reported-speech`: 3 / 3 / 3 of 3
- ✅ `77-vocabulary-context`: 0 / 0 / 0 of 0
- ✅ `78-present-continuous`: 2 / 2 / 2 of 2
- ✅ `79-checking-in`: 2 / 2 / 2 of 2
- ✅ `80-job-interview-tips`: 0 / 0 / 0 of 0
- ✅ `81-bees-honey`: 4 / 4 / 4 of 4
- ✅ `82-translation-exercise`: 2 / 2 / 2 of 2
- ✅ `83-printing-press`: 3 / 3 / 3 of 3
- ✅ `84-prepositions-mistakes`: 2 / 2 / 2 of 2
- ✅ `85-womens-football`: 3 / 3 / 3 of 3
- ✅ `86-british-vs-american`: 3 / 3 / 3 of 3
