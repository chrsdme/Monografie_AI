import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import archive_en as a


class EnglishArchiveTests(unittest.TestCase):
    def test_immutable_bytes_and_pair_metadata(self):
        with tempfile.TemporaryDirectory() as folder:
            repo = Path(folder)
            docs = repo/"docs"
            docs.mkdir()
            (docs/"README.md").write_text("# Archives\n\n<!-- ARCHIVE:START -->\nRO history\n<!-- ARCHIVE:END -->\n")
            rendered = repo/"rendered.pdf"
            original = b"%PDF" + b"x"*60000
            rendered.write_bytes(original)
            historical = a.archive(repo, rendered, "1.3.0", "a"*64)
            meta = json.loads((docs/a.META).read_text())
            self.assertEqual(meta["pdf_sha256"], hashlib.sha256(original).hexdigest())
            self.assertEqual(meta["edition"], "1.3.0")
            self.assertIn("RO history", (docs/"README.md").read_text())
            rendered.write_bytes(b"%PDF" + b"y"*60000)
            a.archive(repo, rendered, "1.3.0", "a"*64)
            self.assertEqual(rendered.read_bytes(), original)
            self.assertEqual(historical.read_bytes(), original)
            with self.assertRaises(ValueError):
                a.archive(repo, rendered, "1.3.0", "b"*64)
            self.assertEqual(historical.read_bytes(), original)

    def test_fingerprint_includes_figures(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            md = path/"book.md"
            md.write_text("English")
            fig = path/"f.svg"
            fig.write_text("<svg/>")
            first = a.fingerprint(md, path)
            fig.write_text("<svg><text>New</text></svg>")
            self.assertNotEqual(first, a.fingerprint(md, path))
