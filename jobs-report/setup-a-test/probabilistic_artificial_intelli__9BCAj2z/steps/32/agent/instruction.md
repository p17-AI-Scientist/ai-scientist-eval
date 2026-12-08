You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Bayesian optimization (4 points)

## Problem context

In the following Bayesian optimization problem, we are interested in finding the maximum of a function $f$ drawn from a Gaussian process (GP) with zero mean and known kernel $k$. We observe $t$ noisy observations $S_t = \{(\boldsymbol{x}_i, y_i)\}_{i=1}^t$ that satisfy $y_i = f(\boldsymbol{x}_i) + \varepsilon_i$ where $\varepsilon_1, \dots, \varepsilon_t \sim \mathcal{N}(0, \nu^2)$ is i.i.d. Gaussian noise with variance $\nu^2$. By $\mu_t(\boldsymbol{x})$ and $\sigma_t(\boldsymbol{x})$, we denote the posterior mean and standard deviation of $f$ at $(\boldsymbol{x})$, after observing $t$ points $(\boldsymbol{x}_i, y_i)$. To select the next query point $\boldsymbol{x}_{t+1}$, we use the acquisition function
$$a_t(\boldsymbol{x}) = (\mu_t(\boldsymbol{x}) - f_t^* - \zeta)\Phi\left(\frac{\mu_t(\boldsymbol{x}) - f_t^* - \zeta}{\sigma_t(\boldsymbol{x})}\right) + \sigma_t(\boldsymbol{x})\phi\left(\frac{\mu_t(\boldsymbol{x}) - f_t^* - \zeta}{\sigma_t(\boldsymbol{x})}\right),$$
where $\zeta \in \mathbb{R}$ is a chosen hyperparameter and $f_t^*$ designates the maximum of the observed function values across the previously queried points, i.e., $f_t^* := \max_{i=1, \dots, t} y_i$. Here, $\phi$ is the probability density function ($\phi(z) = \frac{1}{\sqrt{2\pi}}e^{-\frac{z^2}{2}}$) and $\Phi$ is the cumulative distribution function ($\Phi(u) = \int_{-\infty}^u \phi(z)dz$) of a standard normal variable. Figure 2 shows the contour plot for the acquisition function $a_t(\boldsymbol{x})$.

## Question 32 (4 points)

How does the search behavior of the optimization algorithm change for larger values of $\zeta$?

Figures: `/app/images/step-32-1.png`

### Options

A) $\zeta$ does not have any effect on the search behavior of the algorithm.
B) The algorithm will become less explorative and more exploitative for larger values of $\zeta$.
C) The algorithm will become more explorative and tend to focus on points in regions with larger uncertainty for larger values of $\zeta$.
D) The algorithm will become less explorative and less exploitative for larger values of $\zeta$.

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/32.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
