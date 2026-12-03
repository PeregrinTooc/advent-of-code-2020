import unittest
import solution

class solvePuzzle(unittest.TestCase):
    def setUp(self) -> None:
        self.input = solution.parseFile(filename='PuzzleInputTest.txt')
    def test_solve1(self) -> None:
        self.assertEqual(solution.solver(self.input).solve1(), 16) 
    def test_solve2(self) -> None:
        self.assertEqual(solution.solver(['rybryb']).solve2(), 32) 

if __name__ == '__main__':
    unittest.main()
