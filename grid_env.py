# The map of our world. Each string is one row.
GRID = [
    "S..#..",
    ".#...P",
    "...#..",
    "#.T...",
    "....#.",
    ".T...G",
]


def find(symbol):
    """Search the map and return the (row, col) where a symbol is."""
    for r in range(len(GRID)):
        for c in range(len(GRID[r])):
            if GRID[r][c] == symbol:
                return (r, c)


def draw(robot):
    """Print the map, showing R where the robot is."""
    for r in range(len(GRID)):
        line = ""
        for c in range(len(GRID[r])):
            if (r, c) == robot:
                line += "R "
            else:
                line += GRID[r][c] + " "
        print(line)


start = find("S")
print("Robot starts at", start)
draw(start)
