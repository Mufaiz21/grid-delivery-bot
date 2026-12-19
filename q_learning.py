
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

# Training settings
EPISODES = 2000        # how many games to train on
MAX_STEPS = 100        # give up a game after this many moves
EPSILON_START = 1.0    # explore all the time at first...
EPSILON_MIN = 0.05     # ...but always keep a little exploring
EPSILON_DECAY = 0.995  # shrink epsilon a little after every game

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


def train(epsilon_start=EPSILON_START, epsilon_min=EPSILON_MIN, start_value=0.0):
    """Play many games, learning after every move."""
    q_table[:] = start_value  # fill the notebook with a starting guess for every  move
    epsilon = epsilon_start
    scores = []          # total score of every game
    wins = []            # 1 if that game was a delivery, 0 if not
    delivered = 0        # deliveries in the current block of 200 games

    for episode in range(EPISODES):
        env.reset()
        state = get_state(env)
        total = 0
        done = False

        for step in range(MAX_STEPS):
            action = choose_action(state, epsilon)
            _, reward, done = env.move(actions[action])
            next_state = get_state(env)

            update(state, action, reward, next_state, done)

            state = next_state
            total += reward
            if done:
                break

        scores.append(total)
        if done and env.robot == env.find("G"):
            delivered += 1
            wins.append(1)
        else:
            wins.append(0)

        # Explore a bit less next game
        epsilon = max(epsilon_min, epsilon * EPSILON_DECAY)

        # Progress report every 200 games
        if (episode + 1) % 200 == 0:
            average = sum(scores[-200:]) / 200
            print("Games", episode - 198, "-", episode + 1,
                  "| avg score:", round(average, 1),
                  "| delivered:", delivered, "/ 200",
                  "| epsilon:", round(epsilon, 2))
            delivered = 0
    return scores, wins


def play_one_game():
    """Play one game using only the notebook (no exploring) and show it."""
    env.reset()
    state = get_state(env)
    total = 0
    path = []

    for step in range(MAX_STEPS):
        action = choose_action(state, 0.0)
        _, reward, done = env.move(actions[action])
        state = get_state(env)
        total += reward
        path.append(actions[action])
        if done:
            break

    print("Path:", path)
    print("Moves:", len(path), "| Total score:", round(total, 1))
    env.draw()


def evaluate(epsilon, games=500):
    """Play many games WITHOUT learning. Return (average, delivered, trapped, timed_out)."""
    scores = []
    delivered = 0
    trapped = 0
    timed_out = 0

    for game in range(games):
        env.reset()
        state = get_state(env)
        total = 0
        done = False

        for step in range(MAX_STEPS):
            action = choose_action(state, epsilon)
            _, reward, done = env.move(actions[action])
            state = get_state(env)
            total += reward
            if done:
                break

        scores.append(total)
        if not done:
            timed_out += 1
        elif env.robot == env.find("G"):
            delivered += 1
        else:
            trapped += 1

    average = sum(scores) / len(scores)
    return average, delivered, trapped, timed_out


# Only runs when you start THIS file directly (not when another file imports it)
if __name__ == "__main__":
    train()
    print()
    print("---- Trained robot, one game, no exploring ----")
    play_one_game()

    # ---- Head-to-head: 500 games each, no learning ----
    print()
    print("---- Head-to-head, 500 games each ----")
    for name, epsilon in [("Random robot ", 1.0), ("Trained robot", 0.0)]:
        average, delivered, trapped, timed_out = evaluate(epsilon)
        print(name, "| avg score:", round(average, 1),
              "| delivered:", delivered,
              "| trapped:", trapped,
              "| timed out:", timed_out)