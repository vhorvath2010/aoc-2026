forest = []
with open('day3.in') as file:
    for line in file.read().splitlines():
        forest.append([space for space in line])
rows = len(forest)
cols = len(forest[0])

class Coordinate:
    row: int
    col: int
    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col

    def __add__(self, other: Coordinate):
        return Coordinate(self.row + other.row, self.col + other.col)

def is_in_forest(forest: list[list[str]], coordinate: Coordinate) -> bool:
    return 0 <= coordinate.row < rows and 0 <= coordinate.col < cols

def is_tree(forest: list[list[str]], coordinate: Coordinate) -> bool:
    return is_in_forest(forest, coordinate) and forest[coordinate.row][coordinate.col] == '#'

# rotate will rotate ABOUT the top left, so top left will be the relative correct location
# meaning top right goes (+rot, -rot), bottom right goes (0, -2rot), bottom left goes (-rot, -rot)
def is_square(forest: list[list[str]], top_left: Coordinate, size: int, rot: int = 0) -> bool:
    # TL, TR, BR, BL
    directions = [Coordinate(0, 0), Coordinate(0 + rot, size - rot), Coordinate(size, size - 2 * rot), Coordinate(size - rot, 0 - rot)]
    return all([is_tree(forest, top_left + direction) for direction in directions])

squares = 0
for r in range(rows):
    for c in range(cols):
        curr = Coordinate(r, c)
        if not is_tree(forest, curr):
            continue # early stop
        for size in range(1, min(rows - r, cols - c)):
            if is_square(forest, curr, size):
                squares += 1
print("Part 1:", squares)

for r in range(rows):
    for c in range(cols):
        curr = Coordinate(r, c)
        if not is_tree(forest, curr):
            continue # early stop
        for size in range(1, min(rows, cols)): # could rotate back into the board...
            # only count ones with rotation (min 1), since we already counted those without
            # must maintain invariant that curr = "top left"
            # max rot must accomidate that, must be below size otherwise bottom left pops above top left
            for rot in range(1, size):
                if is_square(forest, curr, size, rot):
                    squares += 1
print("Part 2:", squares)

