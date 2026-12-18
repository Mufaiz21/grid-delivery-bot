
import random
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


def choose_action(state, epsilon):
    """Epsilon-greedy: explore with chance epsilon, else pick the best move."""
    # Explore: a random move
    if random.random() < epsilon:
        return random.randrange(len(actions))

    # Exploit: the move with the highest score (random pick if there's a tie)
    scores = q_table[state]
    best_moves = np.flatnonzero(scores == scores.max())
    return random.choice(best_moves)


# ---- Test choose_action ----
state = get_state(env)

# Pretend the robot already learned that "right" is good from S
q_table[state][3] = 5.0
print("Scores at S:", q_table[state])

for epsilon in [1.0, 0.1, 0.0]:
    counts = {"up": 0, "down": 0, "left": 0, "right": 0}
    for i in range(1000):
        a = choose_action(state, epsilon)
        counts[actions[a]] += 1
    print("epsilon", epsilon, "->", counts)
