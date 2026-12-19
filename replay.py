
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from grid_env import GridEnv

# A colour for each kind of square
COLOURS = {
    ".": "white",
    "S": "white",
    "#": "dimgray",      # wall
    "T": "salmon",       # trap
    "P": "gold",         # package
    "G": "lightgreen",   # goal
}


def draw_board(ax, grid, robot, has_package, title):
    """Draw the map and the robot on one chart (ax)."""
    ax.clear()
    rows = len(grid)
    cols = len(grid[0])

    # Draw every square
    for r in range(rows):
        for c in range(cols):
            symbol = grid[r][c]
            # Once the package is picked up, P becomes an empty square
            if symbol == "P" and has_package:
                symbol = "."
            ax.add_patch(Rectangle((c, r), 1, 1,
                                   facecolor=COLOURS[symbol], edgecolor="black"))
            if symbol in "SPTG":
                ax.text(c + 0.5, r + 0.5, symbol,
                        ha="center", va="center", fontsize=14, color="black")

    # Draw the robot: blue circle, turns orange while carrying the package
    robot_r, robot_c = robot
    colour = "orange" if has_package else "royalblue"
    ax.add_patch(Circle((robot_c + 0.5, robot_r + 0.5), 0.35, color=colour, zorder=3))

    ax.set_xlim(0, cols)
    ax.set_ylim(rows, 0)      # flip so row 0 is at the TOP, like the text map
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(title)


if __name__ == "__main__":
    env = GridEnv()
    fig, ax = plt.subplots(figsize=(5, 5))
    draw_board(ax, env.grid, env.robot, env.has_package, "Start of a game")
    plt.savefig("board_test.png")
    plt.show()
