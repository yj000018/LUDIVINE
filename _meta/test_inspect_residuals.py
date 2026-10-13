import array
import unittest
from inspect_residuals import embedded_payloads, group_end, classify_projection, pcm_statistics, lineage_keys


class ResidualTests(unittest.TestCase):
    def test_byte_exact_pdf_payload_with_nested_filename(self):
        pdf=b'%PDF-1.3\ncontent\n%%EOF'
        raw=b'{\\rtf1 {\\*\\scrivenerpdf {{\\*\\pdffilename source} '+pdf.hex().encode()+b'}}}'
        rows=embedded_payloads(raw)
        self.assertEqual(len(rows),1);self.assertEqual(rows[0]['bytes'],pdf)
        self.assertEqual(bytes.fromhex(raw[rows[0]['payload_start']:rows[0]['payload_end']].decode()),pdf)

    def test_image_hex_and_escaped_braces(self):
        png=b'\x89PNG\r\n\x1a\nbyte-preserved'
        raw=b'{\\rtf1 \\{escaped\\} {\\pict\\pngblip\n'+png.hex().encode()+b'}}'
        self.assertEqual(group_end(raw,0),len(raw))
        self.assertEqual(embedded_payloads(raw)[0]['bytes'],png)

    def test_incomplete_nonhex_unknown_and_binary_payloads_refused(self):
        for raw in [b'{\\pict',b'{\\pict nothex}',b'{\\pict 0000}',b'{\\pict\\bin3 abc}']:
            with self.subTest(raw=raw),self.assertRaises(ValueError):embedded_payloads(raw)

    def test_list_labels_do_not_hide_changed_words(self):
        raw=b'{\\rtf1 {\\listtext bullet} words}'
        self.assertEqual(classify_projection('same words','• same words',raw)['classification'],'list_labels_only')
        self.assertEqual(classify_projection('same words','• different words',raw)['classification'],'unresolved_lexical_difference')

    def test_silence_is_not_inferred_from_low_level_nonzero_audio(self):
        silent=array.array('f',[0,0,-0.0]).tobytes()
        self.assertEqual(pcm_statistics(silent)['nonzero_samples'],0)
        self.assertEqual(pcm_statistics(array.array('f',[0,0.000001]).tobytes())['nonzero_samples'],1)

    def test_invalid_or_nonfinite_pcm_refused(self):
        for data in [b'',b'bad',array.array('f',[float('nan')]).tobytes()]:
            with self.subTest(data=data),self.assertRaises(ValueError):pcm_statistics(data)

    def test_link_label_equivalence_does_not_hide_changed_prose(self):
        source='# Title\nOriginal words [[old link]]'
        labels='# New title\nOriginal words [[new link]]'
        revised='# New title\nDifferent words [[new link]]'
        self.assertEqual(lineage_keys(source)[2],lineage_keys(labels)[2])
        self.assertNotEqual(lineage_keys(source)[2],lineage_keys(revised)[2])


if __name__=='__main__':unittest.main()
