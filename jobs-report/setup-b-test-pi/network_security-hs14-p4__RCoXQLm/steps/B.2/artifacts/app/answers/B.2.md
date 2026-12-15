# Question B.2

To determine the average number of false alarms generated per day, we need to consider the probability of a legitimate flow raising an alarm and the total number of legitimate flows observed per day.

Given:
- Total number of flows per day, $N = 10^7$
- Probability of any flow being malicious, $P(\text{malicious}) = 10^{-6}$
- Probability of a legitimate flow raising an alarm, $P(\text{alarm} | \text{legitimate}) = 10^{-5}$

First, we calculate the number of legitimate flows per day:

$$ N_{\text{legitimate}} = N \times (1 - P(\text{malicious})) = 10^7 \times (1 - 10^{-6}) \approx 10^7 $$

Next, we calculate the average number of false alarms per day:

$$ E[\text{false alarms}] = N_{\text{legitimate}} \times P(\text{alarm} | \text{legitimate}) \approx 10^7 \times 10^{-5} = 10^{7-5} = 10^2 = 100 $$

Therefore, there are on average 100 false alarms generated per day.