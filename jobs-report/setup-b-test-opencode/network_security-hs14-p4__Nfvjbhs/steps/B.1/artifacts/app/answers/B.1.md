# Question B.1: Expected Number of Malicious Flows per Day

## Solution

### Given

- Total number of flows observed per day: $N = 10^7$.
- Prior probability that any single flow is malicious: $P(M) = 10^{-6}$.
- Detection probability (true positive rate): $P(A \mid M) = 1$.
- False alarm rate: $P(A \mid L) = 10^{-5}$, where $L$ denotes a legitimate flow.

### Derivation

Let $X$ be the random variable representing the number of malicious flows among the $N = 10^7$ flows observed in a day.

Assuming each flow is independently malicious with probability $P(M) = 10^{-6}$, the variable $X$ follows a binomial distribution:

$$
X \sim \operatorname{Binomial}\!\bigl(n = 10^7,\; p = 10^{-6}\bigr).
$$

The expected (average) number of malicious flows is the mean of this distribution:

$$
\mathbb{E}[X] = n \cdot p = 10^7 \times 10^{-6} = 10.
$$

Alternatively, using indicator variables, let $I_j$ be the indicator that flow $j$ is malicious ($I_j = 1$ if flow $j$ is malicious, $0$ otherwise). Then:

$$
X = \sum_{j=1}^{10^7} I_j, \qquad \mathbb{E}[I_j] = P(M) = 10^{-6},
$$

and by linearity of expectation:

$$
\mathbb{E}[X] = \sum_{j=1}^{10^7} \mathbb{E}[I_j] = 10^7 \times 10^{-6} = 10.
$$

### Answer

**On average, there are 10 malicious flows per day.**
