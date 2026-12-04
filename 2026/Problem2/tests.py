import unittest

from .solution import solver, parseFile


class solvePuzzle(unittest.TestCase):
    def setUp(self) -> None:
        self.input = parseFile(filename="PuzzleInputTest.txt")

    def test_solve1(self) -> None:
        self.assertEqual(solver(self.input).solve1(), 16)

    def test_solve2(self) -> None:
        self.assertEqual(solver(["rybryb"]).solve2(), 32)


if __name__ == "__main__":
    unittest.main()
