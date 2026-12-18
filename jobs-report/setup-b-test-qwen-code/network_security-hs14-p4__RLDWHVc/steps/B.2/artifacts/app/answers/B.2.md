# Question B.2: Average Number of False Alarms per Day

## Given (from context)

- Total flows per day: $N = 10^7$
- Probability a flow is malicious: $P(M) = 10^{-6}$
- False positive rate: $P(\text{alarm} \mid \neg M) = 10^{-5}$

## Solution

False alarms arise from **legitimate** (non-malicious) flows that trigger an alarm.

Number of legitimate flows per day:

$$
N_{\neg M} = N \cdot P(\neg M) = 10^7 \times (1 - 10^{-6}) = 10^7 \times 0.999999 = 9,\!999,\!990
$$

Expected number of false alarms:

$$
\mathbb{E}[\text{false alarms}] = N_{\neg M} \cdot P(\text{alarm} \mid \neg M) = 9,\!999,\!990 \times 10^{-5} = 99.9999
$$

Rounding to the nearest whole number:

$$
\mathbb{E}[\text{false alarms}] \approx 100
$$

## Answer

**Approximately 100 false alarms per day, on average.**

> **Note:** The expected number of true alarms (from malicious flows) is $10^7 \times 10^{-6} \times 1 = 10$ (from Question B.1). Thus, the vast majority of alarms (~100 out of ~110) are false positives, illustrating the **base rate fallacy**: even with high detection accuracy, if the prior probability of the event of interest is very low, false alarms will far outnumber true detections.
