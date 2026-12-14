# Question B.2 (0.5 points)

How many false alarms will be generated per day, on average?

## Answer

To determine the average number of false alarms generated per day, we need to calculate the expected number of legitimate flows that raise an alarm.

### Given:
- Total number of flows per day, \[ N = 10^7 \]
- Probability of a flow being legitimate, \[ P(\text{legitimate}) = 1 - P(\text{malicious}) = 1 - 10^{-6} \]
- Probability that a legitimate flow raises an alarm, \[ P(\text{alarm} | \text{legitimate}) = 10^{-5} \]

### Calculation:
The average number of false alarms per day can be calculated using the formula for the expected value of a binomial distribution, which is \[ N \times P(\text{legitimate}) \times P(\text{alarm} | \text{legitimate}) \].

\[
\text{Average number of false alarms} = N \times P(\text{legitimate}) \times P(\text{alarm} | \text{legitimate})\n\]

\[
\text{Average number of false alarms} = 10^7 \times (1 - 10^{-6}) \times 10^{-5}\n\]

Since \[ 10^{-6} \] is very small compared to 1, \[ 1 - 10^{-6} \] is approximately 1. Therefore, the calculation simplifies to:

\[
\text{Average number of false alarms} \approx 10^7 \times 10^{-5} = 10^{7-5} = 10^2 = 100
\]

### Answer:
On average, there are 100 false alarms per day.