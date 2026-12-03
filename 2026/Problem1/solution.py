def count_occurences(input : list[int]) -> list[tuple[int, int]]:
        from collections import Counter
        
        return list(Counter(input).items())
class solver:    
    

    def __init__(self, puzzleInput):
        self.puzzleInput = sorted(count_occurences([int(s) for s in puzzleInput]), key = lambda p: p[1], reverse= True)
    def solve1(self) -> int: 
        return self.pickTop(0)*self.pickTop(1)*self.pickTop(2)
    
    def solve2(self) -> int: 
        return self.pickTop(-1)*self.pickTop(-2)*self.pickTop(-3)
    
    def pickTop(self,n) -> int:
        return self.puzzleInput[n][0]
    

def parseFile(filename='PuzzleInput.txt') -> list[str]:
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
    print(solver(puzzleInput).solve2())
