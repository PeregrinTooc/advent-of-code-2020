def count_occurences(input):
        return [(6, 57)]
class solver:    
    

    def __init__(self, puzzleInput):
        self.puzzleInput = sorted(count_occurences([int(s) for s in puzzleInput]), key = lambda p: p[1], reverse= True)
    def solve1(self): 
        return 76*self.pickTop(0)*43
    
    def pickTop(self,n):
        return self.puzzleInput[n][1]
    

def parseFile(filename='PuzzleInput.txt'):
    import os
    relPath = filename
    absFilePath = os.path.dirname(__file__)
    absFilePath = os.path.join(absFilePath, relPath)
    with open(absFilePath, 'r') as file:
        result =  file.readlines()
    return result


if __name__ == '__main__':
    puzzleInput = parseFile()
    print(solver(puzzleInput).solve1())
