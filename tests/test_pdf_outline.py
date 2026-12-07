import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from build import outline_key, match_outline_key


class OutlineMatchingTests(unittest.TestCase):
    def test_line_wrap_and_soft_hyphen(self):
        self.assertEqual(outline_key("Part I. Verifi\u00adable\n systems"),
                         outline_key("Part I. Verifiable systems"))

    def test_unique_truncated_title(self):
        target = outline_key("Appendix A. Glossary: from basic vocabulary to agentic architectures")
        prefix = outline_key("Appendix A. Glossary: from basic vocabulary")
        self.assertEqual(match_outline_key(target, {prefix}), prefix)

    def test_ambiguous_or_short_prefix_refused(self):
        prefix = outline_key("Part I. A sufficiently long common title")
        self.assertIsNone(match_outline_key(prefix, {prefix+"one", prefix+"two"}))
        self.assertIsNone(match_outline_key("parti", {"partifoundations"}))

    def test_exact_match_takes_precedence(self):
        self.assertEqual(match_outline_key("example", {"example", "examplelong"}), "example")
