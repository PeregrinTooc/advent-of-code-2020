import unittest

from .solution import solver


class solvePuzzle(unittest.TestCase):
    def test_no_square(self):
        cases = [["..", ".."]]
        for grid in cases:
            with self.subTest(grid=grid):
                self.assertEqual(solver(grid).solve1(), 0)

    def test_one_square(self):
        cases = [
            ["##", "##"],
            ["#...#", ".....", ".....", ".....", "#...#"],
            [".#..#", ".....", ".....", ".#..#", "....."],
        ]
        for grid in cases:
            with self.subTest(grid=grid):
                self.assertEqual(solver(grid).solve1(), 1)


if __name__ == "__main__":
    unittest.main()
