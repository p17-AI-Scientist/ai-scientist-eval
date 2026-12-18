# Question B.4: Probability That an Alarm Is False

## Given (from context)

- $P(M) = 10^{-6}$ — prior probability a flow is malicious
- $P(\text{alarm} \mid M) = 1$ — true positive rate
- $P(\text{alarm} \mid \neg M) = 10^{-5}$ — false positive rate

## Solution

We want $P(\neg M \mid \text{alarm})$, the probability that an alarm is a false alarm. By Bayes' theorem:

$$
P(\neg M \mid \text{alarm}) = \frac{P(\text{alarm} \mid \neg M) \cdot P(\neg M)}{P(\text{alarm})}
$$

where

$$
P(\text{alarm}) = P(\text{alarm} \mid M) \cdot P(M) + P(\text{alarm} \mid \neg M) \cdot P(\neg M)
$$

### Step 1: Compute $P(\text{alarm})$

$$
P(\text{alarm}) = 1 \times 10^{-6} + 10^{-5} \times (1 - 10^{-6})
$$

$$
P(\text{alarm}) = 10^{-6} + 10^{-5} \times 0.999999
$$

$$
P(\text{alarm}) = 10^{-6} + 9.99999 \times 10^{-6} = 1.099999 \times 10^{-5}
$$

### Step 2: Compute $P(\neg M \mid \text{alarm})$

$$
P(\neg M \mid \text{alarm}) = \frac{10^{-5} \times 0.999999}{1.099999 \times 10^{-5}} = \frac{9.99999 \times 10^{-6}}{1.099999 \times 10^{-5}}
$$

$$
P(\neg M \mid \text{alarm}) \approx \frac{10^{-5}}{1.1 \times 10^{-5}} = \frac{1}{1.1} = \frac{10}{11} \approx 0.9091
$$

### Cross-check with flow counts

From Questions B.1 and B.2:
- Expected true alarms = $10$
- Expected false alarms = $100$
- Total expected alarms = $110$

$$
P(\neg M \mid \text{alarm}) = \frac{100}{110} = \frac{10}{11}
$$

## Answer

$$
\boxed{P(\text{alarm is false}) = \frac{10}{11} \approx 0.9091}
$$

There is approximately a **90.9% chance** that any given alarm is a false alarm. Despite the seemingly decent accuracies quoted by the IDS vendor, the extremely low prior probability of a malicious flow (1 in a million) means that **the vast majority of alarms are false positives**. This is a direct consequence of the **base rate fallacy**.
