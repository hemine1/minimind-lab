# MiniMind-CSLab dataset 1.0.0

This is an AI-authored synthetic Chinese multiple-choice dataset for a small operating-system and computer-system reasoning lab. It has **not been independently reviewed by humans**. Scenarios, answer choices and explanations were written originally for this project. Source references support conceptual verification. They do not indicate that the source authors wrote, reviewed, endorsed or licensed these questions. No source passages, translated passages, exercises, illustrations or answer keys are included.

The intended use is a reproducible local comparison of models and LoRA adapters on a small closed-set task. The dataset does not establish broad assistant quality, production reliability or professional competence. It contains no cryptography or security-attack tasks.

## Composition

| Split | Rows | Scenario families | Families per topic | Rows per topic | Each answer letter |
| --- | --- | --- | --- | --- | --- |
| train | 168 | 56 | 7 | 21 | 42 |
| validation | 48 | 16 | 2 | 6 | 12 |
| test | 72 | 24 | 3 | 9 | 18 |
| All | 288 | 96 | 12 | 36 | 72 |

The eight topics are scheduling, processes/threads, synchronization/deadlock, virtual memory, page replacement, files/I/O, CPU/cache and storage. Each topic has twelve distinct authored scenarios with unique concept identifiers within that topic. Topic names in JSON are `scheduling`, `processes_threads`, `synchronization_deadlock`, `virtual_memory`, `page_replacement`, `files_io`, `cpu_cache` and `storage`.

Each scenario generates three dependent variants. The variants use the same problem conditions, correct content and rationale. They vary the Chinese question wrapper and deterministically permute answer options. These 288 rows therefore represent **96 scenario families**, with **24 test families**. Variants are not independent examples. Families share textbook concepts across splits, so the split measures transfer to held-out authored scenarios within a known syllabus. It does not hold out entire concepts, textbooks or authors. Family independence is a design assumption, without empirical or human semantic certification.

## Schema and prompts

Every JSONL row has `id`, `family_id`, `topic`, `question`, `choices`, `answer`, `rationale`, `source_ids` and `split`. Choices are exactly four nonempty distinct strings under A/B/C/D. The answer is one uppercase letter. A family ID has the form `topic.001`, and variant row IDs append `.v1`, `.v2` or `.v3`. Source IDs resolve to `sources.json`.

`render_prompt(row)` includes only a Chinese single-letter instruction, the question, the four choices and an answer cue. It excludes labels, rationales, split, IDs and references. Rationales are review documentation and never test scoring input. Training code must append the answer and EOS and mask the full prompt and padding. The data module does not implement tokenization or loss masking.

## Reproduction and integrity

Run `python -B scripts/build_dataset.py` from the repository root. To build a separate bundle, use `python -B scripts/build_dataset.py --output PATH`. To audit an existing bundle, use `python -B scripts/build_dataset.py --output PATH --audit-only`. Build and audit require only the Python standard library and perform no network access or GPU work.

`families.json` is the versioned authored catalog. Seed 42 is fixed. For each topic, families are sorted by the SHA256 digest of the UTF-8 string `42:split:{family_id}`. The first seven are train, the next two validation and the last three test. Catalog order does not affect this assignment. Three variants are emitted in fixed order. Each variant's correct position is selected using the topic index, family rank within its split and variant index. Distractors are ranked by SHA256 using seed 42 and row ID. This balances answer letters exactly within each split and to within one row inside each topic/split.

`manifest.json` records versions, seed, row counts, family counts, topic counts, answer frequencies, provenance, generator SHA256, and byte lengths plus SHA256 digests for the catalog, references, this card and all three JSONL files. The manifest does not hash itself. JSON outputs use UTF-8 and LF line endings. The generator digest covers the exact bytes of `minimind_lab/data.py`, so a generator change requires regeneration. The manifest is a reproducibility checksum record and has no authenticity signature.

`load_rows(path)` returns validated rows and raises `ValueError` on malformed JSONL, duplicate JSON keys, duplicate row IDs, missing fields, invalid types, invalid labels or malformed choices. `audit_dataset(data_dir)` returns a dictionary with `ok`, `valid`, `errors`, `warnings` and counts. Callers must reject a bundle when `ok` is false. Counts in a failed audit describe rows that passed row validation and may differ from physical line counts.

The audit checks family grouping, topic namespaces, exact variant membership, file/split agreement, duplicate IDs, normalized question/scenario duplication, consistent choices and correct content within families, topic-compatible source references, label balance, regenerated row equality and manifest integrity. It also warns about high cross-split character 4-gram similarity between catalog scenarios. This heuristic cannot detect all paraphrases or certify that scenarios are semantically independent.

## Provenance and limitations

The generation process used AI assistance to author Chinese scenarios and reason through their labels. Numeric questions specify simplifying assumptions and use original workloads and values. Concept references include the authors' [OSTEP chapter index](https://pages.cs.wisc.edu/~remzi/OSTEP/), Cornell's [cache notes](https://www.cs.cornell.edu/courses/cs3410/2025sp/notes/caches.html), [processor performance notes](https://www.cs.cornell.edu/courses/cs3410/2025sp/notes/pipelining.html), [multicore lecture](https://www.cs.cornell.edu/courses/cs3410/2016sp/slides/15-multicore.pdf), and the Open Group [read specification](https://pubs.opengroup.org/onlinepubs/9799919799/functions/read.html) and [pipe specification](https://pubs.opengroup.org/onlinepubs/9799919799/functions/pipe.html). Individual family references and their intended conceptual scope appear in `sources.json`. References remain links, with no local copies of protected source material.

These sources verify standard concepts. Their presence does not independently verify every wording choice, distractor or answer. Automated tests check structural integrity and selected numerical examples. Factual mistakes, ambiguity, uneven difficulty and unrealistic distractors may remain. The Chinese language and teaching assumptions reflect one AI author. Some wrong choices are deliberately easy to rule out, so a model may exploit writing patterns. There is no expert difficulty calibration or evidence that questions match an external exam distribution.

All splits were authored in one generation process, and conceptual overlap is intentional. Pretrained models may already know the underlying concepts or source materials. The audit prevents defined structural duplication, while conceptual leakage and pretraining contamination remain unmeasured. Option permutations and wrappers give limited diversity and can encourage template memorization. Accuracy estimates should use families as clusters and disclose the small held-out sample.

Use train for fitting and validation for model selection. Keep all variants of a family in one split. Never train on test rows, test rationales or test answers, and never select hyperparameters using test outcomes. Files are colocated for reproducibility, so training code must explicitly select `train.jsonl`. Neither this layout nor the data API enforces downstream training behavior.
