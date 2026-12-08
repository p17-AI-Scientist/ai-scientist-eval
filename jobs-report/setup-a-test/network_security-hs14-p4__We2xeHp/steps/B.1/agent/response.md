

To determine the average number of malicious flows per day, we calculate the expected value based on the total number of flows and the probability of a flow being malicious.

Let $N$ represent the total number of flows observed per day.
Let $p$ represent the probability that a specific flow is malicious.

Given:
$$ N = 10^7 $$
$$ p = 10^{-6} $$

The expected number of malicious flows, denoted as $E[M]$, is calculated by multiplying the total number of flows by the probability of a flow being malicious:

$$ E[M] = N \times p $$

Substituting the given values:

$$ E[M] = 10^7 \times 10^{-6} $$

Applying the laws of exponents ($10^a \times 10^b = 10^{a+b}$):

$$ E[M] = 10^{(7 - 6)} = 10^1 = 10 $$

Therefore, there are on average **10** malicious flows per day.