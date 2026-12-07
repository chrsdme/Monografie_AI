import json
from pathlib import Path
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import bilingual as b


class BilingualTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.book = self.repo / b.BOOK
        self.en = self.book / 'en'
        (self.book / 'fragments').mkdir(parents=True)
        (self.en / 'fragments').mkdir(parents=True)
        self.ro_data = b'### 1.1. Exemplu\n\nText [S99, S100].\n\n'
        self.en_data = b'### 1.1. Example\n\nText [S99, S100].\n\n'
        self.source = self.book / 'fragments/BOOK-0001.md'
        self.target = self.en / 'fragments/BOOK-0001.md'
        self.source.write_bytes(self.ro_data)
        self.target.write_bytes(self.en_data)
        (self.repo / b.MASTER).write_bytes(self.ro_data)
        self.manifest = {'schema_version': 1, 'source': b.MASTER,
                         'last_generated_sha256': b.digest(self.ro_data),
                         'fragments': [{'id': 'BOOK-0001', 'path': 'fragments/BOOK-0001.md', 'heading_level': 3}]}
        (self.book / 'manifest.json').write_text(json.dumps(self.manifest))
        self.registry = {'schema_version': 1, 'language': 'en', 'source_language': 'ro',
                         'source_manifest': 'content/book/manifest.json',
                         'translations': {'BOOK-0001': {'path': 'fragments/BOOK-0001.md',
                         'source_sha256': b.digest(self.ro_data), 'translation_sha256': b.digest(self.en_data), 'status': 'draft'}}}
        self.save_registry()

    def save_registry(self):
        (self.en / 'manifest.json').write_text(json.dumps(self.registry))

    def invoke(self, *args):
        with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            return b.main(['--repo', str(self.repo), *args])

    def test_release_heading_with_leading_blank_line(self):
        self.assertEqual(b.structural_errors(
            '\n## E.18. Modificari\n\nText.',
            '\n## E.18. Changes\n\nText.', 2), [])
        self.assertIn('heading level mismatch', b.structural_errors(
            '\n## E.18. Modificari\n', '\n### E.18. Changes\n', 2))

    def test_draft_requires_opt_in(self):
        self.assertEqual(self.invoke('status'), 0)
        self.assertEqual(self.invoke('check'), 1)
        self.assertEqual(self.invoke('check', '--allow-draft'), 0)
        self.assertEqual(self.invoke('assemble', '--allow-draft', '--output', 'preview.md'), 0)
        self.assertEqual((self.repo / '.studio-local/preview.md').read_bytes(), self.en_data)

    def test_missing_and_unknown_ids(self):
        record = self.registry['translations'].pop('BOOK-0001')
        self.save_registry()
        self.assertEqual(self.invoke('status'), 0)
        self.assertEqual(self.invoke('check', '--allow-draft'), 1)
        self.registry['translations']['BOOK-0002'] = record
        self.save_registry()
        self.assertEqual(self.invoke('status'), 1)

    def test_source_change_detected_even_after_ro_reconciliation(self):
        new = self.ro_data + b'New text.\n'
        self.source.write_bytes(new)
        (self.repo / b.MASTER).write_bytes(new)
        self.manifest['last_generated_sha256'] = b.digest(new)
        (self.book / 'manifest.json').write_text(json.dumps(self.manifest))
        report, _ = b.inspect(self.repo)
        self.assertTrue(any('Romanian source changed' in e for e in report['errors']))

    def test_translation_change_and_citation_loss(self):
        new = self.en_data.replace(b'S99, S100', b'S99')
        self.target.write_bytes(new)
        self.assertEqual(self.invoke('status'), 1)
        self.registry['translations']['BOOK-0001']['translation_sha256'] = b.digest(new)
        self.save_registry()
        report, _ = b.inspect(self.repo)
        self.assertTrue(any('citation ID mismatch' in e for e in report['errors']))

    def test_output_escape_and_ro_protection(self):
        self.assertEqual(self.invoke('assemble', '--allow-draft', '--output', '../' + b.MASTER), 1)
        self.assertEqual((self.repo / b.MASTER).read_bytes(), self.ro_data)

    def test_reviewed_and_master_conflict(self):
        self.registry['translations']['BOOK-0001']['status'] = 'reviewed'
        self.save_registry()
        self.assertEqual(self.invoke('check'), 0)
        (self.repo / b.MASTER).write_bytes(b'diverged')
        self.assertEqual(self.invoke('status'), 1)
