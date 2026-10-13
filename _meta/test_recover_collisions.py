import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec=importlib.util.spec_from_file_location('recover',Path(__file__).with_name('recover_collisions.py'))
recover=importlib.util.module_from_spec(spec)
spec.loader.exec_module(recover)


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.repo=Path(self.temp.name)/'repo';self.repo.mkdir()
        self.output=self.repo/'_recovery/collisions'
        self.roots={};self.expected={}
        for version in ['2019','2026']:
            root=Path(self.temp.name)/version;root.mkdir();self.roots[version]=root
            body='<ScrivenerProject Identifier="test"><Binder>'
            for i,uuid in enumerate(recover.UUIDS):
                body+=f'<BinderItem UUID="{uuid}" Type="Text"><Title>{"Pitch" if i>1 else "Trous noirs"}</Title></BinderItem>'
                folder=root/'Files/Data'/uuid;folder.mkdir(parents=True)
                (folder/'content.rtf').write_bytes(b'{\\rtf1 '+version.encode()+b' distinct '+uuid.encode()+b'}')
                (folder/'synopsis.txt').write_bytes(('été '+uuid).encode())
            body+='</Binder></ScrivenerProject>';data=body.encode();(root/'project.scrivx').write_bytes(data)
            self.expected[version]=hashlib.sha256(data).hexdigest()
        self.renderer=lambda b: b.decode().encode('utf-8')

    def build(self):return recover.build(self.repo,self.output,self.roots,self.expected,self.renderer)

    def test_four_uuid_variants_separate_and_sources_unchanged(self):
        before={str(p):p.read_bytes() for r in self.roots.values() for p in r.rglob('*') if p.is_file()}
        result=self.build();self.assertEqual(result['variants'],8)
        self.assertEqual(result['source_copies'],16)
        for uuid in recover.UUIDS:
            for version in ['2019','2026']:
                self.assertTrue((self.output/uuid/version/'README.md').is_file())
        self.assertEqual(before,{str(p):p.read_bytes() for r in self.roots.values() for p in r.rglob('*') if p.is_file()})

    def test_idempotent_rerun(self):
        first=self.build();before={str(p):p.stat().st_mtime_ns for p in self.output.rglob('*') if p.is_file()}
        second=self.build();self.assertEqual(first,second)
        self.assertEqual(before,{str(p):p.stat().st_mtime_ns for p in self.output.rglob('*') if p.is_file()})

    def test_raw_artifact_alteration_fails(self):
        self.build();p=self.output/recover.UUIDS[0]/'2026/source/content.rtf';p.write_bytes(b'changed')
        with self.assertRaises(ValueError):recover.verify(self.repo,self.output,renderer=self.renderer)

    def test_readable_projection_alteration_fails(self):
        self.build();p=self.output/recover.UUIDS[0]/'2026/readable/content.txt';p.write_bytes(b'changed')
        with self.assertRaises(ValueError):recover.verify(self.repo,self.output,renderer=self.renderer)

    def test_source_change_fails_recheck_without_overwriting(self):
        self.build();p=self.roots['2026']/'Files/Data'/recover.UUIDS[0]/'content.rtf';p.write_bytes(b'changed')
        with self.assertRaises(ValueError):self.build()
        self.assertNotEqual((self.output/recover.UUIDS[0]/'2026/source/content.rtf').read_bytes(),b'changed')

    def test_missing_source_uuid_fails_before_output(self):
        root=self.roots['2026'];data=(root/'project.scrivx').read_bytes().replace(recover.UUIDS[0].encode(),b'unknown')
        (root/'project.scrivx').write_bytes(data);self.expected['2026']=hashlib.sha256(data).hexdigest()
        with self.assertRaises(ValueError):self.build()
        self.assertFalse(self.output.exists())

    def test_source_binder_change_fails(self):
        (self.roots['2026']/'project.scrivx').write_bytes(b'changed')
        with self.assertRaises(ValueError):self.build()
        self.assertFalse(self.output.exists())

    def test_existing_different_file_never_overwritten(self):
        p=self.repo/'kept';p.write_bytes(b'original')
        with self.assertRaises(ValueError):recover.write_once(p,b'new')
        self.assertEqual(p.read_bytes(),b'original')

    def test_path_escape_and_symlink_refused(self):
        with self.assertRaises(ValueError):recover.build(self.repo,self.repo.parent/'escape',self.roots,self.expected,self.renderer)
        p=self.repo/'link';p.symlink_to(self.roots['2026']/'project.scrivx')
        with self.assertRaises(ValueError):recover.read_stable(p)

    def test_output_parent_symlink_cannot_create_external_files(self):
        external=self.repo/'external';external.mkdir()
        link=self.repo/'alias';link.symlink_to(external,target_is_directory=True)
        with self.assertRaises(ValueError):recover.write_once(link/'newdir/file',b'new')
        self.assertFalse((external/'newdir').exists())

    def test_private_key_quarantined_before_output(self):
        p=self.roots['2026']/'Files/Data'/recover.UUIDS[0]/'synopsis.txt';p.write_bytes(b'-----BEGIN PRIVATE KEY-----')
        with self.assertRaises(ValueError):self.build()
        self.assertFalse(self.output.exists())

    def test_fenced_source_text_remains_literal(self):
        text='α\n```\n# Title\n';f=recover.fence(text)
        self.assertTrue(f.startswith('````text\n'));self.assertIn(text,f)

    @unittest.skipUnless(Path('/usr/bin/textutil').exists(),'native macOS renderer required')
    def test_native_unicode_rendering(self):
        data=b"{\\rtf1\\ansi\\ansicpg1252 caf\\'e9 \\u9731?\\par fin}"
        result=recover.render_rtf(data).decode('utf-8')
        self.assertIn('café',result);self.assertIn('☃',result);self.assertIn('fin',result)


if __name__=='__main__':unittest.main()
