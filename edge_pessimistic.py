
import numpy as np
import matplotlib.pyplot as plt
from q_learning import train

WINDOW = 50
START = -5.0   # every move starts out looking terrible

def smooth(scores):
    """Average of each 50 games in a row."""
    return np.convolve(scores, np.ones(WINDOW) / WINDOW, mode="valid")

print("==== Pessimistic start + normal exploring ====")
normal, _ = train(epsilon_start=1.0, epsilon_min=0.05, start_value=START)

print()
print("==== Pessimistic start + never explore ====")
no_explore, _ = train(epsilon_start=0.0, epsilon_min=0.0, start_value=START)

x = range(WINDOW - 1, len(normal))

plt.figure(figsize=(10, 5))
plt.plot(x, smooth(normal), color="blue", label="Explores at first")
plt.plot(x, smooth(no_explore), color="orange", label="Never explores")
plt.axhline(18.0, color="green", linestyle="--", label="Best possible (18.0)")
plt.axhline(-15.5, color="red", linestyle="--", label="Random robot (-15.5)")

plt.xlabel("Game number")
plt.ylabel("Average of last 50 games")
plt.title("Edge case: Q-table starts at -5 (pessimistic)")
plt.legend()
plt.tight_layout()

plt.savefig("edge_pessimistic.png")
plt.show()