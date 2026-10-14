import json
from pathlib import Path
import tempfile
import subprocess
import unittest
from unittest import mock
import preserve_native_archive as archive


class CoverageTests(unittest.TestCase):
    def test_complete_source_checksum_and_namespace_are_verified(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'source';(source/'Files/Data').mkdir(parents=True)
            rows=[('Files/Data/a',b'raw'),('Files/Data/docs.checksum',b'control')]
            for name,raw in rows:(source/name).write_bytes(raw)
            data=archive.archive_bytes(rows);(root/'a.zip').write_bytes(data)
            receipt=root/'receipt.json';receipt.write_text(json.dumps({'archive_path':'a.zip','archive_fingerprint':archive.fingerprint(data),'scope':'fixture','files':[{'path':name,**archive.fingerprint(raw)} for name,raw in rows]}))
            result=archive.verify(root,receipt,source)
            self.assertEqual(result['selected_source_coverage'],'data_namespace_and_entries_compared')
            self.assertEqual(result['source_checksum_status'],'included_and_entry_verified')
            self.assertFalse(result['creative_capital_completeness_certified'])

    def test_unreadable_descendant_cannot_certify_source_coverage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'source';hidden=source/'Files/Data/hidden';hidden.mkdir(parents=True)
            (source/'Files/Data/a').write_bytes(b'raw');(hidden/'omitted').write_bytes(b'private')
            data=archive.archive_bytes([('Files/Data/a',b'raw')]);(root/'a.zip').write_bytes(data)
            receipt=root/'receipt.json';receipt.write_text(json.dumps({'archive_path':'a.zip','archive_fingerprint':archive.fingerprint(data),'scope':'fixture','files':[{'path':'Files/Data/a',**archive.fingerprint(b'raw')}]}))
            import os
            original_scandir=os.scandir
            def deny_hidden(path):
                if Path(path)==hidden:raise PermissionError('fixture inaccessible directory')
                return original_scandir(path)
            with mock.patch('os.scandir',side_effect=deny_hidden):
                with self.assertRaises(PermissionError):archive.verify(root,receipt,source)

    def test_source_files_parent_symlink_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'source';source.mkdir();external=root/'external';(external/'Data').mkdir(parents=True)
            (external/'Data/a').write_bytes(b'raw');(source/'Files').symlink_to(external,target_is_directory=True)
            with self.assertRaisesRegex(ValueError,'symlink'):
                archive.collect_data_paths(source)

    def test_missing_data_directory_cannot_claim_checksum_absent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'source';source.mkdir();(source/'a').write_bytes(b'raw')
            data=archive.archive_bytes([('a',b'raw')]);(root/'a.zip').write_bytes(data)
            receipt=root/'receipt.json';receipt.write_text(json.dumps({'archive_path':'a.zip','archive_fingerprint':archive.fingerprint(data),'scope':'fixture','files':[{'path':'a',**archive.fingerprint(b'raw')}]}))
            with self.assertRaises((OSError,ValueError)):archive.verify(root,receipt,source)

    def test_missing_data_directory_does_not_become_empty_capture(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'Files').mkdir();(root/'project.scrivx').write_bytes(b'binder')
            (root/'Files/styles.xml').write_bytes(b'styles');(root/'Files/search.indexes').write_bytes(b'cache')
            self.assertTrue(callable(getattr(archive,'collect_source_paths',None)))
            with self.assertRaisesRegex(ValueError,'Data|directory'):
                archive.collect_source_paths(root)

    def test_private_capture_requires_effective_git_ignore(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve();subprocess.run(['git','init','-q',str(root)],check=True,capture_output=True)
            output=root/'.local-preservation/capture.zip'
            with self.assertRaisesRegex(ValueError,'ignored'):
                archive.require_private_output(root,output)
            (root/'.gitignore').write_text('.local-preservation/\n')
            archive.require_private_output(root,output)

    def test_checksum_is_part_of_selected_source_inventory(self):
        self.assertTrue(callable(getattr(archive,'collect_source_paths',None)))
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'Files/Data/UUID').mkdir(parents=True)
            for name,data in [('project.scrivx',b'binder'),('Files/styles.xml',b'styles'),('Files/search.indexes',b'cache'),('Files/Data/docs.checksum',b'checksums'),('Files/Data/UUID/content.rtf',b'raw')]:
                (root/name).write_bytes(data)
            names={str(p.relative_to(root)) for p in archive.collect_source_paths(root)}
            self.assertIn('Files/Data/docs.checksum',names)
            self.assertEqual(len(names),5)

    def test_legacy_archive_cannot_certify_missing_source_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'source';(source/'Files/Data').mkdir(parents=True)
            (source/'Files/Data/a').write_bytes(b'raw');(source/'Files/Data/docs.checksum').write_bytes(b'control')
            data=archive.archive_bytes([('Files/Data/a',b'raw')]);(root/'a.zip').write_bytes(data)
            receipt=root/'receipt.json';receipt.write_text(json.dumps({'archive_path':'a.zip','archive_fingerprint':archive.fingerprint(data),'scope':'fixture','files':[{'path':'Files/Data/a',**archive.fingerprint(b'raw')}]}))
            with self.assertRaisesRegex(ValueError,'coverage|checksum'):
                archive.verify(root,receipt,source)

    def test_legacy_archive_without_source_reports_coverage_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);data=archive.archive_bytes([('Files/Data/a',b'raw')]);(root/'a.zip').write_bytes(data)
            receipt=root/'receipt.json';receipt.write_text(json.dumps({'archive_path':'a.zip','archive_fingerprint':archive.fingerprint(data),'scope':'fixture','files':[{'path':'Files/Data/a',**archive.fingerprint(b'raw')}]}))
            result=archive.verify(root,receipt)
            self.assertEqual(result.get('selected_source_coverage'),'not_checked')
            self.assertEqual(result.get('source_checksum_status'),'not_in_archive_source_presence_unverified')

    def test_new_raw_capture_in_tracked_layer_is_refused_before_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'_meta').mkdir();source=root/'source';source.mkdir()
            with self.assertRaisesRegex(ValueError,'ignored|private|local'):
                archive.build(root,source,root/'_meta/new.json',root/'_recovery/raw.zip')
            self.assertFalse((root/'_recovery/raw.zip').exists())


if __name__=='__main__':unittest.main()
