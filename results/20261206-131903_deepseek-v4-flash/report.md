# deepseek-v4-flash (deepseek/deepseek-v4-flash)

- Date: 2026-12-06 13:12:09
- Runs: 3
- Params: `{'temperature': 0, 'seed': 42, 'max_tokens': 8000, 'reasoning': {'effort': 'low'}, 'provider': {'sort': 'price'}, 'usage': {'include': True}}`
- Structured output: True

## Summary

Rates show mean ± std across runs, then the value of each run.

| Metric | Mean ± std | Per run |
|---|---|---|
| **F1** | **98.5% ± 0.4%** | 98.5% / 98.0% / 99.0% |
| Precision | 98.7% ± 0.8% | 99.0% / 97.5% / 99.5% |
| Recall | 98.3% ± 0.2% | 98.0% / 98.5% / 98.5% |
| Correct fix (of TP) | 99.3% ± 1.0% | 97.9% / 100.0% / 100.0% |
| Correct type (of TP) | 85.3% ± 1.3% | 83.5% / 85.6% / 86.7% |
| Found (TP), of 198 | 194.7 | 194 / 195 / 195 |
| Missed (FN) | 3.3 | 4 / 3 / 3 |
| False positives (FP) | 2.3 | 2 / 4 / 1 |
| Intentional errors flagged, of 82 | 0.3 | 0 / 1 / 0 |
| Clean texts left untouched, of 15 | 14.0 | 15 / 13 / 14 |

| Totals (all runs) | Value |
|---|---|
| Texts × runs | 86 × 3 |
| Request/JSON failures | 0 (2 retries) |
| Cost (incl. retries) | $0.01491 ($0.00497 per run, $0.0000573 per call) |
| Tokens in / out (incl. retries) | 225916 / 216159 |
| Wall time | 414.4s |
| Latency avg / p50 / p95 | 8.1s / 7.0s / 16.4s |

## Recall by type (mean)

| Type | Found |
|---|---|
| accent | 29.0/29 |
| agreement | 60.0/61 |
| capitalization | 2.0/2 |
| grammar | 25.3/26 |
| punctuation | 0.3/1 |
| spelling | 38.7/39 |
| word_choice | 39.3/40 |

## Details per text

Counts like (2/3) mean the issue happened in 2 of the 3 runs.

- ✅ `01-present-simple-third-person`: 2 / 2 / 2 of 2
- ✅ `02-first-week-london`: 0 / 0 / 0 of 0

### ❗ `03-day-at-the-beach`: 5 / 5 / 5 of 5

- **False positive** (1/3): L3 `is` → `was` (grammar) Past tense needed for consistency with the narrative.

- ✅ `04-false-friends`: 2 / 2 / 2 of 2
- ✅ `05-articles-a-an`: 0 / 0 / 0 of 0
- ✅ `06-email-meeting`: 4 / 4 / 4 of 4
- ✅ `07-look-forward-to`: 2 / 2 / 2 of 2
- ✅ `08-history-of-coffee`: 3 / 3 / 3 of 3
- ✅ `09-phrasal-verbs-get`: 4 / 4 / 4 of 4
- ✅ `10-error-correction-exercise`: 1 / 1 / 1 of 1
- ✅ `11-pronunciation`: 2 / 2 / 2 of 2

### ❗ `12-lost-wallet`: 3 / 3 / 3 of 3

- **False positive** (1/3): L9 `proud of them` → `proud of him` (word_choice) Pronoun 'them' is incorrect; should be 'him' referring to Tom.

- ✅ `13-comparatives`: 1 / 1 / 1 of 1
- ✅ `14-quarterly-results`: 4 / 4 / 4 of 4
- ✅ `15-for-since`: 2 / 2 / 2 of 2

### ❗ `16-informal-english`: 0 / 0 / 0 of 0

- **Flagged intentional error** (1/3) `centre`: L11 `Americans write color, favorite and centre` → `Americans write color, favorite and center` (spelling) 'centre' is British spelling; the American spelling is 'center'.


### ❗ `17-travel-budget`: 3 / 4 / 4 of 4

- **Missed** (1/3): `unecessary`
- **False positive** (1/3): L11 `unnecessary` → `unnecessary` (spelling) Misspelling of 'unnecessary' (double 'n').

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

### ❗ `32-much-many`: 0 / 0 / 0 of 0

