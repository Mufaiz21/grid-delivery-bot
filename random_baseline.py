
import random
from grid_env import GridEnv, ACTIONS

EPISODES = 500    # how many games to play
MAX_STEPS = 100   # give up a game after this many moves

env = GridEnv()
actions = list(ACTIONS)   # ["up", "down", "left", "right"]

scores = []      # the total score of every game
delivered = 0    # games that ended at G with the package
trapped = 0      # games that ended in a trap
timed_out = 0    # games that hit MAX_STEPS without ending

for episode in range(EPISODES):
    env.reset()
    total = 0
    done = False

    for step in range(MAX_STEPS):
        action = random.choice(actions)   # pick a move at random
        robot, reward, done = env.move(action)
        total += reward
        if done:
            break   # game over: stop this game early

    scores.append(total)

    # How did this game end?
    if not done:
        timed_out += 1
    elif env.robot == env.find("G"):
        delivered += 1
    else:
        trapped += 1

average = sum(scores) / len(scores)

print("Random robot,", EPISODES, "games")
print("Average score:", round(average, 1))
print("Best score:   ", round(max(scores), 1))
print("Worst score:  ", round(min(scores), 1))
print("Delivered:", delivered, "| Trapped:", trapped, "| Timed out:", timed_out)
