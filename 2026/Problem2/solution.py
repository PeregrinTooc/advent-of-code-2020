class solver:
    def __init__(self, input:list[str]):
        self.input = input
        self.current_position = 0        
        self.waypoints = { 'r':0, 'o':1, 'y':2, 'g':3,'b':4, 'v':5 }
    def distance_to_next(self, waypoint) -> int:           
        result = self.waypoints.get(waypoint) - self.current_position # type: ignore
        self.current_position = self.waypoints.get(waypoint);
        return result if result > 0 else result + 6
    def solve1(self):              
        return sum([ self.distance_to_next(s) for s in self.input[0] ])
    def solve2(self):
        order = 'rvbgyo'
        s = self.input[0]
        self.input[0] = "".join(sorted(s, key = order.index))        
        return self.solve1()


def parseFile(filename='PuzzleInput.txt') -> list[str]:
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