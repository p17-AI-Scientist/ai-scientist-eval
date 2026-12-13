You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Probability, Bayesian linear regression (4 points)

## Problem context

Imagine you are a gardener that wants to grow basil. Since you know that eugenol is a key volatile compound that gives basil its distinctive scent, you want to predict its production as a function of the solar radiation the plant receives. To this end, you consider the following model
$$y = wx + \varepsilon \qquad (1)$$
where $x \in \mathbb{R}$ is the solar radiation the plant is exposed to, $y \in \mathbb{R}$ is the amount of eugenol it produces, and $\varepsilon \in \mathbb{R}$ is the i.i.d. measurement noise, which has the probability density function
$$p(\varepsilon) = \begin{cases} 0.25 & \text{if } -1.5 \leq \varepsilon < -0.5, \\ 0.5 & \text{if } -0.5 \leq \varepsilon < 0.5, \\ 0.25 & \text{if } 0.5 \leq \varepsilon \leq 1.5, \\ 0 & \text{otherwise.} \end{cases} \qquad (2)$$
For simplicity, you consider only three possible values for $w$, namely $w = 0.5$, $w = 1$, and $w = 2$. Before observing any data, your expert gardening knowledge makes you believe that $p(w = 0.5) = 0.5$, $p(w = 1) = 0.25$, and $p(w = 2) = 0.25$. Suppose you run experiments to learn more about the eugenol concentration as a function of radiation. As a result, you collect the data $x_1 = 1, y_1 = 1.2, x_2 = 2, y_2 = 1.9$ denoted by $\mathbf{X}, \mathbf{y}$.

## Question 3 (4 points)

We would like to predict the probability of observing a eugenol response $y^*$ between 2.5 and 3, when the plant is exposed to a radiation of $x^* = 3$. In other words, what is the probability $p(y^* \in [2.5, 3]|x^* = 3, \mathbf{X}, \mathbf{y})$?

### Options

A) $p(y^* \in [2.5, 3]|x^* = 3, \mathbf{X}, \mathbf{y}) = \frac{1}{12}$
B) $p(y^* \in [2.5, 3]|x^* = 3, \mathbf{X}, \mathbf{y}) = \frac{5}{24}$
C) $p(y^* \in [2.5, 3]|x^* = 3, \mathbf{X}, \mathbf{y}) = \frac{7}{24}$
D) $p(y^* \in [2.5, 3]|x^* = 3, \mathbf{X}, \mathbf{y}) = \frac{5}{8}$
E) $p(y^* \in [2.5, 3]|x^* = 3, \mathbf{X}, \mathbf{y}) = \frac{7}{18}$

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/3.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