- **False positive** (1/3): L14 `Atenção` → `Atenção` (accent) The word 'atenção' is an oxytone ending in -ão and does not require an acute accent on the 'e'.

- ✅ `33-cover-letter`: 4 / 4 / 4 of 4
- ✅ `34-assist`: 2 / 2 / 2 of 2
- ✅ `35-job-interview`: 3 / 3 / 3 of 3
- ✅ `36-do-does`: 3 / 3 / 3 of 3

### ❗ `37-cup-of-tea`: 5 / 5 / 5 of 5

- **Wrong fix** (1/3): `to long`, expected `too long`

- ✅ `38-study-abroad`: 3 / 3 / 3 of 3
- ✅ `39-email-jake`: 3 / 3 / 3 of 3
- ✅ `40-prepositions-of-time`: 2 / 2 / 2 of 2

### ❗ `41-movie-review`: 4 / 4 / 4 of 4

- **Wrong fix** (1/3): `to long`, expected `too long`
- **Wrong fix** (1/3): `it's energy`, expected `its energy`
- **Wrong fix** (1/3): `this problems`, expected `these problems`

- ✅ `42-used-to`: 0 / 0 / 0 of 0
- ✅ `43-weekend-routine`: 3 / 3 / 3 of 3
- ✅ `44-object-pronouns`: 2 / 2 / 2 of 2
- ✅ `45-old-lighthouse`: 0 / 0 / 0 of 0

### ❗ `46-gerund-infinitive`: 2 / 2 / 2 of 2

- **False positive** (1/3): L13 `to go the beach` → `to go to the beach` (grammar) After 'go', the preposition 'to' is required before a destination.

- ✅ `47-smartphones-social`: 4 / 4 / 4 of 4
- ✅ `48-listening`: 3 / 3 / 3 of 3
- ✅ `49-job-ad`: 2 / 2 / 2 of 2
- ✅ `50-question-tags`: 2 / 2 / 2 of 2

### ❗ `51-pancakes`: 3 / 3 / 4 of 4

- **Missed** (2/3): `peoples`

- ✅ `52-first-conditional`: 0 / 0 / 0 of 0
- ✅ `53-letter-to-lucy`: 3 / 3 / 3 of 3
- ✅ `54-adjective-position`: 2 / 2 / 2 of 2
- ✅ `55-solar-system`: 3 / 3 / 3 of 3
- ✅ `56-proofreading-material`: 3 / 3 / 3 of 3

### ❗ `57-at-the-doctors`: 2 / 3 / 2 of 3

- **Missed** (2/3): `Yesterday night`

- ✅ `58-say-tell`: 0 / 0 / 0 of 0

### ❗ `59-procrastinating`: 3 / 3 / 3 of 3

- **False positive** (1/3): L11 `If I could do it, I could do it?` → `If I could do it, you can too.` (grammar) The repetition is nonsensical; likely intended to encourage the reader.

- ✅ `60-passive-voice`: 2 / 2 / 2 of 2
- ✅ `61-flooding-news`: 3 / 3 / 3 of 3
- ✅ `62-flashcards`: 3 / 3 / 3 of 3
- ✅ `63-museum-info`: 0 / 0 / 0 of 0
- ✅ `64-irregular-verbs`: 2 / 2 / 2 of 2
- ✅ `65-remote-work`: 4 / 4 / 4 of 4
- ✅ `66-introducing-yourself`: 0 / 0 / 0 of 0

### ❗ `67-birthday-surprise`: 3 / 2 / 2 of 3

- **Missed** (2/3): `we did it?`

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

### ❗ `78-present-continuous`: 1 / 1 / 1 of 2

- **Missed** (3/3): `dobra a última`

- ✅ `79-checking-in`: 2 / 2 / 2 of 2

### ❗ `80-job-interview-tips`: 0 / 0 / 0 of 0

- **False positive** (1/3): L5 `weaknesses?"` → `weaknesses?` (punctuation) Extra period after question mark in a quoted sentence.

- ✅ `81-bees-honey`: 4 / 4 / 4 of 4
- ✅ `82-translation-exercise`: 2 / 2 / 2 of 2
- ✅ `83-printing-press`: 3 / 3 / 3 of 3
- ✅ `84-prepositions-mistakes`: 2 / 2 / 2 of 2
- ✅ `85-womens-football`: 3 / 3 / 3 of 3
- ✅ `86-british-vs-american`: 3 / 3 / 3 of 3
