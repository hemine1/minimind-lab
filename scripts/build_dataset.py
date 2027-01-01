"""Build or audit the original MiniMind-CSLab dataset without third-party packages."""

import argparse
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from minimind_lab.data import DATA_DIR, audit_dataset, build_dataset


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", "--output-dir", type=Path, default=DATA_DIR)
    parser.add_argument("--audit-only", action="store_true")
    args = parser.parse_args(argv)
    try:
        if not args.audit_only:
            build_dataset(args.output)
        report = audit_dataset(args.output)
    except (OSError, UnicodeError, ValueError) as exc:
        report = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
