# Question B.2: Expected Number of False Alarms

## Given

- Total number of flows per day: $N = 10^7$
- Probability a flow is malicious: $P(\text{malicious}) = 10^{-6}$
- Probability a flow is legitimate: $P(\text{legitimate}) = 1 - 10^{-6}$
- Probability a legitimate flow raises an alarm (false alarm rate): $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

## Solution

A **false alarm** occurs when a legitimate flow incorrectly raises an alarm. The expected number of false alarms is the expected number of legitimate flows multiplied by the false alarm probability:

$$\mathbb{E}[\text{false alarms}] = N \times P(\text{legitimate}) \times P(\text{alarm} \mid \text{legitimate})$$

The number of legitimate flows per day is:

$$N \times P(\text{legitimate}) = 10^7 \times (1 - 10^{-6}) = 10^7 - 10^7 \times 10^{-6} = 10^7 - 10 = 9,\!999,\!990$$

The expected number of false alarms is:

$$\mathbb{E}[\text{false alarms}] = 9,\!999,\!990 \times 10^{-5}$$

$$= (10^7 - 10) \times 10^{-5} = 10^7 \times 10^{-5} - 10 \times 10^{-5}$$

$$= 10^{7-5} - 10^{1-5} = 10^2 - 10^{-4} = 100 - 0.0001 = 99.9999$$

Since we are dealing with discrete flows, we round to the nearest integer for interpretation, giving approximately **100 false alarms per day**.

## Answer

On average, there are **99.9999** (approximately **100**) false alarms per day.
