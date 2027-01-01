"""Check source resources and direct dependency declarations without network access."""
from __future__ import annotations

import argparse
from importlib import metadata
import json
from pathlib import Path
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ("minimind_lab/__init__.py", "vendor/minimind/model/model_minimind.py",
             "vendor/minimind/model/tokenizer.json", "vendor/minimind/model/tokenizer_config.json",
             "data/manifest.json", "data/train.jsonl", "data/validation.jsonl",
             "data/test.jsonl", "web/index.html", "web/assistant.html")


def pinned_dependencies(lines):
    result = {}
    for line in lines:
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        match = re.fullmatch(r"([A-Za-z0-9_.-]+)==([^\s]+)", line)
        if not match:
            raise ValueError("Expected a single exact dependency pin")
        name, version = match.groups()
        name = re.sub(r"[-_.]+", "-", name).lower()
        if name in result:
            raise ValueError("Duplicate dependency pin " + name)
        result[name] = version
    return result


def check(root=ROOT, *, check_installed=False):
    root = Path(root)
    project = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    dependencies = pinned_dependencies(project["dependencies"])
    requirements = pinned_dependencies((root / "requirements.txt").read_text(encoding="utf-8").splitlines())
    constraints = pinned_dependencies((root / "environment/constraints-tested.txt").read_text(encoding="utf-8").splitlines())
    if not dependencies or dependencies != requirements:
        raise ValueError("Project dependencies and requirements differ")
    if any(constraints.get(name) != version for name, version in dependencies.items()):
        raise ValueError("Direct dependency constraints differ")
    if project.get("requires-python") != ">=3.11,<3.14":
        raise ValueError("Python range differs from this fixed-dependency release policy")
    missing = [name for name in RESOURCES if not (root / name).is_file()]
    if missing:
        raise ValueError("Source checkout resources missing " + ", ".join(missing))
    installed = {}
    if check_installed:
        for name, expected in dependencies.items():
            actual = metadata.version(name)
            if actual.split("+", 1)[0] != expected:
                raise ValueError("Installed direct dependency differs " + name)
            installed[name] = actual
    return {"ok": True, "python_runtime": sys.version.split()[0],
            "python_metadata": project["requires-python"], "direct_dependencies": dependencies,
            "source_resources_checked": len(RESOURCES),
            "installed_dependencies_checked": check_installed, "installed_versions": installed,
            "limitations": ["Checks a complete source checkout, not an independently installed wheel",
                            "Does not resolve or install packages and does not verify all transitive dependencies"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-installed", action="store_true")
    args = parser.parse_args()
    try:
        result = check(check_installed=args.check_installed)
    except (OSError, ValueError, KeyError, metadata.PackageNotFoundError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
