You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Variational Inference and MCMC (3 points)

## Question 28 (3 points)

Consider an ergodic Markov chain $\{X_N\}_{N \geq 1}$ with a finite number of states. Let $\Lambda$ be the probability transition matrix of the Markov chain. Which one of the following statements is **false**?

### Options

A) For every state $x$, $\lim_{N \to \infty} P(X_N = x) > 0$
B) No row of $\Lambda$ can contain the number 1
C) The stationary distribution of $\{X_N\}_{N \geq 1}$ does not depend on $X_1$
D) A matrix is called *doubly-stochastic* if the sum of every row and column is 1. If the transition matrix $\Lambda$ is doubly-stochastic, then the stationary distribution is the uniform distribution over the states

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/28.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
