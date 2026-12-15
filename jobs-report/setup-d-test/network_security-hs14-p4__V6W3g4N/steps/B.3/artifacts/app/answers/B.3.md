# Answer to Question B.3

## Definitions

- Let $N = 10^7$ be the total number of flows observed per day.
- Let $p_{\text{mal}} = 10^{-6}$ be the probability that any flow is malicious.
- Let $p_{\text{leg}} = 1 - p_{\text{mal}} = 1 - 10^{-6}$ be the probability that any flow is legitimate.
- Let $P(\text{alarm} \mid \text{malicious}) = 1$ be the detection rate (all malicious flows trigger an alarm).
- Let $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$ be the false positive rate.

## Total Alarms

The total number of alarms per day is the sum of **true alarms** (from malicious flows) and **false alarms** (from legitimate flows).

### True Alarms

From Question B.1, the expected number of malicious flows per day is:

$$\mathbb{E}[X_{\text{mal}}] = N \cdot p_{\text{mal}} = 10^7 \times 10^{-6} = 10$$

Since every malicious flow raises an alarm ($P(\text{alarm} \mid \text{malicious}) = 1$), the expected number of true alarms is:

$$\mathbb{E}[\text{true alarms}] = 10 \times 1 = 10$$

### False Alarms

From Question B.2, the expected number of false alarms per day is:

$$\mathbb{E}[\text{false alarms}] = N \cdot (1 - 10^{-6}) \cdot 10^{-5} = 10^7 \times (1 - 10^{-6}) \times 10^{-5} = 99.9999$$

### Total

By linearity of expectation, the total expected number of alarms per day is:

$$\mathbb{E}[\text{total alarms}] = \mathbb{E}[\text{true alarms}] + \mathbb{E}[\text{false alarms}] = 10 + 99.9999 = 109.9999$$

**Answer: On average, there are $109.9999 \approx 110$ alarms per day.**
