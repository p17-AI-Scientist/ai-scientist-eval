You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Variational Inference and MCMC (4 points)

## Question 27 (4 points)

Let $p$ be the uniform distribution on $[-0.5, 0.5]$. Which one of the following statements about the ELBO is true?

### Options

A) Let $\mathcal{Q}$ be the family of all Gaussian distributions with mean 0 and variance $\sigma > 0$. Consider the ELBO approximation:

$$\min_{q \in \mathcal{Q}} KL(q||p).$$

Then there exists a $q^* \in \mathcal{Q}$ such that $KL(q^*||p) < \infty$ and $q^*$ solves the above objective
B) Let $\mathcal{Q}$ be the family of all Gaussian distributions with mean 0 and variance $\sigma > 0$. Consider an ELBO approximation where the order of $p$ and $q$ in the KL exchanged, i.e.:

$$\min_{q \in \mathcal{Q}} KL(p||q).$$

Then there exists a $q \in \mathcal{Q}$ such that $KL(p||q) = \infty$
C) Let $\mathcal{Q}$ be the family of all Gaussian distributions with variance 1. Consider the ELBO approximation:

$$\min_{q \in \mathcal{Q}} KL(q||p).$$

Then there exists a $q^* \in \mathcal{Q}$ such that $KL(q^*||p) < \infty$ and $q^*$ solves the above objective
D) Let $\mathcal{Q}$ be the family of all Gaussian distributions with variance 1. Consider the ELBO approximation where the order of $p$ and $q$ in the KL exchanged, i.e.:

$$\min_{q \in \mathcal{Q}} KL(p||q).$$

Then there exists a $q^* \in \mathcal{Q}$ such that $KL(p||q^*) < \infty$ and $q^*$ solves the above objective

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/27.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
