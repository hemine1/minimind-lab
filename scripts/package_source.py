"""Package committed source and verify every ZIP member against its Git blob."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def git(root, *arguments, input=None):
    return subprocess.run(["git", *arguments], cwd=root, input=input,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout


def committed_files(root, revision="HEAD"):
    commit = git(root, "rev-parse", "--verify", "--end-of-options",
                 revision + "^{commit}").decode("ascii").strip()
    entries = git(root, "ls-tree", "-rz", "--full-tree", commit).split(b"\0")
    files = []
    for entry in filter(None, entries):
        metadata, name = entry.split(b"\t", 1)
        mode, kind, object_id = metadata.split()
        if kind != b"blob" or mode not in (b"100644", b"100755"):
            raise ValueError("Only ordinary committed files can be archived")
        name = name.decode("utf-8")
        if ("\\" in name or ":" in name or name.startswith("/")
                or any(part in ("", ".", "..") for part in name.split("/"))):
            raise ValueError("Invalid archive member path")
        files.append((name, mode, object_id))
    request = b"".join(object_id + b"\n" for _, _, object_id in files)
    batch = git(root, "cat-file", "--batch", input=request)
    contents, cursor = {}, 0
    for name, mode, object_id in files:
        end = batch.index(b"\n", cursor)
        actual_id, kind, size = batch[cursor:end].split()
        if actual_id != object_id or kind != b"blob":
            raise ValueError("Unexpected Git batch response")
        start = end + 1
        content = batch[start:start + int(size)]
        cursor = start + int(size) + 1
        if len(content) != int(size):
            raise ValueError("Truncated Git blob")
        contents[name] = (mode, content)
    return commit, contents


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def verify_archive(path, contents):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or set(names) != set(contents):
            raise ValueError("Archive member coverage differs from commit")
        for name, (_, content) in contents.items():
            if archive.read(name) != content:
                raise ValueError(f"Archive content differs from commit {name}")
        if archive.testzip() is not None:
            raise ValueError("Archive CRC check failed")


def package_source(root, output, revision="HEAD"):
    root, output = Path(root).resolve(), Path(output).resolve()
    if git(root, "status", "--porcelain=v1", "--untracked-files=normal"):
        raise ValueError("Commit or preserve all pending source changes before packaging")
    record_path = output.with_suffix(".delivery.json")
    if output.exists() or record_path.exists():
        raise FileExistsError("Archive and delivery record must use unused paths")
    commit, contents = committed_files(root, revision)
    epoch = int(git(root, "show", "-s", "--format=%ct", commit).decode("ascii"))
    stamp = datetime.fromtimestamp(epoch, timezone.utc)
    year = min(2107, max(1980, stamp.year))
    # Clamp out-of-range years to January 1 to avoid invalid leap-day dates.
    date = (year, stamp.month, stamp.day, stamp.hour, stamp.minute, stamp.second)
    if year != stamp.year:
        date = (year, 1, 1, 0, 0, 0)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, mode="x", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=9) as archive:
        for name, (mode, content) in contents.items():
            info = zipfile.ZipInfo(name, date_time=date)
            info.create_system = 3
            info.external_attr = (0o100755 if mode == b"100755" else 0o100644) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, content, compresslevel=9)
    verify_archive(output, contents)
    record = {"ok": True, "commit": commit, "archive": str(output),
              "archive_sha256": sha256(output.read_bytes()),
              "archive_bytes": output.stat().st_size, "file_count": len(contents),
              "all_members_equal_committed_blobs": True,
              "files": {name: sha256(content) for name, (_, content) in contents.items()},
              "limitations": ["Source archive excludes ignored local weights, adapters and virtual environments",
                              "Blob identity verification does not execute tests or reproduce GPU measurements",
                              "No external upload or Git push is performed"]}
    with record_path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--commit", default="HEAD")
    args = parser.parse_args()
    record = package_source(ROOT, args.output, args.commit)
    print(json.dumps({key: value for key, value in record.items() if key != "files"},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
