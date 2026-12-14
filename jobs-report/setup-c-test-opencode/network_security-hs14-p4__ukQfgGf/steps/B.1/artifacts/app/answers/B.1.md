# Answer B.1: Expected Number of Malicious Flows per Day

## Given

- Total flows per day: $N = 10^7$
- Probability that any given flow is malicious: $p = P(\text{malicious}) = 10^{-6}$
- Detection sensitivity: $P(\text{alarm} \mid \text{malicious}) = 1$ (not needed for this sub-question)
- False alarm rate: $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$ (not needed for this sub-question)

## Calculation

The number of malicious flows per day follows a **binomial distribution** $B(n, p)$ where $n = 10^7$ and $p = 10^{-6}$.

The **expected value** is:

$$
E[X] = n \cdot p = 10^7 \cdot 10^{-6} = 10^1 = 10
$$

## Answer

On average, there are **10 malicious flows per day**.
