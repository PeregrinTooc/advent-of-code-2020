import unittest
import solution



class getResults(unittest.TestCase):
    pass


class solvePuzzle(unittest.TestCase):
    def setUp(self) -> None:
        self.input = solution.parseFile(filename='PuzzleInputTest.txt')


if __name__ == '__main__':
    unittest.main()
