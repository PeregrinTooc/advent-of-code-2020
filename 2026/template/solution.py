class solver:
    def __init__(self, puzzleInput):
            self.puzzleInput = puzzleInput
    def solve1(self):
        pass
    def solve2(self):
            pass

def parseFile(filename='PuzzleInput.txt'):
    import os
    relPath = filename
    absFilePath = os.path.dirname(__file__)
    absFilePath = os.path.join(absFilePath, relPath)
    with open(absFilePath, 'r') as file:
        result = result = file.readlines()
    return result


if __name__ == '__main__':
    puzzleInput = parseFile()
    print(solver(puzzleInput).solve1())
    print(solver(puzzleInput).solve2())
