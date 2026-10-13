#!/usr/bin/env python3
"""Read-only byte verification of a snapshot; never certifies source completeness."""
import argparse
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys

HERE = Path(__file__).resolve().parent


def digest(path):
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
            size += len(block)
    return size, h.hexdigest()


def relative(value):
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("invalid relative path")
    p = PurePosixPath(value)
    if p.is_absolute() or any(x in ("", ".", "..", ".git") for x in value.split("/")):
        raise ValueError("unsafe relative path")
    return p


def safe_file(root, name):
    p = root
    for part in relative(name).parts:
        p = p / part
        if p.is_symlink():
            raise ValueError("symlink refused")
    if not p.is_file():
        raise OSError("missing or non-regular file")
    return p


def load_manifest(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("manifest must be an object")
    files = data.get("files")
    if not isinstance(files, list) or not files:
        raise ValueError("empty or invalid file list")
    seen = set()
    for row in files:
        if not isinstance(row, dict):
            raise ValueError("manifest row must be an object")
        relative(row["path"])
        if row["path"] in seen:
            raise ValueError("duplicate manifest path")
        seen.add(row["path"])
        if type(row["bytes"]) is not int or row["bytes"] < 0:
            raise ValueError("invalid byte count")
        if not isinstance(row["sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]):
            raise ValueError("invalid sha256")
    md = [r for r in files if r["path"].endswith(".md")]
    distinct = len({r["sha256"] for r in md})
    totals = {"files_total": len(files), "total_bytes": sum(r["bytes"] for r in files),
              "md_total": len(md), "md_distinct": distinct,
              "md_internal_duplicates": len(md) - distinct}
    for key, count in totals.items():
        if key in data and (type(data[key]) is not int or data[key] != count):
            raise ValueError("inconsistent manifest total: " + key)
    return files


def source_mapping(path, files):
    if path is None:
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("files"), list):
        raise ValueError("invalid source mapping")
    known = {r["path"] for r in files}
    result = {}
    for row in data["files"]:
        if not isinstance(row, dict):
            raise ValueError("invalid source mapping row")
        name = row["path"]
        relative(name)
        relative(row["source_path"])
        if name not in known or name in result:
            raise ValueError("unknown or duplicate source mapping")
        result[name] = row["source_path"]
    return result


def verify(root, files, allow_relocated=False, source_root=None, mapping=None):
    root = root.resolve()
    if not root.is_dir():
        raise ValueError("repository root unavailable")
    mapping = mapping or {}
    results = []
    used = set()
    for expected in files:
        name = expected["path"]
        row = {"path": name, "snapshot_status": "missing", "source_status": "not_checked"}
        try:
            actual = digest(safe_file(root, name))
            row["snapshot_status"] = "verified" if actual == (expected["bytes"], expected["sha256"]) else "changed"
            if row["snapshot_status"] == "verified":
                used.add(name)
        except (OSError, ValueError):
            # Fail closed on permission errors, directories and symlinks.
            row["snapshot_status"] = "missing_or_unreadable"
        if name in mapping:
            if source_root is None:
                row["source_status"] = "unavailable"
            else:
                try:
                    actual = digest(safe_file(source_root.resolve(), mapping[name]))
                    row["source_status"] = "verified" if actual == (expected["bytes"], expected["sha256"]) else "mismatch"
                except (OSError, ValueError):
                    row["source_status"] = "unavailable"
        results.append(row)
    if allow_relocated:
        candidates = defaultdict(list)
        wanted = {(r["bytes"], r["sha256"]) for r, s in zip(files, results) if s["snapshot_status"] != "verified"}
        if wanted:
            for parent, dirs, names in os.walk(root, followlinks=False):
                dirs[:] = sorted(d for d in dirs if d != ".git" and not (Path(parent) / d).is_symlink())
                for name in sorted(names):
                    path = Path(parent) / name
                    rel = path.relative_to(root).as_posix()
                    if rel in used or path.is_symlink():
                        continue
                    try:
                        key = digest(safe_file(root, rel))
                        if key in wanted:
                            candidates[key].append(rel)
                    except (OSError, ValueError):
                        continue
            for expected, row in zip(files, results):
                if row["snapshot_status"] == "verified":
                    continue
                available = candidates[(expected["bytes"], expected["sha256"])]
                if available:
                    match = available.pop()
                    row.update(snapshot_status="relocated", matched_path=match)
                    used.add(match)
    snapshots = sum(r["snapshot_status"] in ("verified", "relocated") for r in results)
    sources = sum(r["source_status"] == "verified" for r in results)
    return {"files_total": len(files), "snapshot_verified": snapshots,
            "snapshot_failed": len(files) - snapshots,
            "source_verified": sources, "source_unverified": len(files) - sources,
            "source_mismatches": sum(r["source_status"] == "mismatch" for r in results),
            "source_unavailable": sum(r["source_status"] == "unavailable" for r in results),
            "creative_capital_completeness_certified": False, "files": results}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parent)
    parser.add_argument("--manifest", type=Path, default=HERE / "LUDIVINE-MANIFEST.json")
    parser.add_argument("--allow-relocated", action="store_true", help="accept distinct byte-identical file occurrences at other paths; does not authorize moving files")
    parser.add_argument("--source-map", type=Path, help="JSON files: [{path, source_path}]")
    parser.add_argument("--source-root", type=Path)
    parser.add_argument("--require-sources", action="store_true", help="exit 3 unless every snapshot entry has a verified source")
    parser.add_argument("--json", action="store_true", help="emit a per-file report on stdout")
    args = parser.parse_args(argv)
    try:
        files = load_manifest(args.manifest)
        erratum = None
        # The historical receipt is immutable. Its origin label is corrected by an additive erratum.
        if args.manifest.resolve() == (HERE / "LUDIVINE-MANIFEST.json").resolve():
            erratum = json.loads((HERE / "PROVENANCE.json").read_text(encoding="utf-8"))
            if digest(args.manifest)[1] != erratum["historical_manifest_sha256"]:
                raise ValueError("historical manifest fingerprint changed")
        if args.source_root is not None and args.source_map is None:
            raise ValueError("source-root requires an explicit source-map")
        mapping = source_mapping(args.source_map, files)
        if args.source_root is not None and args.source_root.resolve() == args.root.resolve():
            raise ValueError("the snapshot itself is not an independent source")
        report = verify(args.root, files, args.allow_relocated, args.source_root, mapping)
        report["manifest_sha256"] = digest(args.manifest)[1]
        if erratum is not None:
            report["corrected_origin"] = erratum["corrected_origin"]
            report["provenance_erratum_sha256"] = digest(HERE / "PROVENANCE.json")[1]
        if report["snapshot_failed"] or report["source_mismatches"]:
            code = 1
        elif args.require_sources and report["source_unverified"]:
            code = 3
        else:
            code = 0
        report["exit_code"] = code
        if args.json:
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            print(f"Snapshot: {report['snapshot_verified']}/{report['files_total']} verified; {report['snapshot_failed']} failed.")
            print(f"Sources: {report['source_verified']} verified; {report['source_unverified']} unverified; {report['source_mismatches']} mismatches.")
            print("Creative capital completeness: NOT CERTIFIED. See _meta/README.md and PROVENANCE.json.")
            for row in report["files"]:
                if row["snapshot_status"] not in ("verified", "relocated") or row["source_status"] in ("mismatch", "unavailable"):
                    print(json.dumps(row, ensure_ascii=False))
        return code
    except (OSError, ValueError, KeyError, TypeError) as error:
        print("Invalid or inaccessible verification input: " + str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
