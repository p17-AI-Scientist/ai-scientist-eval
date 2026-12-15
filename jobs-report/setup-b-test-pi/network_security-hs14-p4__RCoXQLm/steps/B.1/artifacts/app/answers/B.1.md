# Question B.1

To determine the average number of malicious flows per day, we can use the given probability of a flow being malicious and the total number of flows observed per day.

Given:
- Total number of flows per day, $N = 10^7$
- Probability of any flow being malicious, $P(\text{malicious}) = 10^{-6}$

The average number of malicious flows per day can be calculated using the formula for the expected value:

$$ E[\text{malicious flows}] = N \times P(\text{malicious}) $$

Substituting the given values:

$$ E[\text{malicious flows}] = 10^7 \times 10^{-6} = 10^{7-6} = 10^1 = 10 $$

Therefore, there are on average 10 malicious flows per day.