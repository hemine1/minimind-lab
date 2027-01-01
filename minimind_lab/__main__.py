"""Lightweight project health checks."""
import argparse
import json
from pathlib import Path

from .runtime import ROOT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("doctor", "audit-data"))
    parser.add_argument("--data", default=str(ROOT / "data"))
    args = parser.parse_args()
    if args.command == "doctor":
        from .runtime import environment, load_tokenizer
        info = environment()
        tokenizer = load_tokenizer()
        info["tokenizer_size"] = len(tokenizer)
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        from .data import audit_dataset
        audit = audit_dataset(Path(args.data))
        print(json.dumps(audit, ensure_ascii=False, indent=2))
        if not audit.get("ok"):
            raise SystemExit(1)


if __name__ == "__main__":
    main()
