

Given the problem parameters:
- Total number of flows per day ($N$): $10^7$
- Probability that any specific flow is malicious ($P(\text{Malicious})$): $10^{-6}$

To find the average (expected) number of malicious flows per day, we calculate the expected value based on the total number of trials (flows) and the probability of success (being malicious) for each trial.

$$ \text{Expected Malicious Flows} = N \times P(\text{Malicious}) $$

Substituting the given values:

$$ \text{Expected Malicious Flows} = 10^7 \times 10^{-6} $$

Using the laws of exponents ($a^m \times a^n = a^{m+n}$):

$$ \text{Expected Malicious Flows} = 10^{(7 - 6)} $$
$$ \text{Expected Malicious Flows} = 10^1 $$
$$ \text{Expected Malicious Flows} = 10 $$

There are **10** malicious flows per day on average.