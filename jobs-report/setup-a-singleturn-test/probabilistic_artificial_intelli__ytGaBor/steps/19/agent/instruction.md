You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Gaussian Processes: Short Questions (1 point)

## Problem context

Suppose we are given a dataset $\mathcal{D} = \{(\boldsymbol{x}_1, y_1), (\boldsymbol{x}_2, y_2), \dots, (\boldsymbol{x}_n, y_n)\}$. We assume that every label $y_i$ is generated according to

$$y_i = f(\boldsymbol{x}_i) + \varepsilon_i, \quad \varepsilon_i \sim \mathcal{N}(0, \sigma_\varepsilon^2) \qquad (3)$$

where $\boldsymbol{x}_i \in \mathbb{R}^d, y \in \mathbb{R}$ and $f$ is an unknown function, modeled using a Gaussian process $f \sim \text{GP}(0, k)$. Here $k$ refers to the kernel or covariance function. This notation will be used across the following section.

## Question 19 (1 point)

The kernel $k: \mathbb{R} \times \mathbb{R} \rightarrow \mathbb{R}$ defined by $k(x, x') = 3e^{(x-x')^2} + 5 \cos(x - x')$ is stationary but not isotropic.

### Options

A) True
B) False

## How to submit

Select the one correct option.

Write your answer to `/app/answers/19.json` as a JSON object with the label of the option you select, in this shape:

```json
{"selected": "<label>"}
```

Only this file is graded.
