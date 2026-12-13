# Question B.2: Expected Number of False Alarms per Day

## Solution

### Given (from context)

- Total flows per day: $N = 10^7$.
- Prior probability that a flow is malicious: $P(M) = 10^{-6}$.
- Prior probability that a flow is legitimate: $P(L) = 1 - P(M) = 1 - 10^{-6}$.
- False alarm rate: $P(A \mid L) = 10^{-5}$, where $A$ denotes "raises an alarm" and $L$ denotes "legitimate flow."

### Derivation

A **false alarm** occurs when a *legitimate* flow raises an alarm. Let $F$ be the random variable representing the number of false alarms in one day.

The number of legitimate flows out of $N$ total is:

$$
N_L \sim \operatorname{Binomial}\!\bigl(n = 10^7,\; p = 1 - 10^{-6}\bigr),
$$

with expected value:

$$
\mathbb{E}[N_L] = N \cdot P(L) = 10^7 \times (1 - 10^{-6}) = 10^7 - 10 = 9\,999\,990.
$$

Conditional on a flow being legitimate, the probability it triggers an alarm is $10^{-5}$. Therefore, the expected number of false alarms is:

$$
\mathbb{E}[F] = \mathbb{E}[N_L] \times P(A \mid L) = 9\,999\,990 \times 10^{-5} = 99.9999.
$$

### Intuition check

Since $P(M) = 10^{-6}$ is negligibly small compared to $1$, we can approximate $P(L) \approx 1$, yielding:

$$
\mathbb{E}[F] \approx N \cdot P(A \mid L) = 10^7 \times 10^{-5} = 100.
$$

The exact value differs from 100 by only $0.0001$, confirming the approximation is excellent.

### Answer

**On average, there are 99.9999 (≈ 100) false alarms per day.**
