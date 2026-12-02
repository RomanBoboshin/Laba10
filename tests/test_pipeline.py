import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.pipeline import CookingPipeline
from recipecli.factories import create_slicer, create_marinator


class TestPipeline(unittest.TestCase):
    def test_process(self):
        pipeline = CookingPipeline([create_slicer(1.0), create_marinator("wine")])
        result = pipeline.process(["beef"])
        self.assertEqual(result, ["beef_sliced_1.0mm_in_wine"])

    def test_len_iter(self):
        pipeline = CookingPipeline([create_slicer(1.0), create_marinator("wine")])
        self.assertEqual(len(pipeline), 2)
        self.assertEqual(len(list(pipeline)), 2)


if __name__ == "__main__":
    unittest.main()