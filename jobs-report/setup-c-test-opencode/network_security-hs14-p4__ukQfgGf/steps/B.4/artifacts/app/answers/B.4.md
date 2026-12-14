# Answer B.4: Probability That an Alarm Is False

## Question

What is $P(\text{alarm is false})$? Equivalently: given that an alarm has been raised, what is the probability it is a false alarm? This is the **false discovery rate** (not to be confused with the false positive rate $P(\text{alarm} \mid \text{legitimate})$).

## Calculation

From B.2 and B.3:

- Expected true positives: $E[X_{\text{tp}}] = 10^7 \cdot 10^{-6} \cdot 1 = 10$
- Expected false alarms: $E[X_{\text{fa}}] = 9,\!999,\!990 \cdot 10^{-5} = 99.9999$
- Expected total alarms: $E[X_{\text{total}}] = 10 + 99.9999 = 109.9999$

By definition:

$$
\begin{aligned}
P(\text{alarm is false}) &= \frac{E[X_{\text{fa}}]}{E[X_{\text{total}}]} \\
&= \frac{99.9999}{109.9999} \\
&\approx 0.9091 \\
&\approx \frac{10}{11}
\end{aligned}
$$

(Exact fraction: $\dfrac{999,\!999}{1,\!099,\!999} \approx 0.909091$)

## Interpretation

About **90.9 % of all alarms are false**. This striking result highlights the **base rate fallacy**: although the IDS has very low false positive rates ($10^{-5}$) and perfect detection sensitivity (1), the overwhelming majority of flows are legitimate, so false alarms vastly outnumber true positives.

## Answer

The probability that an alarm is false is approximately **0.909** (or **10/11**).
