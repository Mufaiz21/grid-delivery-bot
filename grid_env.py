# How each action changes (row, col)
ACTIONS = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}

# Rewards: the score the robot gets for what happens on a move
STEP_REWARD = -0.2      # every move costs a little (be quick!)
PICKUP_REWARD = 10      # picked up the package
DELIVER_REWARD = 10     # delivered the package to G
TRAP_REWARD = -10       # fell in a trap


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
        """Try an action. Return (position, reward, done)."""
        dr, dc = ACTIONS[action]
        new_r = self.robot[0] + dr
        new_c = self.robot[1] + dc

        # Every move costs a little, even a bump into a wall
        reward = STEP_REWARD

        # Rule 1: can't walk off the map
        if new_r < 0 or new_r >= len(self.grid) or new_c < 0 or new_c >= len(self.grid[0]):
            return self.robot, reward, self.done

        # Rule 2: can't walk through walls
        if self.grid[new_r][new_c] == "#":
            return self.robot, reward, self.done

        self.robot = (new_r, new_c)

        # Rule 3: stepping on P picks up the package (bonus only the first time)
        if self.robot == self.find("P") and not self.has_package:
            self.has_package = True
            reward += PICKUP_REWARD

        # Rule 4: stepping on G WITH the package = delivered, game over
        if self.robot == self.find("G") and self.has_package:
            self.done = True
            reward += DELIVER_REWARD

        # Rule 5: stepping on a trap = robot is lost, game over
        if self.grid[new_r][new_c] == "T":
            self.done = True
            reward += TRAP_REWARD

        return self.robot, reward, self.done


# ---- Test drive (only runs when you run this file directly) ----
if __name__ == "__main__":
    env = GridEnv()
    total = 0

    # Walk to P, then down to G (the delivery path)
    path = ["right", "right", "down", "right", "right", "right",
            "down", "down", "down", "down"]

    for action in path:
        robot, reward, done = env.move(action)
        total += reward
        print(action, "->", robot, "| reward:", round(reward, 1), "| done:", done)

    print("Total score:", round(total, 1))
    env.draw()
