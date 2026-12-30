"""Known answers independent of the implementation; the starter should fail."""
import unittest
from pathlib import Path
from total import doubled_total


class SetupCheck(unittest.TestCase):
    def test_supplied_input(self):
        values = [int(line) for line in Path("input.txt").read_text().splitlines()]
        self.assertEqual(values, [2, 3, 7])
        self.assertEqual(doubled_total(values), 24)

    def test_empty(self):
        self.assertEqual(doubled_total([]), 0)

    def test_signed(self):
        self.assertEqual(doubled_total([-2, 5]), 6)


if __name__ == "__main__":
    unittest.main()
