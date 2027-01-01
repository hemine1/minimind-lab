# Independent integration acceptance review

The review is complete. All five reported implementation findings are resolved and verified by CPU regression tests. The subsequently observed test backend contamination is also resolved. No outstanding material blocker was reproduced at close. The final full-suite run and real model training have not been claimed as completed by this review.

Only `docs/audits/integration-review.md` and `tests/test_acceptance_regressions.py` were edited by the reviewer. Core implementation and other workers' files were left to their owners. The session exposes no `send_input` tool, so findings were communicated immediately through commentary and this file.

| Finding | Original reproducible failure | Verified resolution |
| --- | --- | --- |
| P1, resolved — incomplete candidates entered final selection | Three candidates with `complete=false`, one completed epoch and three requested epochs still generated a final selection and dispatched evaluation. | `scripts/run_experiments.py` lines 19–38 and 67 verify completion, expected config, base hash, all split hashes, adapter and status digests, epoch counts, and finite validation scores before selection. |
| P1, resolved — existing selection could be overwritten before evaluation failed | A prior selection of `qkvo-r8` changed to `qo-r4` before the evaluator rejected existing prediction files. | `scripts/run_experiments.py` lines 62–65 preflight the selection and all four evaluation/report directories. Tests verify unchanged selection bytes, absence of a newly written selection, and zero dispatched subprocesses. |
| P1, resolved — resume accepted another run's checkpoint | Train two tiny runs for one epoch with seeds 42 and 123. Copy B's `latest.pt` over A's checkpoint, keep A's manifest, and resume A with seed 42. Resume previously consumed B's adapter, optimizer, RNG, and history under A's provenance. | `minimind_lab/training.py` lines 117–118, 129–132, and 207–211 bind the checkpoint to config, data, base, and training-source identity and reject the mismatch before applying checkpoint state. |
| P2, resolved — completed resume reported success for a corrupt best adapter | Complete a one-epoch tiny run, replace `adapter.pt` with invalid bytes, and resume. The prior implementation skipped the epoch loop and rewrote `complete=true` with a newly computed digest for the corrupt file. | `minimind_lab/training.py` lines 133–143 verify the published adapter digest, config, base, compatibility hashes, data hashes, epoch boundary, and best validation score before restoration or completion reporting. |
| P2, resolved — direct evaluation accepted conflicting run and adapter metadata | A valid adapter and sidecar claimed seed 123 while the adjacent manifest claimed seed 42. Matching base and evaluation-split hashes previously allowed evaluation and output publication. | `minimind_lab/evaluate.py` lines 119–128 compare sidecar config, base, and training-data hashes against the run manifest before loading a model. The regression asserts the manifest-conflict error and confirms that model loading was never called. |
| P2, resolved — paging tests disabled the Transformers PyTorch backend for later tests | An intermediate full discovery run executed paging token tests before the runtime model test. Global `USE_TORCH=0` caused Transformers to expose dummy model classes, and tiny model construction raised an ImportError. | The owner corrected `tests/test_paging.py`. A fresh process then ran both paging token/integrity tests, the tiny-model KV-cache test, and the resume equivalence test in that order. All four passed. |

The acceptance file contains nine ordinary tests with no skips or expected-failure decorators. The two orchestration regressions use consistent candidate fixtures and real file digests. Individual mutations cover config, base, each data split, adapter digests in both records, completion flags, epoch counts, and infinite or NaN validation scores. Expensive model subprocesses are mocked in these orchestration checks.

The additional training regression runs the real training loop on a tiny CPU model and verifies bitwise unchanged embedding and base-projection weights while adapter B changes. The validation regression compares unequal supervised-token counts across batch sizes 1 and 2 against the full-batch token mean. Both pass. Existing tests also verify unequal-token gradient accumulation, tail accumulation, and bitwise adapter equality for uninterrupted versus resumed training with dropout.

The final acceptance command completed with **9 tests passing**, exit code 0.

```powershell
$env:CUDA_VISIBLE_DEVICES = '-1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:HF_HUB_OFFLINE = '1'
$env:TRANSFORMERS_OFFLINE = '1'
& 'E:/MiniMindProject/.venv/Scripts/python.exe' -B -m unittest discover -s tests -p test_acceptance_regressions.py -v
```

