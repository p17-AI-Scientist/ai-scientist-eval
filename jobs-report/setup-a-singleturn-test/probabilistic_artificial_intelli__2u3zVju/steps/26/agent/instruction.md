You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Variational Inference and MCMC (2 points)

## Question 26 (2 points)

Recall the activation function $\text{ReLU}(x) := \max(0, x)$. For any $a \in \mathbb{R}$, define

$$\mu_a := \mathbb{E}_{\varepsilon \sim \mathcal{N}(0,1)}\left[\varepsilon \mathbf{1}_{(a, \infty)}(\varepsilon)\right]$$

where $\mathbf{1}_{(a, \infty)}$ is the indicator function of the set $(a, \infty)$, meaning that $\mathbf{1}_{(a, \infty)}(x) = 1$ if $x > a$ and $\mathbf{1}_{(a, \infty)}(x) = 0$ otherwise. Let $w > 0$. Using the reparametrization trick, compute, for any $\sigma > 0$,

$$\nabla_\sigma \mathbb{E}_{x \sim \mathcal{N}(0, \sigma^2)}\left[\text{ReLU}(wx)\right]$$

as a function of $\mu_a$. What is the result?

### Options

A) $w\sigma\mu_w$
B) $w\sigma\mu_\sigma$
C) $w\mu_\sigma$
D) $w(1 - \mu_\sigma)$
E) $w\mu_0$

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/26.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
