# Question B.3

To determine the average number of alarms generated per day, we need to consider both the true alarms (alarms raised by malicious flows) and the false alarms (alarms raised by legitimate flows).

Given:
- Total number of flows per day, $N = 10^7$
- Probability of any flow being malicious, $P(\text{malicious}) = 10^{-6}$
- Probability of a legitimate flow raising an alarm, $P(\text{alarm} | \text{legitimate}) = 10^{-5}$
- Probability that a malicious flow raises an alarm, $P(\text{alarm} | \text{malicious}) = 1$

First, we calculate the average number of true alarms per day:

$$ E[\text{true alarms}] = N \times P(\text{malicious}) \times P(\text{alarm} | \text{malicious}) = 10^7 \times 10^{-6} \times 1 = 10 $$

Next, we calculate the average number of false alarms per day:

$$ E[\text{false alarms}] = N \times (1 - P(\text{malicious})) \times P(\text{alarm} | \text{legitimate}) \approx 10^7 \times 10^{-5} = 100 $$

Finally, we calculate the total average number of alarms per day:

$$ E[\text{total alarms}] = E[\text{true alarms}] + E[\text{false alarms}] = 10 + 100 = 110 $$

Therefore, there are on average 110 alarms generated per day.