A separate fresh CPU process completed **4 focused tests passing**, exit code 0, using this exact order.

```python
import sys
import unittest
sys.path.insert(0, 'tests')
names = [
    'test_paging.PagingTokenAndIntegrityTests',
    'test_runtime.RuntimeTests.test_tiny_model_kv_cache_matches_full_context',
    'test_training_resume.ResumeTests',
]
result = unittest.TextTestRunner(verbosity=2).run(
    unittest.TestLoader().loadTestsFromNames(names)
)
raise SystemExit(not result.wasSuccessful())
```

The initial suite had 60 passing tests. An intermediate discovery run of 107 tests, before the final fixes and fixture update, had two assertion failures and two errors. Those were the then-open resume failures, a stale acceptance fixture missing newly required compatibility metadata, and the paging backend contamination. The latest nine-test acceptance run and four-test focused run supersede those individual failures. The full 107-test suite was deliberately not repeated after the final fixes because the main agent is running final validation. This review makes no claim that all 107 tests have now passed.

The finalized root dataset passed `python -m minimind_lab audit-data` with no errors or warnings. It contains 168 train rows from 56 families, 48 validation rows from 16 families, and 72 test rows from 24 families. Every split has exactly balanced A/B/C/D totals. Independent temporary regeneration from the catalog was byte-identical across two builds. On all 288 generated rows, changing answer and review metadata left prompts unchanged, and training labels supervised only answer plus EOS. In that regeneration snapshot, maximum chat-prefix lengths were 205, 186, and 190 tokens for train, validation, and test. Each answer letter encoded to one token, and EOS was token 2.

Source inspection confirmed that `data.py` lines 150–163 render only question and choices, `runtime.py` lines 111–132 mask prompt and padding, and `training.py` lines 15–31 and 179–182 normalize by the supervised-token count for each accumulation window. Validation loss uses total supervised-token loss divided by total supervised tokens. Selection uses validation answer-plus-EOS NLL, with all test scoring dispatched after the decision is written.

`metrics.py` and `report.py` preserve the documented distinctions between row-weighted accuracy, macro topic accuracy, family-cluster confidence intervals, likelihood ranking, and greedy generation. Invalid predictions remain in the denominator, paired comparisons require identical IDs and references, supplied correctness is checked, and report HTML escapes raw fields. The generation parser's optional terminal punctuation is documented in the experiment protocol. Generation token counts include any generated EOS token. Likelihood timing includes the scoring block's log-softmax and option-score extraction, so it should be read as scoring latency. No measured model quality, training throughput, GPU timing, or broad assistant capability was inferred from these tests.

This review verifies completed epoch-boundary resume behavior. It did not inject process termination inside the multi-file checkpoint publication sequence, run GPU recovery, load the full base model, or execute real training/evaluation. All model training performed by the reviewer used tiny CPU fixtures.

The closing source fingerprints below identify the reviewed implementation snapshot.

| File | SHA256 |
| --- | --- |
| `minimind_lab/runtime.py` | `3047ee39ca18a50d35210163ecd302ef235b4df6ddf15c2c32c18ab82d8cc035` |
| `minimind_lab/training.py` | `0257a4aa81caaace81165ebd2b898f4bb30117494807c86411c66a3eb29f6954` |
| `minimind_lab/evaluate.py` | `2b134ff00c5a5cf2e112d80161c48f896c3fd8f824a7f1a4fce9042fccff9d69` |
| `minimind_lab/lora.py` | `62fdc50f03fd227fbcf2569dbaffb002d86edc826d7860b15f0eeaae1524dafd` |
| `minimind_lab/data.py` | `5ee2e6778fcab61a8f373c13b5a2188a610912d1039c549c9309646b0551c51e` |
| `minimind_lab/metrics.py` | `6d32448f0968a26d07611abd56453a2c1c95d01ff2e553656f5df395e32cd7aa` |
| `minimind_lab/report.py` | `84f162abc0da0b949c2a52458bd25bb9747c74265f0572fac2b4fafa80c9acb0` |
| `scripts/run_experiments.py` | `6aa16004d1d6841bda7732a740e069854917471a5cb5d877319558993ce741e2` |
