# Answer B.2: Expected Number of False Alarms per Day

## Given

- Total flows per day: $N = 10^7$
- Probability that any given flow is malicious: $p = P(\text{malicious}) = 10^{-6}$
- Probability that any given flow is legitimate: $1 - p = 1 - 10^{-6}$
- Probability that a legitimate flow raises an alarm: $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

## Calculation

A **false alarm** is a legitimate flow that the IDS incorrectly flags as malicious.

The number of legitimate flows per day is:

$$
N_{\text{legitimate}} = N \cdot (1 - p) = 10^7 \cdot (1 - 10^{-6}) = 10^7 - 10 = 9,\!999,\!990
$$

The expected number of false alarms is:

$$
\begin{aligned}
E[X_{\text{false}}] &= N_{\text{legitimate}} \cdot P(\text{alarm} \mid \text{legitimate}) \\
&= 9,\!999,\!990 \cdot 10^{-5} \\
&= 99.9999 \approx 100
\end{aligned}
$$

## Answer

On average, there are approximately **100 false alarms per day**.
