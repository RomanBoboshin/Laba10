import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
)


class TestFactories(unittest.TestCase):
    def test_slicer(self):
        self.assertEqual(
            create_slicer(2.0)(["carrot"]),
            ["carrot_sliced_2.0mm"],
        )

    def test_marinator(self):
        self.assertEqual(
            create_marinator("soy_sauce")(["beef"]),
            ["beef_in_soy_sauce"],
        )

    def test_heater(self):
        self.assertEqual(
            create_heater(180)(["potato"]),
            ["potato_heated_180C"],
        )

    def test_pipeline(self):
        op = create_pipeline([create_slicer(1.0), create_marinator("wine")])
        self.assertEqual(op(["beef"]), ["beef_sliced_1.0mm_in_wine"])


if __name__ == "__main__":
    unittest.main()