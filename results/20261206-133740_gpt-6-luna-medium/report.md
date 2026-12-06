# gpt-6-luna-medium (openai/gpt-6-luna)

- Date: 2026-12-06 13:35:27
- Runs: 3
- Params: `{'temperature': 0, 'seed': 42, 'max_tokens': 8000, 'reasoning': {'effort': 'medium'}, 'provider': {'sort': 'price'}, 'usage': {'include': True}}`
- Structured output: True

## Summary

Rates show mean ± std across runs, then the value of each run.

| Metric | Mean ± std | Per run |
|---|---|---|
| **F1** | **99.3% ± 0.5%** | 99.2% / 98.7% / 100.0% |
| Precision | 99.0% ± 0.8% | 99.0% / 98.0% / 100.0% |
| Recall | 99.7% ± 0.2% | 99.5% / 99.5% / 100.0% |
| Correct fix (of TP) | 99.7% ± 0.2% | 99.5% / 100.0% / 99.5% |
| Correct type (of TP) | 95.8% ± 0.5% | 96.4% / 95.4% / 95.5% |
| Found (TP), of 198 | 197.3 | 197 / 197 / 198 |
| Missed (FN) | 0.7 | 1 / 1 / 0 |
| False positives (FP) | 2.0 | 2 / 4 / 0 |
| Intentional errors flagged, of 82 | 0.0 | 0 / 0 / 0 |
| Clean texts left untouched, of 15 | 14.3 | 14 / 14 / 15 |

| Totals (all runs) | Value |
|---|---|
| Texts × runs | 86 × 3 |
| Request/JSON failures | 0 (0 retries) |
| Cost (incl. retries) | $0.04919 ($0.01640 per run, $0.0001907 per call) |
| Tokens in / out (incl. retries) | 209754 / 56432 |
| Wall time | 133.1s |
| Latency avg / p50 / p95 | 3.0s / 2.6s / 4.6s |

## Recall by type (mean)

| Type | Found |
|---|---|
| accent | 29.0/29 |
| agreement | 60.7/61 |
| capitalization | 2.0/2 |
| grammar | 26.0/26 |
| punctuation | 1.0/1 |
| spelling | 39.0/39 |
| word_choice | 39.7/40 |

## Details per text

Counts like (2/3) mean the issue happened in 2 of the 3 runs.

- ✅ `01-present-simple-third-person`: 2 / 2 / 2 of 2
- ✅ `02-first-week-london`: 0 / 0 / 0 of 0
- ✅ `03-day-at-the-beach`: 5 / 5 / 5 of 5
- ✅ `04-false-friends`: 2 / 2 / 2 of 2
- ✅ `05-articles-a-an`: 0 / 0 / 0 of 0

### ❗ `06-email-meeting`: 4 / 4 / 4 of 4

- **Wrong fix** (2/3): `to see you`, expected `to seeing you`
- **False positive** (1/3): L9 `Wednesday and Thursday afternoon` → `Wednesday and Thursday afternoons` (agreement) The plural “afternoons” is needed when referring to the afternoons of both days.

- ✅ `07-look-forward-to`: 2 / 2 / 2 of 2

### ❗ `08-history-of-coffee`: 3 / 3 / 3 of 3

- **False positive** (1/3): L9 `for their living` → `for a living` (word_choice) The idiomatic expression is “depend on something for a living.”

- ✅ `09-phrasal-verbs-get`: 4 / 4 / 4 of 4
- ✅ `10-error-correction-exercise`: 1 / 1 / 1 of 1
- ✅ `11-pronunciation`: 2 / 2 / 2 of 2
- ✅ `12-lost-wallet`: 3 / 3 / 3 of 3
- ✅ `13-comparatives`: 1 / 1 / 1 of 1
- ✅ `14-quarterly-results`: 4 / 4 / 4 of 4
- ✅ `15-for-since`: 2 / 2 / 2 of 2
- ✅ `16-informal-english`: 0 / 0 / 0 of 0

### ❗ `17-travel-budget`: 4 / 4 / 4 of 4

- **False positive** (1/3): L3 `two months before` → `two months in advance` (grammar) “Before” needs a stated reference point here; “in advance” completes the timing expression.

- ✅ `18-there-is-there-are`: 2 / 2 / 2 of 2
- ✅ `19-marie-curie`: 3 / 3 / 3 of 3

### ❗ `20-modal-verbs`: 0 / 0 / 0 of 0

- **False positive** (2/3): L1 `e` → `and` (word_choice) The English title should use “and” instead of the Portuguese conjunction “e”.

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

### ❗ `33-cover-letter`: 3 / 4 / 4 of 4

- **Missed** (1/3): `for you time`
- **False positive** (1/3): L9 `your time` → `you time` (word_choice) The possessive determiner “your” is needed before “time.”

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
- ✅ `66-introducing-yourself`: 0 / 0 / 0 of 0
- ✅ `67-birthday-surprise`: 3 / 3 / 3 of 3
- ✅ `68-must-have-to`: 2 / 2 / 2 of 2
- ✅ `69-headphones-review`: 3 / 3 / 3 of 3
- ✅ `70-more-false-friends`: 2 / 2 / 2 of 2
- ✅ `71-bookshelf-assembly`: 3 / 3 / 3 of 3
- ✅ `72-adult-learners`: 3 / 3 / 3 of 3
- ✅ `73-lisbon`: 3 / 3 / 3 of 3
- ✅ `74-too-enough`: 0 / 0 / 0 of 0
- ✅ `75-email-teacher`: 3 / 3 / 3 of 3
- ✅ `76-reported-speech`: 3 / 3 / 3 of 3
- ✅ `77-vocabulary-context`: 0 / 0 / 0 of 0

### ❗ `78-present-continuous`: 2 / 1 / 2 of 2

- **Missed** (1/3): `dobra a última`

- ✅ `79-checking-in`: 2 / 2 / 2 of 2
- ✅ `80-job-interview-tips`: 0 / 0 / 0 of 0
- ✅ `81-bees-honey`: 4 / 4 / 4 of 4
- ✅ `82-translation-exercise`: 2 / 2 / 2 of 2
- ✅ `83-printing-press`: 3 / 3 / 3 of 3
- ✅ `84-prepositions-mistakes`: 2 / 2 / 2 of 2
- ✅ `85-womens-football`: 3 / 3 / 3 of 3
- ✅ `86-british-vs-american`: 3 / 3 / 3 of 3
