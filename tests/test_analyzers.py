import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer


class TestRecipe(unittest.TestCase):
    def test_call_len_history(self):
        recipe = Recipe(["beef", "carrot"])
        recipe(create_slicer(1.0))

        self.assertEqual(len(recipe), 2)
        self.assertEqual(recipe.history(), ["slicer"])
        self.assertIn("beef_sliced_1.0mm", recipe.ingredients)

    def test_empty_str(self):
        self.assertEqual(str(Recipe([])), "Recipe(Пусто)")


if __name__ == "__main__":
    unittest.main()