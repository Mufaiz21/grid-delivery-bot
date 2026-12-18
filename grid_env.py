
# How each action changes (row, col)
ACTIONS = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}


class GridEnv:
    """The robot's world: the map plus where the robot is."""

    def __init__(self):
        # Runs once when you write GridEnv(). Sets up the world.
        self.grid = [
            "S..#..",
            ".#...P",
            "...#..",
            "#.T...",
            "....#.",
            ".T...G",
        ]
        self.robot = self.find("S")

    def find(self, symbol):
        """Search the map and return the (row, col) where a symbol is."""
        for r in range(len(self.grid)):
            for c in range(len(self.grid[r])):
                if self.grid[r][c] == symbol:
                    return (r, c)

    def draw(self):
        """Print the map, showing R where the robot is."""
        for r in range(len(self.grid)):
            line = ""
            for c in range(len(self.grid[r])):
                if (r, c) == self.robot:
                    line += "R "
                else:
                    line += self.grid[r][c] + " "
            print(line)

    def move(self, action):
        """Try an action. Update the robot's position and return it."""
        dr, dc = ACTIONS[action]
        new_r = self.robot[0] + dr
        new_c = self.robot[1] + dc

        # Rule 1: can't walk off the map
        if new_r < 0 or new_r >= len(self.grid) or new_c < 0 or new_c >= len(self.grid[0]):
            return self.robot

        # Rule 2: can't walk through walls
        if self.grid[new_r][new_c] == "#":
            return self.robot

        self.robot = (new_r, new_c)
        return self.robot


# ---- Test drive ----
env = GridEnv()
print("Robot starts at", env.robot)

for action in ["up", "right", "right", "right", "down"]:
    old = env.robot
    env.move(action)
    if env.robot == old:
        print(action, "-> blocked! still at", old)
    else:
        print(action, "-> moved to", env.robot)

env.draw()
