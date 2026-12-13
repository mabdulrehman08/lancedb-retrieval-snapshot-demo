from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from demo import run


class SnapshotRetrievalTest(unittest.TestCase):
    def test_pinned_and_current_versions_retrieve_different_source_text(self):
        with TemporaryDirectory() as path:
            baseline, current = run(Path(path))
        self.assertLess(baseline[0], current[0])
        self.assertEqual(baseline[1], ("eligibility", "Income cap: $60,000"))
        self.assertEqual(current[1], ("eligibility", "Income cap: $75,000"))
