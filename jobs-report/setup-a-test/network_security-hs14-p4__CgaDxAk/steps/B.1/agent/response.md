

There are **10** malicious flows per day on average.

**Reasoning:**
The expected number of malicious flows is calculated by multiplying the total number of flows observed per day by the probability that any given flow is malicious. By the definition of expected value:

$$ E[\text{malicious flows}] = \text{Total Flows} \times P(\text{malicious}) = 10^7 \times 10^{-6} = 10^{7-6} = 10^1 = 10 $$

Thus, on average, exactly 10 flows out of the $10^7$ daily flows are malicious.