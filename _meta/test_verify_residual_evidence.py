from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import verify_residual_evidence as verify
from recover_collisions import fingerprint


class EvidenceTests(unittest.TestCase):
    def test_byte_changed_target_fails(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(verify,'ROOT',Path(tmp)):
            p=Path(tmp)/'note.md';p.write_bytes(b'original')
            expected=fingerprint(b'original')
            self.assertEqual(verify.verified_file('note.md',expected),'original')
            p.write_bytes(b'revision')
            with self.assertRaises(ValueError):verify.verified_file('note.md',expected)

    def test_missing_target_fails(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(verify,'ROOT',Path(tmp)):
            with self.assertRaises(ValueError):verify.verified_file('missing.md',fingerprint(b''))

    def test_path_escape_fails_before_read(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(verify,'ROOT',Path(tmp)):
            with self.assertRaises(ValueError):verify.verified_file('../outside.md',fingerprint(b''))


if __name__=='__main__':unittest.main()
