You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Bayesian optimization (1 point)

## Problem context

In the following Bayesian optimization problem, we are interested in finding the maximum of a function $f$ drawn from a Gaussian process (GP) with zero mean and known kernel $k$. We observe $t$ noisy observations $S_t = \{(\boldsymbol{x}_i, y_i)\}_{i=1}^t$ that satisfy $y_i = f(\boldsymbol{x}_i) + \varepsilon_i$ where $\varepsilon_1, \dots, \varepsilon_t \sim \mathcal{N}(0, \nu^2)$ is i.i.d. Gaussian noise with variance $\nu^2$. By $\mu_t(\boldsymbol{x})$ and $\sigma_t(\boldsymbol{x})$, we denote the posterior mean and standard deviation of $f$ at $(\boldsymbol{x})$, after observing $t$ points $(\boldsymbol{x}_i, y_i)$. To select the next query point $\boldsymbol{x}_{t+1}$, we use the acquisition function
$$a_t(\boldsymbol{x}) = (\mu_t(\boldsymbol{x}) - f_t^* - \zeta)\Phi\left(\frac{\mu_t(\boldsymbol{x}) - f_t^* - \zeta}{\sigma_t(\boldsymbol{x})}\right) + \sigma_t(\boldsymbol{x})\phi\left(\frac{\mu_t(\boldsymbol{x}) - f_t^* - \zeta}{\sigma_t(\boldsymbol{x})}\right),$$
where $\zeta \in \mathbb{R}$ is a chosen hyperparameter and $f_t^*$ designates the maximum of the observed function values across the previously queried points, i.e., $f_t^* := \max_{i=1, \dots, t} y_i$. Here, $\phi$ is the probability density function ($\phi(z) = \frac{1}{\sqrt{2\pi}}e^{-\frac{z^2}{2}}$) and $\Phi$ is the cumulative distribution function ($\Phi(u) = \int_{-\infty}^u \phi(z)dz$) of a standard normal variable. Figure 2 shows the contour plot for the acquisition function $a_t(\boldsymbol{x})$.

## Question 33 (1 point)

An alternative approach to Bayesian Optimization with an acquisition function $a_t(\boldsymbol{x})$ considered above would be Thompson sampling. Indicate whether it is true that for Thompson sampling, the next query point $\boldsymbol{x}_{t+1}$ is selected to maximize the function $\tilde{f}$, which is randomly drawn from $GP(\mu_t, k_t)$.

### Options

A) True
B) False

## How to submit

Select the one correct option.

Write your answer to `/app/answers/33.json` as a JSON object with the label of the option you select, in this shape:

```json
{"selected": "<label>"}
```

Only this file is graded.
