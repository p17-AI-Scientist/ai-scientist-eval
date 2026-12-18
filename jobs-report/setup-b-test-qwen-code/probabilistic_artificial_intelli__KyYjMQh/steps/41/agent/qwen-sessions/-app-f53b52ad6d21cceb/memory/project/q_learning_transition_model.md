---
name: Q-learning does not estimate transition model
description: Q-learning is a model-free algorithm that learns state-action values directly without estimating a transition model from collected transitions.
type: project
category: common_pitfall
keywords:
  - "Q-learning transition model"
  - "model-free reinforcement learning"
  - "Q-learning does not learn dynamics"
  - "Q-learning false transition model"
usage_scenarios:
  - "Answer false on exam question about Q-learning transition model"
  - "Explain that Q-learning is model-free in tutorials"
  - "Correct misconception that Q-learning estimates dynamics"
---

Q-learning does not estimate a transition model; it directly learns Q-values from experience without building a model of state transitions.

**Why:** Model-free methods avoid the complexity of learning transition probabilities, allowing Q-learning to operate directly on observed rewards.

**How to apply:** When discussing or teaching Q-learning, emphasize its model-free nature and avoid suggesting it constructs a transition model.
