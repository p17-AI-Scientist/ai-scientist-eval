# Answer to Question B.2: Average Number of False Alarms per Day

Given:
- Total number of flows per day, $N = 10^7$
- Probability of a flow being legitimate, $P(\text{legitimate}) = 1 - P(\text{malicious}) = 1 - 10^{-6}$
- Probability that a legitimate flow raises an alarm, $P(\text{alarm} | \text{legitimate}) = 10^{-5}$

The average number of false alarms per day can be calculated using the formula for the expected value of a binomial distribution:

$$E[\text{false alarms}] = N \times P(\text{legitimate}) \times P(\text{alarm} | \text{legitimate})$$

Substituting the given values:

$$E[\text{false alarms}] = 10^7 \times (1 - 10^{-6}) \times 10^{-5}$$

Since $10^{-6}$ is very small compared to 1, $1 - 10^{-6}$ is approximately 1. Therefore, the equation simplifies to:

$$E[\text{false alarms}] \approx 10^7 \times 10^{-5} = 10^{7-5} = 10^2 = 100$$

Therefore, the average number of false alarms per day is 100.