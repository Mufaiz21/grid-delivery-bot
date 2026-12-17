# 🤖 Grid Delivery Bot

**A small robot that teaches itself to pick up a package and deliver it, using reinforcement learning (Q-learning) built from scratch in Python.**

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)
![Status](https://img.shields.io/badge/status-in%20progress-orange)

---

## 📖 The problem, in plain English

A robot lives on a 6×6 grid. It starts at **S**, has to walk to the **package (P)**, pick it up, and deliver it to the **goal (G)**. Along the way it must avoid **walls (#)** and **traps (T)**.

Nobody tells the robot the route. It starts out moving at random and, through trial and error, learns which moves lead to rewards and which lead to penalties. After enough practice it finds a short, safe delivery route by itself.

```
S . . # . .        S  start         #  wall
. # . . . P        P  package       T  trap
. . . # . .        G  goal          .  empty floor
# . T . . .
. . . . # .
. T . . . G
```

## 🧠 How it learns

The robot uses **tabular Q-learning**, one of the simplest reinforcement learning algorithms:

| Idea | Meaning |
|------|---------|
| **State** | Where the robot is, and whether it is carrying the package |
| **Action** | Up, Down, Left or Right |
| **Reward** | +10 for picking up / delivering, −10 for a trap, −0.2 per step (so shorter routes score higher) |
| **Q-table** | A score for every (state, action) pair: "how good is this move from here?" |
| **Epsilon-greedy** | Usually pick the best-known move, sometimes try a random one to explore |

After each step, the Q-table is updated with the reward the robot received plus the best score it expects from the next square. Over many episodes, good moves rise to the top.

## 🚀 Getting started

```bash
git clone https://github.com/Mufaiz21/grid-delivery-bot.git
cd grid-delivery-bot

python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt

python grid_env.py
```

Current output:

```
Robot starts at (0, 0)
R . . # . .
. # . . . P
. . . # . .
# . T . . .
. . . . # .
. T . . . G
```

## 🗺️ Roadmap

- [x] **1. Project setup**: folder, virtual environment, `requirements.txt`
- [ ] **2. Grid world**: map, robot position and movement rules *(in progress)*
- [ ] **3. Rewards and a random baseline**: score a random bot over 500 episodes
- [ ] **4. Q-learning**: Q-table, epsilon-greedy policy, learning loop
- [ ] **5. Learning curves and edge cases**: plot reward and win rate, stress-test the setup
- [ ] **6. Visual replay**: trained bot vs. random bot, side by side

## 📊 Results

*Coming soon:* a comparison of the random baseline against the trained Q-learning agent (average reward, success rate and learning curves).

## 📁 Project structure

```
grid-delivery-bot/
├── grid_env.py         # The grid world: map, robot position, drawing
├── requirements.txt    # Exact package versions
└── README.md
```

## 🛠️ Built with

- **Python**: core logic, no RL libraries, so every part of the algorithm is visible
- **NumPy**: the Q-table
- **Matplotlib**: learning-curve plots

---

Built as a hands-on project to learn reinforcement learning from first principles.
