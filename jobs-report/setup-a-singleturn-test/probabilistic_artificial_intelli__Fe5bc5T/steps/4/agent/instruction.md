You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Probability, Bayesian linear regression (3 points)

## Problem context

Imagine you are a gardener that wants to grow basil. Since you know that eugenol is a key volatile compound that gives basil its distinctive scent, you want to predict its production as a function of the solar radiation the plant receives. To this end, you consider the following model
$$y = wx + \varepsilon \qquad (1)$$
where $x \in \mathbb{R}$ is the solar radiation the plant is exposed to, $y \in \mathbb{R}$ is the amount of eugenol it produces, and $\varepsilon \in \mathbb{R}$ is the i.i.d. measurement noise, which has the probability density function
$$p(\varepsilon) = \begin{cases} 0.25 & \text{if } -1.5 \leq \varepsilon < -0.5, \\ 0.5 & \text{if } -0.5 \leq \varepsilon < 0.5, \\ 0.25 & \text{if } 0.5 \leq \varepsilon \leq 1.5, \\ 0 & \text{otherwise.} \end{cases} \qquad (2)$$
For simplicity, you consider only three possible values for $w$, namely $w = 0.5$, $w = 1$, and $w = 2$. Before observing any data, your expert gardening knowledge makes you believe that $p(w = 0.5) = 0.5$, $p(w = 1) = 0.25$, and $p(w = 2) = 0.25$. Suppose you run experiments to learn more about the eugenol concentration as a function of radiation. As a result, you collect the data $x_1 = 1, y_1 = 1.2, x_2 = 2, y_2 = 1.9$ denoted by $\mathbf{X}, \mathbf{y}$.

## Question 4 (3 points)

As you collect more data, you obtain a larger data set $\mathbf{X}', \mathbf{y}'$ that makes you doubt the linear relation between $x$ and $y$ you have considered so far. Therefore, you want to try a quadratic model, $y = w'x^2 + \varepsilon$, with $\varepsilon$ i.i.d and following the same distribution $p(\varepsilon)$ as specified above. With this assumption and the prior probabilities and likelihoods, specified in the following table

| $w'$ | 0.5 | 1 | 2 |
|---|---|---|---|
| $p(w')$ | 1/2 | 1/4 | 1/4 |
| $p(\mathbf{y}' \mid w', \mathbf{X}')$ | 1/16 | 1/8 | 1/8 |

what is the evidence $p(\mathbf{y}'|\mathbf{X}')$ for this model?

### Options

A) $p(\mathbf{y}'|\mathbf{X}') = \frac{3}{16}$
B) $p(\mathbf{y}'|\mathbf{X}') = \frac{1}{16}$
C) $p(\mathbf{y}'|\mathbf{X}') = \frac{1}{8}$
D) $p(\mathbf{y}'|\mathbf{X}') = \frac{3}{32}$

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/4.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
