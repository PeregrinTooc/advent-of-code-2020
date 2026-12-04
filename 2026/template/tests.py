import unittest

from .solution import solver, parseFile


class solvePuzzle(unittest.TestCase):
    def setUp(self) -> None:
        self.input = parseFile(filename="PuzzleInputTest.txt")


if __name__ == "__main__":
    unittest.main()
