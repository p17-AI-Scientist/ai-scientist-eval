

The total number of flows observed per day is $N = 10^7$.
The probability that any given flow is malicious is $P(\text{malicious}) = 10^{-6}$.

Assuming each flow's classification is an independent trial, the number of malicious flows per day follows a binomial distribution $B(N, p)$. The expected value (mean) of a binomial distribution is simply the product of the number of trials and the probability of success:
$$ E[\text{malicious flows}] = N \times P(\text{malicious}) = 10^7 \times 10^{-6} = 10^1 = 10. $$

Thus, on average, there are **10** malicious flows per day.