You are taking a written university "Introduction to Machine Learning" exam.

# Topic: Regularization and Probabilistic Modeling (3 points)

## Problem context

Consider the following Bayesian regression model for fitting a quadratic function,
$$y = (\theta_0 + \theta_1 x + \theta_2 x^2) + \varepsilon$$
$$\varepsilon \sim \text{Normal}(0, \sigma^2)$$
$$\theta_i \sim \text{Laplace}(0, s) \text{ for all } i \in \{0, 1, 2\}$$
where $\sigma$ and $s$ are assumed to be known. You are given a dataset $\{(x_i, y_i)\}_{i=1}^n$ generated from this model.

## Problem context

This question has exactly one correct choice. Three points are awarded if the correct choice is identified, negative one point is awarded if a wrong choice is identified and zero points are given if not attempted.

## Question 27 (3 points)

For the given model, MAP estimation may be written as a regularized least squares optimization problem in the following form
$$\arg \min_\theta \sum_{i=1}^n (y_i - h_\theta(x_i))^2 + \lambda C(\theta) \quad (12)$$
where $h_\theta(x) = \theta_0 + \theta_1 x + \theta_2 x^2$. Recall that the density of the Laplace$(0, s)$ distribution is given by
$$p(\theta) = \frac{1}{2s} \exp \left( - \frac{|\theta|}{s} \right).$$
What are the correct expressions for $\lambda$ and $C$ in Equation (12)?

### Options

A) $\lambda = \frac{2}{s\sigma^2}$ and $C(\theta) = - \sum_{i=0}^2 |\theta_i|$
B) $\lambda = \frac{1}{s\sigma^2}$ and $C(\theta) = \sum_{i=0}^2 |\theta_i|$
C) $\lambda = \frac{2\sigma^2}{s}$ and $C(\theta) = \sum_{i=0}^2 |\theta_i|$
D) $\lambda = \frac{\sigma^2}{s}$ and $C(\theta) = - \sum_{i=0}^2 |\theta_i|$

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/27.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
