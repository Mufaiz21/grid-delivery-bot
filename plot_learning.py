
import numpy as np
import matplotlib.pyplot as plt
from q_learning import train

# Train the robot: get the score of every game, and whether it delivered (1) or not (0)
scores, wins = train()

WINDOW = 50

def smooth(values):
    """Average of each 50 games in a row."""
    return np.convolve(values, np.ones(WINDOW) / WINDOW, mode="valid")

x = range(WINDOW - 1, len(scores))
win_rate = smooth(wins) * 100   # fraction of 1s -> percent

# Two charts stacked on top of each other, sharing the same game-number axis
fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

# ---- Top: reward ----
top.plot(scores, color="lightgray", label="Score each game")
top.plot(x, smooth(scores), color="blue", label="Average of last 50 games")
top.axhline(18.0, color="green", linestyle="--", label="Best possible (18.0)")
top.axhline(-15.5, color="red", linestyle="--", label="Random robot (-15.5)")
top.set_ylabel("Total score")
top.set_title("How the robot learned to deliver")
top.legend()

# ---- Bottom: win rate ----
bottom.plot(x, win_rate, color="purple", label="Delivered, last 50 games")
bottom.axhline(100, color="green", linestyle="--", label="Every game (100%)")
bottom.axhline(5, color="red", linestyle="--", label="Random robot (~5%)")
bottom.set_ylim(0, 105)
bottom.set_xlabel("Game number")
bottom.set_ylabel("Win rate (%)")
bottom.legend()

plt.tight_layout()
plt.savefig("learning_curve.png")
plt.show()