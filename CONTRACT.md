# MiniMind-CSLab implementation contract

This document records the initial implementation interfaces and collaboration scope. The completed implementation and measured acceptance evidence are described in `docs/02-architecture.md` and `docs/07-acceptance.md`. The role assignments below describe development history.

## Scope

A reproducible, resource-aware MiniMind LoRA lab for operating-system and computer-system multiple-choice reasoning. Original E drive workspace is preserved. Product lives in F drive minimind-lab. Do not train on held-out test. Do not claim broad assistant quality from a small synthetic closed-set task. No paid services or external publication.

## Runtime

Python 3.11 environment at E:/MiniMindProject/.venv/Scripts/python.exe is available. Existing trusted local full_sft_768.pth in E:/MiniMindProject/weights-pytorch. Vendor only model_minimind.py and tokenizer, with Apache-2.0 license. Runtime must accept explicit --weights argument, not assume machine paths. Core Python package minimind_lab under repo root. Use unittest for tests.

## Data contract

JSONL rows have id, family_id, topic, question, choices (object A/B/C/D strings), answer (one A/B/C/D), rationale, source_ids (list), split (train/validation/test). All variants of one family belong to one split. Prompt function render_prompt(row) lives in minimind_lab/data.py. It asks Chinese single-letter answer. Training appends answer + EOS, masks entire prompt and padding. Rationales are for documentation and review, never test scoring input.

Data worker owns minimind_lab/data.py, data/*, scripts/build_dataset.py, tests/test_data.py. Provide load_rows(path), render_prompt(row), audit_dataset(data_dir) -> dict, build_dataset(output_dir) -> dict. Root data is reproducibly regenerated using versioned families.json and seed 42, with integrity manifest. Group split at family level, topics stratified. Target >=150 train, >=30 validation, >=50 test rows. Statistical unit is family.

## LoRA contract

LoRA worker owns minimind_lab/lora.py and tests/test_lora.py. Provide inject_lora(model, targets: tuple[str,...], rank:int, alpha:float, dropout:float=0.0) -> list[str] (full replaced module paths), adapter_state_dict(model) -> dict[str,Tensor], load_adapter_state_dict(model,state) strict validation, merge_lora(model) -> None, trainable_parameters(model) -> list[Parameter]. Each replaced Linear exposes frozen base and A/B trainable tensors. Explicit suffix selection, rectangular k/v supported. Repeated injection/merge must fail or be clearly safe and tested. Provide metadata helper if helpful. No GPU tests running concurrently with main.

## Evaluation contract

Metrics worker owns minimind_lab/metrics.py, minimind_lab/report.py, tests/test_metrics.py, tests/test_report.py. Evaluation row fields id,family_id,topic,answer,prediction,mode,latency_ms and optional output, token_count, correct, option_scores. mode identifies experiment. Implement summarize(rows)->dict with accuracy, macro topic accuracy, per-topic, count, invalid count, family_count, family bootstrap 95% CI (seed fixed). compare(a,b)->dict with paired family-cluster bootstrap accuracy delta and paired counts, require identical ids/answers. Report CLI python -m minimind_lab.report --input <jsonl> [--input ...] --output <directory> generates escaped standalone HTML, summary.json and summary.md with full limitations. No fabricated metrics. Standard library only.

## Main ownership

Main agent owns runtime.py, training.py, evaluate.py, CLI, integration, config, CI, README, measured experiments and final acceptance. Documentation worker owns docs/01-project-book.md through docs/05-*.md plus docs/architecture.svg. Agents may inspect any file but must only edit assigned files. At most 8 subagents, no nested delegation.
