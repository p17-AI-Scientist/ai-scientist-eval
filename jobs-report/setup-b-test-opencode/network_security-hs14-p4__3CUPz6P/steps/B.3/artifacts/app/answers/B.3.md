# Question B.3 (0.5 points)

How many alarms will be generated in total per day, on average?

## Answer

To determine the average number of alarms generated per day, we need to calculate the total number of alarms, which includes both true alarms (from malicious flows) and false alarms (from legitimate flows).

### Given:
- Total number of flows per day, \[ N = 10^7 \]
- Probability of any flow being malicious, \[ P(\text{malicious}) = 10^{-6} \]
- Probability that a malicious flow raises an alarm, \[ P(\text{alarm} | \text{malicious}) = 1 \]
- Probability of a flow being legitimate, \[ P(\text{legitimate}) = 1 - P(\text{malicious}) = 1 - 10^{-6} \]
- Probability that a legitimate flow raises an alarm, \[ P(\text{alarm} | \text{legitimate}) = 10^{-5} \]

### Calculation:
The average number of true alarms (from malicious flows) per day is:
\[
\text{Average number of true alarms} = N \times P(\text{malicious}) \times P(\text{alarm} | \text{malicious}) = 10^7 \times 10^{-6} \times 1 = 10
\]

The average number of false alarms (from legitimate flows) per day is:
\[
\text{Average number of false alarms} = N \times P(\text{legitimate}) \times P(\text{alarm} | \text{legitimate}) \approx 10^7 \times 10^{-5} = 100
\]

The total average number of alarms per day is the sum of true alarms and false alarms:
\[
\text{Total average number of alarms} = \text{Average number of true alarms} + \text{Average number of false alarms} = 10 + 100 = 110
\]

### Answer:
On average, there are 110 alarms generated in total per day.