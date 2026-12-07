"""Release projection regressions: editorial edits must fail closed."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import bilingual_release as r


class ReleaseOverlayTests(unittest.TestCase):
    fields = dict(edition="1.3.0", previous_edition="1.2.15", n="20",
                  date="7 December 2026", author="chrsdme", license="MIT",
                  year="2026", wiki="https://example.org/", changelog_anchor="e20-modificari-de-la-editia-1215-la-130")

    def test_cover_fields_only(self):
        old = b"# Titlu\n\n*Editia 1.2.15 | 7 decembrie 2026 | Autor: chrsdme | Licenta: MIT*\n\nBody.\n"
        new = old.replace(b"1.2.15", b"1.3.0")
        en = "# Title\n\n*Edition 1.2.15 | 7 December 2026 | Author: chrsdme | Licence: MIT*\n\nBody.\n"
        output = r.project_metadata("BOOK-0002", old, new, en, self.fields)
        self.assertIn(b"Edition 1.3.0", output)
        self.assertTrue(output.endswith(b"Body.\n"))
        with self.assertRaises(ValueError):
            r.project_metadata("BOOK-0002", old, new.replace(b"Body.", b"Changed."), en, self.fields)
        with self.assertRaises(ValueError):
            r.project_metadata("BOOK-0003", old, new, en, self.fields)

    def test_release_history_is_whitelisted(self):
        item = {"id":"BOOK-0277", "path":"fragments/BOOK-0277-release-changelog.md",
                "heading_level":2, "title_at_migration":"Release changelog"}
        source = ("\n## E.20. Modificari de la editia 1.2.15 la 1.3.0\n\n"
                  "- **Origine:** commitul \x60123456789abc\x60; mesaj: bilingual publication.\n"
                  "- Publicare si verificari: modificari ale instrumentelor si pipeline-ului.\n"
                  + r.NOTE + "\n\n").encode()
        self.assertIn(b"Changes from edition 1.2.15 to 1.3.0", r.generated_history(item, source))
        with self.assertRaises(ValueError):
            r.generated_history(item, source.replace(b"Publicare si verificari", b"Changed"))

    def test_generated_date(self):
        text = '\n'.join(f'{k}: "{v}"' for k,v in
            dict(edition="1.3.0", previous_edition="1.2.15",
                 date="7 decembrie 2026", changelog_anchor="e20-modificari-de-la-editia-1215-la-130",
                 author="chrsdme", license="MIT", wiki="https://example.org/").items())
        self.assertEqual(r.release_fields(text)["date"], "7 December 2026")
