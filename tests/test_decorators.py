import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.decorators import count_calls, retry


class TestDecorators(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def f():
            return 1

        f()
        f()
        self.assertEqual(f.call_count, 2)

    def test_retry(self):
        attempts = {"n": 0}

        @retry(times=3)
        def unstable():
            attempts["n"] += 1
            if attempts["n"] < 3:
                raise ValueError("fail")
            return "ok"

        self.assertEqual(unstable(), "ok")
        self.assertEqual(attempts["n"], 3)


if __name__ == "__main__":
    unittest.main()