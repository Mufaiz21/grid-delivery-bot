import numpy as np
import matplotlib.pyplot as plt
from q_learning import train

WINDOW = 50

def smooth(scores):
    """Average of each 50 games in a row."""
    return np.convolve(scores, np.ones(WINDOW) / WINDOW, mode="valid")

print("==== Normal: explore a lot at first (epsilon 1.0 -> 0.05) ====")
normal, _ = train(epsilon_start=1.0, epsilon_min=0.05)

print()
print("==== Never explore (epsilon 0.0 always) ====")
no_explore, _ = train(epsilon_start=0.0, epsilon_min=0.0)

x = range(WINDOW - 1, len(normal))

plt.figure(figsize=(10, 5))
plt.plot(x, smooth(normal), color="blue", label="Normal (explores at first)")
plt.plot(x, smooth(no_explore), color="orange", label="Never explores")
plt.axhline(18.0, color="green", linestyle="--", label="Best possible (18.0)")
plt.axhline(-15.5, color="red", linestyle="--", label="Random robot (-15.5)")

plt.xlabel("Game number")
plt.ylabel("Average of last 50 games")
plt.title("Edge case: what if the robot never explores?")
plt.legend()
plt.tight_layout()

plt.savefig("edge_no_explore.png")
plt.show()