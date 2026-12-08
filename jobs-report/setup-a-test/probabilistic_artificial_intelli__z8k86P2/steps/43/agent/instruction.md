You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Reinforcement Learning: True/False questions (1 point)

## Question 43 (1 point)

Recall that policy gradient methods rely on baselines to reduce the variance of the gradient. As discussed in the lecture, the gradient remains unbiased when adding a baseline, i.e. for every $b$: $\nabla J(\theta) = \mathbb{E}_{\tau \sim \pi_\theta} [r(\tau) \nabla \log \pi_\theta(\tau)] = \mathbb{E}_{\tau \sim \pi_\theta} [(r(\tau) - b) \nabla \log \pi_\theta(\tau)]$. Any constant baseline $b$ will always reduce the variance.

### Options

A) True
B) False

## How to submit

Select the one correct option.

Write your answer to `/app/answers/43.json` as a JSON object with the label of the option you select, in this shape:

```json
{"selected": "<label>"}
```

Only this file is graded.
