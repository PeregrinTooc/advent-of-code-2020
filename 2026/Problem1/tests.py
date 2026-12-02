import unittest
import solution



class getResults(unittest.TestCase):
    pass


class solvePuzzle(unittest.TestCase):
    def setUp(self) -> None:
        self.input = solution.parseFile(filename='PuzzleInputTest.txt')
        self.solver = solution.solver(self.input)
    def test_solve(self):
        self.assertEqual(self.solver.solve1(), 186276)


if __name__ == '__main__':
    unittest.main()
