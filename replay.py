

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Rectangle, Circle
from grid_env import GridEnv
from q_learning import env, actions, get_state, choose_action, train, MAX_STEPS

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


def record_game(epsilon):
    """Play one game (no learning) and remember every step. Return (frames, result)."""
    env.reset()
    state = get_state(env)
    frames = [(env.robot, env.has_package)]   # frame 0: the start
    done = False

    for step in range(MAX_STEPS):
        action = choose_action(state, epsilon)
        _, reward, done = env.move(actions[action])
        state = get_state(env)
        frames.append((env.robot, env.has_package))
        if done:
            break

    if not done:
        result = "timed out"
    elif env.robot == env.find("G"):
        result = "delivered"
    else:
        result = "trapped"
    return frames, result


if __name__ == "__main__":
    train()   # teach the robot first (prints the progress lines)

    trained_frames, trained_result = record_game(0.0)   # never explores
    random_frames, random_result = record_game(1.0)     # always random
    print()
    print("Trained robot:", len(trained_frames) - 1, "moves ->", trained_result)
    print("Random robot: ", len(random_frames) - 1, "moves ->", random_result)

    # The GIF lasts as long as the longer game (+ 5 extra frames to pause at the end)
    total_frames = max(len(trained_frames), len(random_frames)) + 5

    fig, (left, right) = plt.subplots(1, 2, figsize=(9, 5))

    def draw_frame(i):
        """Draw picture number i of the GIF: both robots side by side."""
        for ax, frames, result, name in [
            (left, trained_frames, trained_result, "Trained robot"),
            (right, random_frames, random_result, "Random robot"),
        ]:
            step = min(i, len(frames) - 1)   # a finished game stays on its last frame
            robot, has_package = frames[step]
            title = name + " - move " + str(step)
            if step == len(frames) - 1:
                title += " (" + result + ")"
            draw_board(ax, env.grid, robot, has_package, title)

    animation = FuncAnimation(fig, draw_frame, frames=total_frames)
    animation.save("replay.gif", writer=PillowWriter(fps=3))
    print("Saved replay.gif")
