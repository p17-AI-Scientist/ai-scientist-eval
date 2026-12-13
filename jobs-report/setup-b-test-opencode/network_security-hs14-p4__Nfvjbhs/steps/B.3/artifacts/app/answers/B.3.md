# Question B.3: Total Expected Number of Alarms per Day

## Solution

### Given (from context)

- Total flows per day: $N = 10^7$.
- Probability a flow is malicious: $P(M) = 10^{-6}$.
- Probability a flow is legitimate: $P(L) = 1 - 10^{-6}$.
- True positive rate: $P(A \mid M) = 1$ (all malicious flows raise an alarm).
- False alarm rate: $P(A \mid L) = 10^{-5}$.

### Derivation

The total number of alarms $T$ is the sum of **true positives** (malicious flows that raise an alarm) and **false positives** (legitimate flows that raise an alarm). By linearity of expectation:

$$
\mathbb{E}[T] = \mathbb{E}[T_{\text{true}}] + \mathbb{E}[T_{\text{false}}].
$$

**True positives.** The expected number of malicious flows is $10^7 \times 10^{-6} = 10$, and every malicious flow raises an alarm:

$$
\mathbb{E}[T_{\text{true}}] = 10^7 \times 10^{-6} \times 1 = 10.
$$

**False positives (from Question B.2).** The expected number of legitimate flows is $10^7 \times (1 - 10^{-6}) = 9\,999\,990$, and each raises an alarm with probability $10^{-5}$:

$$
\mathbb{E}[T_{\text{false}}] = 9\,999\,990 \times 10^{-5} = 99.9999.
$$

**Total:**

$$
\mathbb{E}[T] = 10 + 99.9999 = 109.9999.
$$

### Alternative derivation via total probability

By the law of total probability, the unconditional probability that any single flow raises an alarm is:

$$
P(A) = P(A \mid M) \cdot P(M) + P(A \mid L) \cdot P(L).
$$

Substituting:

$$
P(A) = 1 \times 10^{-6} + 10^{-5} \times (1 - 10^{-6}) = 10^{-6} + 10^{-5} - 10^{-11} = 1.1 \times 10^{-5} - 10^{-11}.
$$

The expected total alarms per day is:

$$
\mathbb{E}[T] = N \cdot P(A) = 10^7 \times (1.1 \times 10^{-5} - 10^{-11}) = 110 - 0.0001 = 109.9999.
$$

### Answer

**On average, there are 109.9999 (≈ 110) alarms per day.**

Note that of these ~110 alarms, only ~10 are true positives and ~100 are false alarms. The **positive predictive value** (PPV) is therefore approximately $10/110 \approx 9\%$, meaning only about 1 in 11 alarms corresponds to a real threat.
