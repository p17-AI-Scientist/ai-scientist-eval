# Answer B.3: Expected Number of Total Alarms per Day

## Given (from context)

- Total flows per day: $N = 10^7$
- $P(\text{malicious}) = 10^{-6}$
- $P(\text{alarm} \mid \text{malicious}) = 1$ (all malicious flows raise an alarm)
- $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$ (false alarm rate)

## Calculation

Total alarms consist of two components: **true positives** (malicious flows that raise an alarm) and **false alarms** (legitimate flows that raise an alarm).

### True Positives

$$
E[X_{\text{tp}}] = N \cdot P(\text{malicious}) \cdot P(\text{alarm} \mid \text{malicious}) = 10^7 \cdot 10^{-6} \cdot 1 = 10
$$

### False Alarms (from B.2)

$$
E[X_{\text{fa}}] = N \cdot (1 - 10^{-6}) \cdot 10^{-5} = 9,\!999,\!990 \cdot 10^{-5} = 99.9999
$$

### Total Alarms

$$
\begin{aligned}
E[X_{\text{total}}] &= E[X_{\text{tp}}] + E[X_{\text{fa}}] \\
&= 10 + 99.9999 \\
&= 109.9999 \approx 110
\end{aligned}
$$

## Answer

On average, approximately **110 alarms** will be generated per day.
