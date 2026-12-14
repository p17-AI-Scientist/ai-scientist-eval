# Question B.4 — Probability That an Alarm Is False

## Given (from Questions B.1–B.3)

- Total flows per day: $N = 10^7$
- $P(\text{malicious}) = 10^{-6}$
- $P(\text{legitimate}) = 1 - 10^{-6}$
- $P(\text{alarm} \mid \text{malicious}) = 1$
- $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

## Calculation

We seek the **posterior** probability that an alarm is false:

$$
P(\text{legitimate} \mid \text{alarm}) = \frac{P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate})}{P(\text{alarm})}.
$$

By the law of total probability,

$$
\begin{align*}
P(\text{alarm}) &= P(\text{alarm} \mid \text{malicious}) \cdot P(\text{malicious}) \\
&\quad + P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate}) \\
&= 1 \times 10^{-6} + 10^{-5} \times (1 - 10^{-6}) \\
&= 10^{-6} + (10^{-5} - 10^{-11}) \\
&= 1.1 \times 10^{-5} - 10^{-11} \\
&\approx 1.1 \times 10^{-5}.
\end{align*}
$$

The numerator (false-alarm contribution) is:

$$
P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate}) = 10^{-5} \times (1 - 10^{-6}) = 10^{-5} - 10^{-11}.
$$

Thus,

$$
\begin{align*}
P(\text{legitimate} \mid \text{alarm}) &= \frac{10^{-5} - 10^{-11}}{1.1 \times 10^{-5} - 10^{-11}} \\
&= \frac{1 - 10^{-6}}{1.1 - 10^{-6}} \\
&\approx \frac{1}{1.1} \\
&= \frac{10}{11} \\
&\approx 0.9091.
\end{align*}
$$

This can also be seen directly from the expected counts computed in B.2 and B.3:

$$
P(\text{legitimate} \mid \text{alarm}) = \frac{\mathbb{E}[\text{false alarms}]}{\mathbb{E}[\text{total alarms}]} = \frac{99.9999}{109.9999} \approx 0.9091.
$$

## Answer

**The probability that an alarm is false is $\boxed{\dfrac{10}{11} \approx 90.9\%}$.**

---

### Interpretation

Even with seemingly good per-flow specificity ($10^{-5}$ false-alarm rate), because malicious flows are so rare ($10^{-6}$), **the vast majority of alarms are false positives**. This illustrates the well-known challenge in IDS design: achieving high overall alert accuracy requires either extremely low false-positive rates or a high prevalence of malicious activity.
