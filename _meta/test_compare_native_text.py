from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).parent))
import compare_native_text as compare


class TextComparisonTests(unittest.TestCase):
    def test_unicode_and_whitespace_only_match(self):
        self.assertEqual(compare.status('cafe\u0301\ntexte','# Source\n café texte'),'normalized_substring_present')
        self.assertEqual(compare.status('original complet','original différent'),'not_present_as_normalized_substring')

    def test_empty_and_short_never_certify_authorship(self):
        self.assertEqual(compare.status(' \n','work'),'empty')
        self.assertEqual(compare.status('...','... repeated'),'short_unassessable')

    def test_frontmatter_is_not_used_as_working_content(self):
        text='---\ntitle: "native words"\n---\nOther body'
        self.assertEqual(compare.markdown_body(text),'\nOther body')
        self.assertEqual(compare.status('native words',compare.markdown_body(text)),'not_present_as_normalized_substring')

    def test_delimiters_inside_yaml_values_do_not_end_frontmatter(self):
        text='---\nrelated: ["--- LUDIVINE ---/EAU"]\ntitle: "Source"\n---\n# Source\nCorps'
        self.assertEqual(compare.markdown_body(text),'\n# Source\nCorps')

    def test_crlf_frontmatter_and_unclosed_frontmatter(self):
        text='---\r\ntitle: "x"\r\n---\r\nBody'
        self.assertEqual(compare.markdown_body(text),'\nBody')
        self.assertEqual(compare.markdown_body('---\ntitle: "x"'),'---\ntitle: "x"')


if __name__=='__main__':unittest.main()
