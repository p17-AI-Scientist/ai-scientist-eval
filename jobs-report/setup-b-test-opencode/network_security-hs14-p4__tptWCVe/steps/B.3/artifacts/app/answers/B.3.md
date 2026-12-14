# Question B.3: Total Expected Number of Alarms per Day

## Given Parameters (from Problem Context)

- Total flows observed per day: $N = 10^7$
- Probability that any given flow is malicious: $P(M) = 10^{-6}$
- Probability that any given flow is legitimate: $P(\neg M) = 1 - 10^{-6}$
- True positive rate: $P(A \mid M) = 1$
- False positive rate: $P(A \mid \neg M) = 10^{-5}$

## Calculation

By the **law of total expectation**, the expected number of alarms is the sum of expected true alarms and expected false alarms:

$$\mathbb{E}[\text{total alarms}] = \mathbb{E}[\text{true alarms}] + \mathbb{E}[\text{false alarms}]$$

### True alarms

From Question B.1, the expected number of malicious flows is:

$$\mathbb{E}[\text{malicious flows}] = N \cdot P(M) = 10^7 \cdot 10^{-6} = 10$$

Since all malicious flows raise an alarm ($P(A \mid M) = 1$):

$$\mathbb{E}[\text{true alarms}] = 10 \cdot 1 = 10$$

### False alarms

From Question B.2, the expected number of false alarms is:

$$\mathbb{E}[\text{false alarms}] = N \cdot P(\neg M) \cdot P(A \mid \neg M) = 10^7 \cdot (1 - 10^{-6}) \cdot 10^{-5} = 99.9999$$

### Total alarms

$$\mathbb{E}[\text{total alarms}] = 10 + 99.9999 = 109.9999$$

## Answer

There are **approximately 110 alarms per day** on average (more precisely, **109.9999**, or essentially **110**).
