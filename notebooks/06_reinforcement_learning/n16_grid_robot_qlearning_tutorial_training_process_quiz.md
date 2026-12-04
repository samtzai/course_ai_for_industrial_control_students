# Q-learning: Robot on a 2D Grid (n16) - Evaluation Quiz

- **Group:** ________________________________
- **Names:** ________________________________
- **AI use: no / yes, for…** ________________________________

Grading criterion: what matters most is that you understand the concepts and explain them in your own words and with your own results.

Submit the quiz as a `.md` file, not PDF. When a question asks for numbers, copy them from **your** run (and, if you changed any parameter, say which one).

## Information
- **Date**: ________________________________
- **Course**: Applications of AI for Industrial Control
- **Notebook**: n16 - Q-learning: a robot that learns to move around a 2D grid

---

## Section 1: Basic Concepts

### 1.1 The Environment

**Question 1**: What is the robot's main goal in the grid? Choose one option and justify it.
- a) Reach the goal while avoiding the traps
- b) Visit every cell of the grid exactly once
- c) Reach the goal in the minimum number of steps
- d) Stay at the start and not move

**Question 2**: Complete the configuration of the 5×5 grid:
- Start position: ________________________________
- Goal position: ________________________________
- Goal reward: ________________________________
- Trap positions: ________________________________
- Step cost: ________________________________

**Question 3**: What does the value Q(s,a) represent in Q-learning? Choose one option and justify it.
- a) The immediate reward for taking action a in state s
- b) The expected cumulative reward for taking action a in state s and following the optimal policy afterwards
- c) The probability of taking action a in state s
- d) The number of times action a has been taken in state s

**Question 4**: What are the robot's four possible actions?
1. ________________________________
2. ________________________________
3. ________________________________
4. ________________________________

### 1.2 Basic Q-learning Mechanics

**Question 5**: What happens when the robot tries to move off the grid? Look through the **Q updates** printed by your notebook for an example of this situation and copy it (state, action, reward, Q before and after).

_Your answer:_
_______________________________________________________________________________
_______________________________________________________________________________

---

## Section 2: The Q-learning Algorithm

### 2.1 Mathematical Foundations

**Question 6**: Complete the Q-learning update rule:

Q(s, a) ← Q(s, a) + α [________________________________]

Where:
- s: ________________________________
- a: ________________________________
- α: ________________________________
- γ: ________________________________
- r: ________________________________

**Question 7**: Explain in your own words the role of each hyperparameter:

**Learning rate (α = 0.1):**
_______________________________________________________________________________

**Discount factor (γ = 0.9):**
_______________________________________________________________________________

**Initial ε (ε = 1.0):**
_______________________________________________________________________________

### 2.2 The Training Process

**Question 8**: Describe in order the four main steps of the training loop:
1. ________________________________
2. ________________________________
3. ________________________________
4. ________________________________

**Question 9**: What is the ε-greedy policy and why is it important?

_Definition:_
_______________________________________________________________________________

_Importance:_
_______________________________________________________________________________

---

## Section 3: Exploration vs. Exploitation

### 3.1 The Strategy

**Question 10**: If ε = 0.2, what percentage of the time does the agent…
- explore (random action): ________________________________ %
- exploit (best known action): ________________________________ %

**Question 11**: Why does ε usually decrease during training?

_Your answer:_
_______________________________________________________________________________
_______________________________________________________________________________

**Question 12**: What would happen if we set…? Check it in the **lab** and describe what you saw.
- **Learning rate α = 0** (or nearly, 0.01): ________________________________
- **Discount factor γ = 0**: ________________________________

### 3.2 Performance Analysis

**Question 13**: In the **training animation**, describe what the robot does in episode 1, in episode 60 and in episode 1000. Where do the positive Q-values start to "propagate" from on the map on the right, and why?

_Your answer:_
_______________________________________________________________________________
_______________________________________________________________________________

---

## Section 4: Training Process and Results

### 4.1 Performance Tracking

**Question 14**: What information is recorded during training to track the agent's performance? Name at least 4 metrics and copy the final value from **your** run:

| Metric | Final value (yours) |
|---|---|
| | |
| | |
| | |
| | |

**Question 15**: What does it mean for the Q-values to "converge" during training? Use the Q-evolution table for state (2, 2) from your notebook as an example.

_Your answer:_
_______________________________________________________________________________
_______________________________________________________________________________

### 4.2 Critical Analysis

**Question 16**: During a training run you observe that:
- The reward per episode rises for 200 episodes and then plateaus
- The success rate reaches 85% around episode 150
- The Q-values of the optimal state-action pairs stabilize around episode 180
- ε has decreased from 1.0 to 0.1

Analyze the situation and explain what it indicates about the learning process:

_Your analysis:_
_______________________________________________________________________________
_______________________________________________________________________________
_______________________________________________________________________________

---

## Section 5: Your Experiments (Lab)

**Question 17**: Copy the table of the **α × γ sweep** from your notebook (episode at which 90% success is reached). Which combination learns first? Is there any that never gets there? Explain why.

_Your answer:_
_______________________________________________________________________________
_______________________________________________________________________________

**Question 18**: In the lab, set the **reward per step** to 0 and then to +1 (leaving everything else at the defaults). What does the final policy do in each case? What does this teach you about reward design in an industrial problem?

_With 0:_ ________________________________

_With +1:_ ________________________________

_Conclusion:_ _______________________________________________________________________________
