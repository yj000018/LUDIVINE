import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).parent))
import recover_native_references as refs


class ReferenceTests(unittest.TestCase):
    def test_selects_working_text_gaps_and_decoder_differences(self):
        report={'files':[{'uuid':'A','components':[{'comparison':'not_present_as_normalized_substring'}]},
                         {'uuid':'B','components':[{'comparison':'normalized_substring_present','native_cache_comparison':'normalized_difference'}]},
                         {'uuid':'C','components':[{'comparison':'normalized_substring_present','native_cache_comparison':'normalized_agreement'}]}]}
        self.assertEqual([n['uuid'] for n in refs.selected_nodes(report)],['A','B'])

    def test_collision_nodes_stay_in_separate_versioned_layer(self):
        report={'files':[{'uuid':refs.UUIDS[0],'components':[{'comparison':'not_present_as_normalized_substring'}]}]}
        self.assertEqual(refs.selected_nodes(report),[])

    def test_tampered_source_and_projection_rejected(self):
        import hashlib
        component={'source_sha256':hashlib.sha256(b'raw').hexdigest(),'plain_sha256':hashlib.sha256(b'plain').hexdigest()}
        refs.validate_projection(b'raw',b'plain',component)
        with self.assertRaises(ValueError):refs.validate_projection(b'changed',b'plain',component)
        with self.assertRaises(ValueError):refs.validate_projection(b'raw',b'changed',component)

    def test_reference_output_cannot_escape_recovery_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            refs.valid_target(root,root/'_recovery/new')
            with self.assertRaises(ValueError):refs.valid_target(root,root/'works')


if __name__=='__main__':unittest.main()
