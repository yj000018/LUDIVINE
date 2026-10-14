import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile
sys.path.insert(0,str(Path(__file__).parent))
import preserve_native_archive as archive


class NativeArchiveTests(unittest.TestCase):
    def test_deterministic_byte_preserving_unicode_archive(self):
        rows=[('Files/Data/UUID/content.rtf',b'\x00\xffsource'),('Files/Data/UUID/été.txt','été'.encode())]
        a=archive.archive_bytes(rows);self.assertEqual(a,archive.archive_bytes(rows))
        with zipfile.ZipFile(io.BytesIO(a)) as z:
            for name,data in rows:self.assertEqual(z.read(name),data)

    def test_traversal_and_duplicate_members_refused(self):
        for name in ['../x','/x','.git/x','x\\y']:
            with self.subTest(name=name),self.assertRaises(ValueError):archive.archive_bytes([(name,b'x')])
        with self.assertRaises(ValueError):archive.archive_bytes([('a',b'x'),('a',b'y')])

    def test_archive_corruption_and_missing_member_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo=Path(tmp);a=archive.archive_bytes([('a',b'raw')]);(repo/'a.zip').write_bytes(a)
            receipt={'archive_path':'a.zip','archive_fingerprint':archive.fingerprint(a),'scope':'fixture','files':[{'path':'a',**archive.fingerprint(b'raw')}]}
            p=repo/'receipt.json';p.write_text(json.dumps(receipt));self.assertEqual(archive.verify(repo,p)['native_source_files'],1)
            (repo/'a.zip').write_bytes(b'changed')
            with self.assertRaises(ValueError):archive.verify(repo,p)
            (repo/'a.zip').write_bytes(a);receipt['files'].append({'path':'missing',**archive.fingerprint(b'')});p.write_text(json.dumps(receipt))
            with self.assertRaises(ValueError):archive.verify(repo,p)

    def test_source_change_detected_without_replacing_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo=Path(tmp);src=repo/'source';(src/'Files/Data').mkdir(parents=True);(src/'a').write_bytes(b'raw');a=archive.archive_bytes([('a',b'raw')]);(repo/'a.zip').write_bytes(a)
            p=repo/'receipt.json';p.write_text(json.dumps({'archive_path':'a.zip','archive_fingerprint':archive.fingerprint(a),'scope':'fixture','files':[{'path':'a',**archive.fingerprint(b'raw')}]}))
            archive.verify(repo,p,src);(src/'a').write_bytes(b'new')
            with self.assertRaises(ValueError):archive.verify(repo,p,src)
            self.assertEqual((repo/'a.zip').read_bytes(),a)


if __name__=='__main__':unittest.main()
