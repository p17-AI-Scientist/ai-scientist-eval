# Question B.1: Expected Number of Malicious Flows

## Given

- Total number of flows per day: $N = 10^7$
- Probability a flow is malicious: $P(\text{malicious}) = 10^{-6}$
- Probability a malicious flow raises an alarm: $P(\text{alarm} \mid \text{malicious}) = 1$
- Probability a legitimate flow raises an alarm: $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

## Solution

The expected number of malicious flows per day is the total number of flows multiplied by the probability that any individual flow is malicious:

$$\mathbb{E}[\text{malicious flows}] = N \times P(\text{malicious})$$

Substituting the given values:

$$\mathbb{E}[\text{malicious flows}] = 10^7 \times 10^{-6} = 10^{7 - 6} = 10^1 = 10$$

## Answer

On average, there are **10 malicious flows per day**.
