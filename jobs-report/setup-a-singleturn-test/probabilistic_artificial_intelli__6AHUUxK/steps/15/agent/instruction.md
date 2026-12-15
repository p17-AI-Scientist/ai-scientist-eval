You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Gaussian Processes: Kernel Hyperparameters (1 point)

## Problem context

Suppose we are given a dataset $\mathcal{D} = \{(\boldsymbol{x}_1, y_1), (\boldsymbol{x}_2, y_2), \dots, (\boldsymbol{x}_n, y_n)\}$. We assume that every label $y_i$ is generated according to

$$y_i = f(\boldsymbol{x}_i) + \varepsilon_i, \quad \varepsilon_i \sim \mathcal{N}(0, \sigma_\varepsilon^2) \qquad (3)$$

where $\boldsymbol{x}_i \in \mathbb{R}^d, y \in \mathbb{R}$ and $f$ is an unknown function, modeled using a Gaussian process $f \sim \text{GP}(0, k)$. Here $k$ refers to the kernel or covariance function. This notation will be used across the following section.

For the following questions, assume we use a zero-mean Gaussian Process $GP(0, k)$ with the RBF kernel $k(\boldsymbol{x}, \boldsymbol{x}') = \sigma_p^2 \exp\left(-\frac{\|\boldsymbol{x}-\boldsymbol{x}'\|_2^2}{2l^2}\right)$ with $\boldsymbol{x}, \boldsymbol{x}' \in \mathbb{R}^d$ for some $d \in \mathbb{N}_+$, and $\sigma_p^2, l > 0$. Indicate whether the following statements are true or false.

## Question 15 (1 point)

For any two points $\boldsymbol{x} \neq \boldsymbol{x}'$ the value of $\mathbb{E}_{f \sim GP(0, k)} [(f(\boldsymbol{x}) - f(\boldsymbol{x}'))^2]$ decreases as $l$ increases?

### Options

A) True
B) False

## How to submit

Select the one correct option.

Write your answer to `/app/answers/15.json` as a JSON object with the label of the option you select, in this shape:

```json
{"selected": "<label>"}
```

Only this file is graded.
