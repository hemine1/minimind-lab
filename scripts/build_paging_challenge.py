"""Build or audit the independent, test-only paging challenge, entirely offline."""
import argparse
import json
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", "--output", type=Path,
                        default=ROOT / "challenges" / "paging")
    parser.add_argument("--tokenizer-dir", type=Path,
                        default=ROOT / "vendor" / "minimind" / "model")
    parser.add_argument("--seed", type=int, default=20270101)
    parser.add_argument("--audit-only", action="store_true")
    args = parser.parse_args(argv)
    # Tokenization only. Disable optional model runtimes and all remote lookups
    # before importing transformers. This process never loads weights or CUDA.
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["USE_TORCH"] = "0"
    os.environ["USE_TF"] = "0"
    os.environ["USE_FLAX"] = "0"
    try:
        from transformers import AutoTokenizer
        from minimind_lab.paging import audit_challenge, build_challenge
        tokenizer = AutoTokenizer.from_pretrained(
            str(args.tokenizer_dir), local_files_only=True, trust_remote_code=False)
        if not args.audit_only:
            build_challenge(args.output_dir, tokenizer, args.tokenizer_dir, args.seed)
        report = audit_challenge(args.output_dir, tokenizer, args.tokenizer_dir)
        report["validation_reexecuted"] = not args.audit_only
    except (ImportError, OSError, ValueError, KeyError, AssertionError) as exc:
        report = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
