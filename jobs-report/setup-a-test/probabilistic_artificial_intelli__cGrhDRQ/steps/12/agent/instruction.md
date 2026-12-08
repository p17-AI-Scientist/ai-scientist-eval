You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Gaussian Processes: Choice of Kernels (1 point)

## Problem context

Suppose we are given a dataset $\mathcal{D} = \{(\boldsymbol{x}_1, y_1), (\boldsymbol{x}_2, y_2), \dots, (\boldsymbol{x}_n, y_n)\}$. We assume that every label $y_i$ is generated according to

$$y_i = f(\boldsymbol{x}_i) + \varepsilon_i, \quad \varepsilon_i \sim \mathcal{N}(0, \sigma_\varepsilon^2) \qquad (3)$$

where $\boldsymbol{x}_i \in \mathbb{R}^d, y \in \mathbb{R}$ and $f$ is an unknown function, modeled using a Gaussian process $f \sim \text{GP}(0, k)$. Here $k$ refers to the kernel or covariance function. This notation will be used across the following section.

For the following questions, let $n = 10$, and $d = 1$. Given the dataset $\mathcal{D}$, we compute the posterior mean and 95% confidence region for four choices of $k$, with results displayed in Figure 1. We consider the following kernels:

- RBF Kernel: $k(x, x') = \sigma_p^2 \exp\left(-\frac{(x-x')^2}{2l^2}\right)$
- Linear Kernel: $k(x, x') = lxx'$
- Cosine Kernel: $k(x, x') = \cos(2\kappa|x - x'|)$
- Exponential Kernel: $k(x, x') = \exp\left(-\frac{|x-x'|}{l}\right)$

Please match each of the plots below to the corresponding kernel name.

## Question 12 (1 point)

Which plot corresponds to the exponential kernel?

Figures: `/app/images/step-12-1.png`

### Options

A) A
B) B
C) C
D) D

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/12.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
