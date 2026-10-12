"""Synthetic failure fixtures only; no original corpus file is edited."""
import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("verify", Path(__file__).with_name("verify.py"))
verify = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verify)


class VerificationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "vault"
        self.root.mkdir()
        self.sources = self.base / "sources"
        self.sources.mkdir()
        self.payload = b"original\x00\xff\r\n"
        self.files = [self.row("écriture/a.bin", self.payload)]
        self.put(self.root, self.files[0]["path"], self.payload)
        self.manifest = self.base / "manifest.json"
        self.save()

    def row(self, name, data):
        return {"path": name, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}

    def put(self, root, name, data):
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        return p

    def save(self, **extra):
        self.manifest.write_text(json.dumps({"files": self.files, **extra}))

    def run_cli(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            code = verify.main(["--root", str(self.root), "--manifest", str(self.manifest), "--json", *args])
        return code, json.loads(out.getvalue()) if out.getvalue() else None

    def source_args(self, exists=True, payload=None):
        self.map = self.base / "map.json"
        self.map.write_text(json.dumps({"files": [{"path": self.files[0]["path"], "source_path": "export/a.bin"}]}))
        if exists:
            self.put(self.sources, "export/a.bin", self.payload if payload is None else payload)
        return ["--source-map", str(self.map), "--source-root", str(self.sources)]

    def test_binary_and_unicode_bytes_read_only(self):
        before = {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        code, result = self.run_cli()
        self.assertEqual(code, 0)
        self.assertEqual(result["snapshot_verified"], 1)
        self.assertEqual(result["source_verified"], 0)
        self.assertFalse(result["creative_capital_completeness_certified"])
        self.assertEqual(before, {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_changed_same_size_fails(self):
        self.put(self.root, self.files[0]["path"], b"X" * len(self.payload))
        self.assertEqual(self.run_cli()[0], 1)

    def test_missing_fails(self):
        (self.root / self.files[0]["path"]).unlink()
        self.assertEqual(self.run_cli()[0], 1)

    def test_directory_fails(self):
        p = self.root / self.files[0]["path"]
        p.unlink()
        p.mkdir()
        self.assertEqual(self.run_cli()[0], 1)

    def test_move_strict_fails_optional_relocation_succeeds(self):
        (self.root / self.files[0]["path"]).rename(self.root / "moved.bin")
        self.assertEqual(self.run_cli()[0], 1)
        code, r = self.run_cli("--allow-relocated")
        self.assertEqual(code, 0)
        self.assertEqual(r["files"][0]["snapshot_status"], "relocated")

    def test_duplicate_occurrences_cannot_share_one_copy(self):
        self.files.append(self.row("second.bin", self.payload))
        self.save()
        code, r = self.run_cli("--allow-relocated")
        self.assertEqual(code, 1)
        self.assertEqual(r["snapshot_verified"], 1)
        self.put(self.root, "third.bin", self.payload)
        self.assertEqual(self.run_cli("--allow-relocated")[0], 0)

    def test_multiple_relocated_occurrences_require_multiple_files(self):
        self.files.append(self.row("second.bin", self.payload))
        self.save()
        (self.root / self.files[0]["path"]).rename(self.root / "moved.bin")
        self.assertEqual(self.run_cli("--allow-relocated")[0], 1)
        self.put(self.root, "moved2.bin", self.payload)
        self.assertEqual(self.run_cli("--allow-relocated")[0], 0)

    def test_git_objects_do_not_count_as_relocated_payload(self):
        (self.root / self.files[0]["path"]).unlink()
        self.put(self.root, ".git/objects/copy", self.payload)
        self.assertEqual(self.run_cli("--allow-relocated")[0], 1)

    def test_symlink_and_parent_symlink_fail(self):
        args = self.source_args()
        p = self.root / self.files[0]["path"]
        p.unlink()
        p.symlink_to(self.sources / "export/a.bin")
        self.assertEqual(self.run_cli("--allow-relocated")[0], 1)
        p.unlink()
        p.parent.rmdir()
        p.parent.symlink_to(self.sources / "export", target_is_directory=True)
        self.assertEqual(self.run_cli()[0], 1)

    def test_path_traversal_absolute_noncanonical_and_git_refused(self):
        for name in ["../a", "/a", "x/../a", "./a", "x//a", ".git/a", "x\\a"]:
            with self.subTest(name=name):
                self.files[0]["path"] = name
                self.save()
                self.assertEqual(self.run_cli()[0], 2)

    def test_malformed_manifest_and_totals(self):
        for value in ["invalid JSON", "[]", '{"files": []}', '{"files": [null]}']:
            self.manifest.write_text(value)
            self.assertEqual(self.run_cli()[0], 2)
        self.save(files_total=999)
        self.assertEqual(self.run_cli()[0], 2)
        self.save(total_bytes=0)
        self.assertEqual(self.run_cli()[0], 2)

    def test_duplicate_path_and_invalid_hash_size(self):
        self.files.append(self.files[0].copy())
        self.save()
        self.assertEqual(self.run_cli()[0], 2)
        self.files.pop()
        for key, value in [("sha256", "not-a-hash"), ("bytes", -1), ("bytes", True)]:
            self.files = [self.row("a.bin", self.payload)]
            self.files[0][key] = value
            self.save()
            self.assertEqual(self.run_cli()[0], 2)

    def test_require_sources_without_sources_returns_3(self):
        self.assertEqual(self.run_cli("--require-sources")[0], 3)

    def test_verified_source(self):
        code, r = self.run_cli(*self.source_args(), "--require-sources")
        self.assertEqual(code, 0)
        self.assertEqual(r["source_verified"], 1)

    def test_source_mismatch_fails_even_without_require(self):
        self.assertEqual(self.run_cli(*self.source_args(payload=b"altered"))[0], 1)

    def test_missing_source_is_unavailable_and_strict_returns_3(self):
        args = self.source_args(exists=False)
        code, r = self.run_cli(*args)
        self.assertEqual(code, 0)
        self.assertEqual(r["source_unavailable"], 1)
        self.assertEqual(self.run_cli(*args, "--require-sources")[0], 3)

    def test_source_symlink_and_escape_refused(self):
        args = self.source_args(exists=False)
        self.put(self.base, "outside.bin", self.payload)
        p = self.sources / "export/a.bin"
        p.parent.mkdir()
        p.symlink_to(self.base / "outside.bin")
        self.assertEqual(self.run_cli(*args)[1]["source_unavailable"], 1)
        self.map.write_text(json.dumps({"files": [{"path": self.files[0]["path"], "source_path": "../outside.bin"}]}))
        self.assertEqual(self.run_cli(*args)[0], 2)

    def test_unknown_duplicate_source_mapping_and_self_source_refused(self):
        args = self.source_args()
        args[-1] = str(self.root)
        self.assertEqual(self.run_cli(*args)[0], 2)
        self.map.write_text(json.dumps({"files": [{"path": "unknown", "source_path": "a"}]}))
        self.assertEqual(self.run_cli("--source-map", str(self.map))[0], 2)
        r = {"path": self.files[0]["path"], "source_path": "a"}
        self.map.write_text(json.dumps({"files": [r, r]}))
        self.assertEqual(self.run_cli("--source-map", str(self.map))[0], 2)

    def test_unreadable_file_fails_closed(self):
        from unittest.mock import patch
        with patch.object(verify, "digest", side_effect=PermissionError("fixture")):
            self.assertEqual(verify.verify(self.root, self.files)["snapshot_failed"], 1)

    def test_missing_manifest_or_root_returns_2(self):
        self.assertEqual(self.run_cli("--root", str(self.base / "absent"))[0], 2)
        self.manifest.unlink()
        self.assertEqual(self.run_cli()[0], 2)

    def test_historical_manifest_fingerprint_mismatch_returns_2(self):
        from unittest.mock import patch
        here = self.base / "meta"
        here.mkdir()
        baseline = here / "LUDIVINE-MANIFEST.json"
        baseline.write_bytes(self.manifest.read_bytes())
        (here / "PROVENANCE.json").write_text(json.dumps({"historical_manifest_sha256": "0" * 64}))
        with patch.object(verify, "HERE", here):
            self.assertEqual(self.run_cli("--manifest", str(baseline))[0], 2)


if __name__ == "__main__":
    unittest.main()
