# Question B.2 — Expected Number of False Alarms

## Given

- Total flows per day: $N = 10^7$
- Probability a given flow is malicious: $p = P(\text{malicious}) = 10^{-6}$
- Probability a malicious flow raises an alarm: $P(\text{alarm} \mid \text{malicious}) = 1$
- Probability a legitimate flow raises an alarm: $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

## Calculation

A **false alarm** occurs when a *legitimate* flow raises an alarm. We first determine the expected number of legitimate flows:

$$
\mathbb{E}[\text{legitimate flows}] = N \cdot \bigl(1 - p\bigr) = 10^7 \times (1 - 10^{-6}) = 10^7 \times 0.999999 = 9,\!999,\!990.
$$

Each legitimate flow independently raises an alarm with probability $10^{-5}$, so the expected number of false alarms is:

$$
\mathbb{E}[\text{false alarms}] = 9,\!999,\!990 \times 10^{-5} = 99.9999.
$$

For practical purposes (and since the difference of $0.0001$ is negligible):

$$
\mathbb{E}[\text{false alarms}] \approx 100.
$$

(One may also approximate by noting $p \ll 1$, so $\mathbb{E}[\text{legitimate flows}] \approx 10^7$ and $\mathbb{E}[\text{false alarms}] \approx 10^7 \times 10^{-5} = 100$.)

## Answer

**On average, there are $\boxed{\approx 100}$ false alarms per day.**
