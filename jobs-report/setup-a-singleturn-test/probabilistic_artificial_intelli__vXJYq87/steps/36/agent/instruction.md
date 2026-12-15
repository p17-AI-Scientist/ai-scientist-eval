You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Reinforcement Learning (2 points)

## Problem context

Our goal is to train a rescue robot to navigate from its starting position (S) to the rescue location (R). We model its environment as a 2x2 grid, i.e., 4 states, with S and R as shown below.

| b | R |
|---|---|
| S | a (dotted) |

In every state, the robot can choose to move up ($\uparrow$), right ($\rightarrow$), left ($\leftarrow$) or down ($\downarrow$). The transitions are deterministic, i.e., the robots will follow the action with probability one. If the robot is at the boundary of the grid, and takes an action that would move it outside the grid, it will stay in the same location. For example, if it takes action $\downarrow$ in state $S$, it will remain in $S$. When the robot reaches state $R$, it receives a terminal reward of 1, i.e., $V^\pi(R) = 1, \forall \pi$, and its task is completed. In all other states, the robot does not receive any reward. We use a discount factor of $\gamma = 0.9$.

The model described above is not a perfect description of the system in winter when the streets are icy and slippery. From last year's data, we know that state $a$ (dotted area) was influenced by this. In that state, if the robot picks action $\uparrow$, it moves left with probability 0.4 and up with probability 0.6, all the other transitions remain unchanged (deterministic).

## Question 36 (2 points)

As mentioned earlier, the icy area was inferred from last year's data. For this year, we do not know yet where the icy area is going to be. Suppose that this is our environment:

| b | R |
|---|---|
| S | a |

We have sampled the following trajectory this year: $(S, \uparrow, b, \rightarrow, S, \uparrow, b, \rightarrow, R)$.
We will now use Q-learning with constant $\alpha = 0.1$ and discount factor $\gamma = 0.9$ to learn the Q-values. Suppose that we initialize $Q(R, a) = 1$, for all $a \in \{\rightarrow, \leftarrow, \uparrow, \downarrow\}$. All other Q-values are initialized to 0. What is the value $Q(S, \rightarrow)$ after we process the trajectory?
Note: The solutions are rounded to two digits.

### Options

A) 0
B) 0.53
C) 0.59
D) 0.66
E) 0.72

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/36.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
