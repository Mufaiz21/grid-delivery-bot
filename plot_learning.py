
import numpy as np
import matplotlib.pyplot as plt
from q_learning import train

# Train the robot and get the total score of every game
scores = train()

# Moving average: the average of each 50 games in a row, to smooth out the noise
WINDOW = 50
moving_avg = np.convolve(scores, np.ones(WINDOW) / WINDOW, mode="valid")

plt.figure(figsize=(10, 5))

# Raw score of every game (noisy, so light gray)
plt.plot(scores, color="lightgray", label="Score each game")

# Smoothed trend (starts at game 50, the first point with 50 games behind it)
plt.plot(range(WINDOW - 1, len(scores)), moving_avg,
         color="blue", label="Average of last 50 games")

# Reference lines
plt.axhline(18.0, color="green", linestyle="--", label="Best possible (18.0)")
plt.axhline(-15.5, color="red", linestyle="--", label="Random robot (-15.5)")

plt.xlabel("Game number")
plt.ylabel("Total score")
plt.title("How the robot learned to deliver")
plt.legend()
plt.tight_layout()

plt.savefig("learning_curve.png")   # save the picture to a file
plt.show()                          # open a window with the chart
