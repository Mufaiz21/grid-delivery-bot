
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
        self.reset()

    def reset(self):
        """Start a new game: robot back at S, not carrying the package."""
        self.robot = self.find("S")
        self.has_package = False
        self.done = False
        return self.robot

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

        # Rule 3: stepping on P picks up the package
        if self.robot == self.find("P"):
            self.has_package = True

        # Rule 4: stepping on G WITH the package = delivered, game over
        if self.robot == self.find("G") and self.has_package:
            self.done = True

        # Rule 5: stepping on a trap = robot is lost, game over
        if self.grid[new_r][new_c] == "T":
            self.done = True

        return self.robot


# ---- Test drive ----
env = GridEnv()

# Walk straight into the trap at (3, 2)
path = ["down", "down", "right", "right", "down"]

for action in path:
    env.move(action)
    print(action, "->", env.robot, "| package:", env.has_package, "| done:", env.done)

env.draw()
