# Cart-pole: RL vs. Classical Control (n18) - Evaluation Quiz

- **Group:** ________________________________
- **Names:** ________________________________
- **AI use: no / yes, for…** ________________________________

Grading criterion: what matters most is that you understand the concepts and explain them in your own words and with your own results.

Submit the quiz as a `.md` file, not PDF. When a question asks for numbers, copy them from **your** run (and, if you changed any parameter, say which one).

## Information
- **Date**: ________________________________
- **Course**: Applications of AI for Industrial Control
- **Notebook**: n18 - Cart-pole: reinforcement learning (DQN) vs. PID and LQR

## 📋 Instructions
Run the whole `n18_cartpole_rl_vs_control.ipynb` with `QUICK_RUN = False`. The questions in Section 3 ask you to enable one or more exercises (`RUN_... = True`). In multiple-choice questions, choose an option **and justify it** with one sentence.

---

## Section 1: The Plant and Classical Control

**Question 1**: Copy the open-loop eigenvalues of $A$ printed by your notebook. Which eigenvalue makes the system unstable and what does its value mean physically? Use it to estimate how long the pendulum takes to fall without control from 3° and compare it with the "No control" animation.

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 2**: In the two-loop PID, $K_{px}$ and $K_{dx}$ are **positive**: if the cart is on the right ($x>0$), the controller first pushes to the **right**. Why? What happened in your Lab 1 when you flipped their sign?

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 3**: Fill in the table with your tests from Exercise 2 (Lab 1, 15 N push unless stated otherwise):

| Test | Gains or weights used | Holds? | Return | Effort $\sum u^2\Delta t$ |
|---|---|---|---|---|
| PID that withstands 20 N | | | | |
| LQR with $R$ = 0.01 | | | | |
| LQR with $R$ = 0.1 (nominal) | | | | |
| LQR with $R$ = 1 | | | | |

Explain in your own words what $R$ represents and what you observe in $u(t)$ and in $x(t)$ when you change it.

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 4**: What is the maximum mass (mass ×) for which your **nominal** LQR withstands the 15 N push? Why does a controller designed with a model stop working if the real plant is different?

_Maximum mass:_ ________________________________

_Explanation:_ _______________________________________________________________________________

---

## Section 2: The RL Agent

**Question 5**: Complete the equivalence table in your own words (do not copy the one from the notebook: explain what each thing is **in this problem**):

| Control | RL | What is it in the cart-pole? |
|---|---|---|
| state $x$ | state $s$ | |
| input $u$ | action $a$ | |
| cost $x^\top Q x + u^\top R u$ | reward $r$ | |
| control law $u = -Kx$ | policy $\pi(s)$ | |
| cost-to-go $x^\top P x$ | value function $V(s)$ | |

**Question 6**: With $\gamma = 0.99$ and $\Delta t$ = 20 ms, roughly how many seconds does the agent "look into the future"? What do you think would happen with $\gamma = 0.9$ in this task?

_Your answer:_

_______________________________________________________________________________

**Question 7**: In `train_dqn`, the end of an episode by time limit (`trunc`) is **not** stored as a terminal state, but a fall (`term`) is. Why is this difference important for the Q-values?

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 8**: Copy the results of **your** training:

| Item | Your value |
|---|---|
| Training time [s] | |
| Episodes played | |
| Transitions used | |
| Best DQN evaluation (max 500) | |
| LQR evaluation | |
| PID evaluation | |
| At roughly which step does the DQN start to hold for the 6 s? | |

Describe the evaluation curve: does it rise monotonically? If not, why do you think we keep **the best** network and not the last one?

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 9**: In the "During training" animation, describe **in your own words** what the network does at 0 steps, halfway and at the end. What does the agent learn first: not letting the pendulum fall or keeping the cart centred? Why do you think this is so, looking at the reward?

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 10**: Look at the **policy map**. In what percentage of the grid do the DQN and the LQR push in the same direction (your value)? Where are they most alike and where least? Why is the DQN map "staircase-shaped"?

_Percentage:_ ________________________________

_Explanation:_ _______________________________________________________________________________

---

## Section 3: Comparison, Robustness and Design

**Question 11**: Copy the tables of **your** comparison:

| Controller | Mean return | Success [%] | RMS θ [°] | Effort | Mean variation of u | µs per action |
|---|---|---|---|---|---|---|
| LQR | | | | | | |
| PID | | | | | | |
| DQN | | | | | | |

| Controller | Max. push recovered [N] | Max. mass with 100% success [×] | Success with noise ×4 [%] |
|---|---|---|---|
| LQR | | | |
| PID | | | |
| DQN | | | |

Which one is more robust to each type of disturbance? Does it match what you expected? Propose an explanation for the result that surprised you most.

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 12**: The DQN was trained with pushes of 5 to 20 N and with the nominal mass. Looking at your robustness curves, what happens outside those ranges? Relate it to the difference between **interpolating** and **extrapolating** in machine learning.

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 13**: Section 7 (identification + LQR). With how many transitions does the identified LQR achieve a return similar to that of the LQR with the exact model? How many times more data did the DQN use? Why is there such a big difference? Hint: how many numbers does each approach have to learn?

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 14**: Choose **one** of exercises 4, 5 or 6, enable it (`RUN_... = True`) and describe what you changed, what numbers you obtained (compared with those of the original DQN) and what conclusion you draw. If it is exercise 4, explain which term of the LQR's $Q$ plays the same role as the $x$ term of the reward.

_Chosen exercise:_ ________________________________

_Numbers (yours):_ _______________________________________________________________________________

_Conclusion:_ _______________________________________________________________________________

**Question 15**: Exercise 7 (supervisor). What threshold did you use? In the stress test, for how many steps does the LQR act and does the system hold? What advantages and drawbacks does this architecture have in a real plant?

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

**Question 16**: You are the automation team of a factory with an **overhead crane** that moves steel coils and the load swings. The plant manager proposes "putting in a reinforcement-learning AI". Given what you have seen in this notebook, what would you recommend and why? Mention at least: data/trials needed, safety, robustness to different loads and what you would do first.

_Your answer:_

_______________________________________________________________________________

_______________________________________________________________________________

_______________________________________________________________________________
