import unittest

from .solution import solver, parseFile


class getResults(unittest.TestCase):
    pass


class solvePuzzle(unittest.TestCase):
    def setUp(self) -> None:
        self.input = parseFile(filename="PuzzleInputTest.txt")
        self.solver = solver(self.input)

    def test_solve1(self):
        self.assertEqual(self.solver.solve1(), 186276)

    def test_solve2(self):
        self.assertEqual(self.solver.solve2(), 193050)


if __name__ == "__main__":
    unittest.main()
