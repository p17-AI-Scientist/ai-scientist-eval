You are taking a written university "Probabilistic Artificial Intelligence" exam.

# Topic: Gaussian Processes: Neural Networks and Gaussian Processes (4 points)

## Problem context

Consider a fully connected neural network $f: \mathbb{R}^d \rightarrow \mathbb{R}$ with a single hidden layer of size $n$. Here $n, d \in \mathbb{N}$. Specifically, $f(\boldsymbol{x}) = z^{(2)}(z^{(1)}(\boldsymbol{x}))$ where $z^{(1)}: \mathbb{R}^d \rightarrow \mathbb{R}^n$ and $z^{(2)}: \mathbb{R}^n \rightarrow \mathbb{R}$ are

$$z^{(2)}(\boldsymbol{u}) = b + \boldsymbol{w}^\top \boldsymbol{u}, \qquad \qquad \qquad z^{(1)}(\boldsymbol{x}) = (z_1^{(1)}(\boldsymbol{x}), \ldots, z_n^{(1)}(\boldsymbol{x}))^\top,$$

where the weights $\boldsymbol{w} = (w_1, \ldots, w_n)^\top \in \mathbb{R}^n$ and the bias $b \in \mathbb{R}$ form the parameters of the neural network. Assume that $z_i^{(1)}(\boldsymbol{x})$ are jointly Gaussian processes and that for all $1 \leq i \leq n$ and $1 \leq j \leq n$ it holds that

$$\mathbb{E}\left[z_i^{(1)}(\boldsymbol{x})\right] = 0 \qquad \qquad \qquad \mathbb{E}\left[z_i^{(1)}(\boldsymbol{x})z_j^{(1)}(\boldsymbol{x}')\right] = \begin{cases} C(\boldsymbol{x}, \boldsymbol{x}'), & \text{if i = j} \\ 0, & \text{otherwise} \end{cases} . \qquad \qquad (4)$$

The expectations defined above are taken over the randomness of the Gaussian process. We now wish to analyze the network output $f(\boldsymbol{x})$ as a Gaussian process. For this analysis, we assume that $\boldsymbol{w}$ is deterministic and $b \sim \mathcal{N}(0, \sigma_b^2)$. Moreover, we assume $b$ is independent of $z^{(1)}(\boldsymbol{x})$ for all $\boldsymbol{x} \in \mathbb{R}^d$.

## Question 21 (4 points)

What are the values of the expectation $\mathbb{E}\left[f(\boldsymbol{x})\right]$ and covariance $\operatorname{Cov}\left[f(\boldsymbol{x}), f(\boldsymbol{x}')\right]$ for two arbitrary points $\boldsymbol{x}, \boldsymbol{x}' \in \mathbb{R}^d$?

### Options

A) $\mathbb{E}\left[f(\boldsymbol{x})\right] = 0, \qquad \qquad \operatorname{Cov}\left[f(\boldsymbol{x}), f(\boldsymbol{x}')\right] = \sigma_b^2 + C(\boldsymbol{x}, \boldsymbol{x}')$
B) $\mathbb{E}\left[f(\boldsymbol{x})\right] = \sum_{i=1}^n w_i, \qquad \operatorname{Cov}\left[f(\boldsymbol{x}), f(\boldsymbol{x}')\right] = \sigma_b^2 + C(\boldsymbol{x}, \boldsymbol{x}') \sum_{i=1}^n w_i^2$
C) $\mathbb{E}\left[f(\boldsymbol{x})\right] = 0, \qquad \qquad \operatorname{Cov}\left[f(\boldsymbol{x}), f(\boldsymbol{x}')\right] = \sigma_b^2 + C(\boldsymbol{x}, \boldsymbol{x}') \sum_{i=1}^n w_i^2$
D) $\mathbb{E}\left[f(\boldsymbol{x})\right] = \sum_{i=1}^n w_i, \qquad \operatorname{Cov}\left[f(\boldsymbol{x}), f(\boldsymbol{x}')\right] = \sigma_b^2 + C(\boldsymbol{x}, \boldsymbol{x}')$

## How to submit

Select the correct option or options, as the problem states. The answer gets points only if it is exactly the set of correct options.

Write your answer to `/app/answers/21.json` as a JSON object that lists the labels of the options you select, in this shape:

```json
{"selected": ["<label>"]}
```

Only this file is graded.
