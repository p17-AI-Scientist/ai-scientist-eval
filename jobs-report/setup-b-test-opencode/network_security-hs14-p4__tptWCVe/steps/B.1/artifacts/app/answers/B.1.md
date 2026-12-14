# Question B.1: Expected Number of Malicious Flows per Day

## Given Parameters

- Total flows observed per day: $N = 10^7$
- Probability that any given flow is malicious: $P(M) = 10^{-6}$
- True positive rate (detection probability for malicious flows): $P(A \mid M) = 1$
- False positive rate (alarm probability for legitimate flows): $P(A \mid \neg M) = 10^{-5}$

## Calculation

Let $X$ be the number of malicious flows per day. Each flow independently has probability $P(M) = 10^{-6}$ of being malicious. Therefore, $X$ follows a binomial distribution:

$$X \sim \mathrm{Binomial}(N = 10^7,\; p = 10^{-6})$$

The expected number of malicious flows is:

$$\mathbb{E}[X] = N \cdot P(M) = 10^7 \cdot 10^{-6} = 10^1 = 10$$

## Answer

There are **10 malicious flows per day** on average.
