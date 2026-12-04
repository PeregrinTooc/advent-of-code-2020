import unittest

import solution


class solvePuzzle(unittest.TestCase):
    def setUp(self) -> None:
        self.input = solution.parseFile(filename="PuzzleInputTest.txt")


if __name__ == "__main__":
    unittest.main()
