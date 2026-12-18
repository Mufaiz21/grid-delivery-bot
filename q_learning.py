
import numpy as np
from grid_env import GridEnv, ACTIONS

env = GridEnv()
actions = list(ACTIONS)   # ["up", "down", "left", "right"]

ROWS = len(env.grid)
COLS = len(env.grid[0])

# The Q-table: one score for every (row, col, has_package, action)
q_table = np.zeros((ROWS, COLS, 2, len(actions)))


def get_state(env):
    """What the robot knows right now: where it is + if it has the package."""
    r, c = env.robot
    return (r, c, int(env.has_package))


# ---- Look at the empty Q-table ----
print("Q-table shape:", q_table.shape)
print("Numbers inside:", q_table.size)

state = get_state(env)
print("Start state:", state)
print("Q-values here:", q_table[state])

# Walk to P and look again
for action in ["right", "right", "down", "right", "right", "right"]:
    env.move(action)

state = get_state(env)
print("State on P:", state)
print("Q-values here:", q_table[state])
