# Question B.1: Average Number of Malicious Flows per Day

## Given

- Total flows per day: $N = 10^7$
- Probability a flow is malicious: $P(M) = 10^{-6}$
- True positive rate: $P(\text{alarm} \mid M) = 1$
- False positive rate: $P(\text{alarm} \mid \neg M) = 10^{-5}$

## Solution

The expected (average) number of malicious flows per day is:

$$
\mathbb{E}[\text{malicious flows}] = N \cdot P(M) = 10^7 \times 10^{-6} = 10^1 = 10
$$

## Answer

**10 malicious flows per day, on average.**
