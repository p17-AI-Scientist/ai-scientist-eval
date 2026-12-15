# Answer to Question B.1

Let $N = 10^7$ denote the total number of flows observed per day, and let $p = 10^{-6}$ denote the probability that any individual flow is malicious.

Define indicator random variables $X_i$ for $i = 1, 2, \dots, N$, where

$$X_i = \begin{cases}
1 & \text{if flow } i \text{ is malicious} \\
0 & \text{otherwise}
\end{cases}$$

Then $X_i \sim \text{Bernoulli}(p)$, so $\mathbb{E}[X_i] = p = 10^{-6}$.

Let $X = \sum_{i=1}^{N} X_i$ denote the total number of malicious flows per day. By linearity of expectation,

$$\mathbb{E}[X] = \sum_{i=1}^{N} \mathbb{E}[X_i] = N \cdot p = 10^7 \times 10^{-6} = 10.$$

**Answer: On average, there are 10 malicious flows per day.**
