To determine the average number of false alarms generated per day, we need to calculate the expected number of legitimate flows that raise an alarm.

Given:
- Total number of flows per day, \[ N = 10^7 \]
- Probability of a flow being legitimate, \[ P(\text{legitimate}) = 1 - P(\text{malicious}) = 1 - 10^{-6} = 0.999999 \]
- Probability that a legitimate flow raises an alarm, \[ P(\text{alarm} | \text{legitimate}) = 10^{-5} \]

The average number of false alarms per day can be calculated using the formula for the expected value:

\[
E(\text{false alarms}) = N \times P(\text{legitimate}) \times P(\text{alarm} | \text{legitimate})\n\]

Substituting the given values:

\[
E(\text{false alarms}) = 10^7 \times 0.999999 \times 10^{-5}\n\]

Since \[ 0.999999 \] is very close to 1, we can approximate:

\[
E(\text{false alarms}) \approx 10^7 \times 10^{-5} = 10^{7-5} = 10^2 = 100\n\]

Therefore, the average number of false alarms generated per day is approximately 100.