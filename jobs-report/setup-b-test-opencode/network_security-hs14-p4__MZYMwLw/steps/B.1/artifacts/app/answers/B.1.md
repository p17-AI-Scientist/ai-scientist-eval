# Question B.1 — Expected Number of Malicious Flows

## Given

- Total flows per day: $N = 10^7$
- Probability a given flow is malicious: $p = P(\text{malicious}) = 10^{-6}$
- Probability a malicious flow raises an alarm: $P(\text{alarm} \mid \text{malicious}) = 1$
- Probability a legitimate flow raises an alarm: $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

## Calculation

Let $X$ be the random variable representing the number of malicious flows observed in a day. Each of the $N$ flows is independently malicious with probability $p$, so $X \sim \text{Binomial}(N, p)$.

The expected number of malicious flows per day is:

$$
\mathbb{E}[X] = N \cdot p = 10^7 \times 10^{-6} = 10^1 = 10.
$$

## Answer

**On average, there are $\boxed{10}$ malicious flows per day.**
