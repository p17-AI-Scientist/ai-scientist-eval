

**Answer:** 10 malicious flows per day.

**Reasoning:**
Let $N$ represent the total number of flows observed by the IDS in a day, with $N = 10^7$.
Let $p_m$ represent the probability that any given flow is malicious, with $p_m = 10^{-6}$.
The expected number of malicious flows per day, denoted as $E[M]$, is calculated by multiplying the total number of flows by the probability of a single flow being malicious:

$$ E[M] = N \times p_m $$

Substituting the given values:

$$ E[M] = 10^7 \times 10^{-6} $$
$$ E[M] = 10^{7-6} = 10^1 = 10 $$

Thus, on average, there are 10 malicious flows per day.