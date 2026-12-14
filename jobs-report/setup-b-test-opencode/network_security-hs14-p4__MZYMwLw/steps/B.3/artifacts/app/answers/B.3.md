# Question B.3 — Expected Total Number of Alarms

## Given

- Total flows per day: $N = 10^7$
- Probability a given flow is malicious: $p = P(\text{malicious}) = 10^{-6}$
- Probability a malicious flow raises an alarm: $P(\text{alarm} \mid \text{malicious}) = 1$
- Probability a legitimate flow raises an alarm: $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

## Calculation

Total alarms = True alarms + False alarms.

### True alarms

The expected number of malicious flows is:

$$
\mathbb{E}[\text{malicious flows}] = 10^7 \times 10^{-6} = 10.
$$

All of them raise an alarm, so:

$$
\mathbb{E}[\text{true alarms}] = 10 \times 1 = 10.
$$

### False alarms (from Question B.2)

The expected number of false alarms is:

$$
\mathbb{E}[\text{false alarms}] = 9,\!999,\!990 \times 10^{-5} = 99.9999.
$$

### Total alarms

$$
\mathbb{E}[\text{total alarms}] = \mathbb{E}[\text{true alarms}] + \mathbb{E}[\text{false alarms}] = 10 + 99.9999 = 109.9999 \approx 110.
$$

## Answer

**On average, there are $\boxed{\approx 110}$ total alarms generated per day.**
