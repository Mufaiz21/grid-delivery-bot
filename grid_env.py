
# The map of our world. Each string is one row.
GRID = [
    "S..#..",
    ".#...P",
    "...#..",
    "#.T...",
    "....#.",
    ".T...G",
]

# How each action changes (row, col)
ACTIONS = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}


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


def move(robot, action):
    """Return the robot's new position after trying an action."""
    dr, dc = ACTIONS[action]
    new_r = robot[0] + dr
    new_c = robot[1] + dc

    # Rule 1: can't walk off the map
    if new_r < 0 or new_r >= len(GRID) or new_c < 0 or new_c >= len(GRID[0]):
        return robot

    # Rule 2: can't walk through walls
    if GRID[new_r][new_c] == "#":
        return robot

    return (new_r, new_c)


# ---- Test drive ----
robot = find("S")
print("Robot starts at", robot)

for action in ["up", "right", "right", "right", "down"]:
    new_robot = move(robot, action)
    if new_robot == robot:
        print(action, "-> blocked! still at", robot)
    else:
        print(action, "-> moved to", new_robot)
    robot = new_robot

draw(robot)
