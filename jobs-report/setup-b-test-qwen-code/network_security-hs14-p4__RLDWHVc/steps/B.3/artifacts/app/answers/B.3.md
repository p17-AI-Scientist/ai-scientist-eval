# Question B.3: Total Number of Alarms per Day, on Average

## Given (from context)

- Total flows per day: $N = 10^7$
- Probability a flow is malicious: $P(M) = 10^{-6}$
- True positive rate: $P(\text{alarm} \mid M) = 1$
- False positive rate: $P(\text{alarm} \mid \neg M) = 10^{-5}$

## Solution

Total alarms consist of **true alarms** (from malicious flows) and **false alarms** (from legitimate flows).

### True alarms (from B.1)

$$
\mathbb{E}[\text{true alarms}] = N \cdot P(M) \cdot P(\text{alarm} \mid M) = 10^7 \times 10^{-6} \times 1 = 10
$$

### False alarms (from B.2)

$$
\mathbb{E}[\text{false alarms}] = N \cdot P(\neg M) \cdot P(\text{alarm} \mid \neg M) = 10^7 \times (1 - 10^{-6}) \times 10^{-5} \approx 100
$$

### Total alarms

By linearity of expectation:

$$
\mathbb{E}[\text{total alarms}] = \mathbb{E}[\text{true alarms}] + \mathbb{E}[\text{false alarms}] = 10 + 100 = 110
$$

## Answer

**110 alarms per day, on average.**
