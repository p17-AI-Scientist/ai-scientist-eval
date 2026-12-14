# Question B.2: Expected Number of False Alarms per Day

## Given Parameters (from Problem Context)

- Total flows observed per day: $N = 10^7$
- Probability that any given flow is malicious: $P(M) = 10^{-6}$
- Probability that any given flow is legitimate: $P(\neg M) = 1 - 10^{-6}$
- False positive rate (alarm probability for a legitimate flow): $P(A \mid \neg M) = 10^{-5}$

## Calculation

A **false alarm** occurs when a legitimate flow raises an alarm. Let $Y$ denote the number of false alarms per day.

First, compute the expected number of legitimate flows:

$$\mathbb{E}[\text{legitimate flows}] = N \cdot P(\neg M) = 10^7 \cdot (1 - 10^{-6}) = 10^7 - 10^7 \cdot 10^{-6} = 10^7 - 10 = 9,\!999,\!990$$

Each legitimate flow independently raises an alarm with probability $P(A \mid \neg M) = 10^{-5}$. The expected number of false alarms is therefore:

$$\mathbb{E}[Y] = \mathbb{E}[\text{legitimate flows}] \cdot P(A \mid \neg M)$$
$$\mathbb{E}[Y] = 10^7 \cdot (1 - 10^{-6}) \cdot 10^{-5}$$
$$\mathbb{E}[Y] = 10^7 \cdot 10^{-5} - 10^7 \cdot 10^{-6} \cdot 10^{-5}$$
$$\mathbb{E}[Y] = 100 - 10^{-4} = 100 - 0.0001 = 99.9999$$

## Answer

There are **approximately 100 false alarms per day** on average (more precisely, **99.9999**, or essentially **100**).
