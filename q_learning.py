
import random
import numpy as np
from grid_env import GridEnv, ACTIONS

env = GridEnv()
actions = list(ACTIONS)   # ["up", "down", "left", "right"]

ROWS = len(env.grid)
COLS = len(env.grid[0])

# Learning settings
ALPHA = 0.1   # learning rate: how big a nudge each update makes
GAMMA = 0.9   # discount: how much future rewards count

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


def update(state, action, reward, next_state, done):
    """The Q-learning rule: nudge one score towards what really happened."""
    old_score = q_table[state][action]

    # Best score the robot expects from where it landed (0 if the game ended)
    if done:
        future = 0
    else:
        future = q_table[next_state].max()

    target = reward + GAMMA * future
    q_table[state][action] = old_score + ALPHA * (target - old_score)


# ---- Test 1: the same good move, 5 times ----
print("Test 1: from (1, 4), move right onto P")
for i in range(5):
    env.reset()
    env.robot = (1, 4)          # teleport next to P (just for testing)
    state = get_state(env)
    _, reward, done = env.move("right")
    next_state = get_state(env)
    update(state, 3, reward, next_state, done)
    print("  try", i + 1, "| reward:", round(reward, 1),
          "| score for 'right' at (1, 4):", round(q_table[state][3], 3))

# ---- Test 2: the good news spreads one square back ----
print("Test 2: from (1, 3), move right onto (1, 4)")
env.reset()
env.robot = (1, 3)
state = get_state(env)
_, reward, done = env.move("right")
next_state = get_state(env)
update(state, 3, reward, next_state, done)
print("  reward:", round(reward, 1),
      "| score for 'right' at (1, 3):", round(q_table[state][3], 3))
