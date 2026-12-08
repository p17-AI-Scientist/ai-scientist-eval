You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Reinforcement Learning: True/False questions (1 point)

## Question 42 (1 point)

For large or continuous state spaces, computing the Q-values for every $(x, a)$ is infeasible. A common approach is to parametrize the Q-function as $Q(x, a; \theta)$ with parameters $\theta$. For every transition $(x, a, r, x')$, the basic Q-learning updates $\theta$ with respect to a loss function $l(\theta; x, a, r, x')$. This basic algorithm is typically rather slow. DQN (Deep Q-Network) aims to accelerate the learning process by using a loss function $L(\theta; \mathcal{D}) = \sum_{(x, a, r, x') \in \mathcal{D}} l(\theta; x, a, r, x')$ that depends on the dataset $\mathcal{D}$ rather than on a single transition.

### Options

A) True
B) False

## How to submit

Select the one correct option.

Write your answer to `/app/answers/42.json` as a JSON object with the label of the option you select, in this shape:

```json
{"selected": "<label>"}
```

Only this file is graded.
