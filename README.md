
# 🤖 Grid Delivery Bot

**A small robot that teaches itself to pick up a package and deliver it, using reinforcement learning (Q-learning) built from scratch in Python.**

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)
![Status](https://img.shields.io/badge/status-complete-brightgreen)

![Trained robot vs random robot](replay.gif)

*Left: the trained robot walks straight to the package (turning orange when it picks it up) and delivers it in 10 moves. Right: a robot moving at random.*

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

Settings: learning rate α = 0.1, discount γ = 0.9, 2000 training games, epsilon starting at 1.0 and shrinking by ×0.995 per game down to 0.05.

## 📊 Results

**Trained vs random, 500 games each (no learning during the test):**

| Robot | Avg score | Delivered | Trapped | Timed out |
|-------|----------:|----------:|--------:|----------:|
| Random | −15.6 | 19 (4%) | 427 | 54 |
| **Trained** | **18.0** | **500 (100%)** | **0** | **0** |

18.0 is the best possible score: the trained robot always takes the shortest safe path (10 moves).

**Learning curve:** the robot goes from mostly falling into traps to delivering every game within about 250 games.

![Learning curve: score and win rate](learning_curve.png)

## 🧪 Edge cases: does it need to explore?

I tested what happens if the robot **never** makes a random move (epsilon = 0), with two different starting values in the Q-table:

| Q-table starts at | Never explores | Explores at first |
|---|---|---|
| **0** | Learns *faster*: perfect by game ~70 | Learns in ~250 games |
| **−5** | **Stuck forever**: times out every game (−20.0) | Still learns |

- **Starting at 0** (optimistic): every step costs −0.2, so moves the robot has tried drop below 0, and untried moves look better. The robot explores on its own, without random moves.
- **Starting at −5** (pessimistic): tried moves rise towards −2 and look better than untried ones at −5, so the robot keeps repeating the same few squares and never finds the package.

**Lesson:** whether exploring is needed depends on the starting guesses. Keeping a little randomness is cheap insurance.

| Optimistic start (0) | Pessimistic start (−5) |
|---|---|
| ![No exploring, Q starts at 0](edge_no_explore.png) | ![No exploring, Q starts at -5](edge_pessimistic.png) |

## 🚀 Getting started

```bash
git clone https://github.com/Mufaiz21/grid-delivery-bot.git
cd grid-delivery-bot

python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Then run any of these:

```bash
python random_baseline.py    # how a random robot scores over 500 games
python q_learning.py         # train, show one game, trained vs random head-to-head
python plot_learning.py      # learning curve (score + win rate) -> learning_curve.png
python edge_cases.py         # never-explore experiment, Q starts at 0
python edge_pessimistic.py   # never-explore experiment, Q starts at -5
python replay.py             # side-by-side replay -> replay.gif
```

## 🗺️ Roadmap

- [x] **1. Project setup**: folder, virtual environment, `requirements.txt`
- [x] **2. Grid world**: map, robot position and movement rules
- [x] **3. Rewards and a random baseline**: score a random bot over 500 episodes
- [x] **4. Q-learning**: Q-table, epsilon-greedy policy, learning loop
- [x] **5. Learning curves and edge cases**: plot reward and win rate, stress-test the setup
- [x] **6. Visual replay**: trained bot vs. random bot, side by side

## 📁 Project structure

```
grid-delivery-bot/
├── grid_env.py            # The grid world: map, movement rules, rewards
├── random_baseline.py     # A robot that moves at random (the baseline)
├── q_learning.py          # Q-table, epsilon-greedy, update rule, training
├── plot_learning.py       # Learning curve: score and win rate
├── edge_cases.py          # Experiment: never explore (Q starts at 0)
├── edge_pessimistic.py    # Experiment: never explore (Q starts at -5)
├── replay.py              # Draws the board and makes the replay GIF
├── replay.gif             # Trained vs random, side by side
├── learning_curve.png
├── edge_no_explore.png
├── edge_pessimistic.png
├── requirements.txt       # Exact package versions
└── README.md
```

## 🛠️ Built with

- **Python**: core logic, no RL libraries, so every part of the algorithm is visible
- **NumPy**: the Q-table
- **Matplotlib**: learning curves and the replay GIF

---

Built as a hands-on project to learn reinforcement learning from first principles.

What's in it:
- ![text](replay.gif) is how Markdown shows a picture. GitHub displays the GIF, and it animates, right at the top of the page.
- The results table uses your own numbers from Stage 4: random −15.6 with 19 / 427 / 54, trained 18.0 with 500 / 0 / 0.
- The status badge now says "complete" in green.
- The two charts side by side: a Markdown table with one picture in each cell.

