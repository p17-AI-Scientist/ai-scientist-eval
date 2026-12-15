# Answer to Question B.4

## Problem

Given an IDS that raises an alarm, what is the probability that the alarm is false? In other words, we seek

$$P(\text{legitimate} \mid \text{alarm}).$$

## Setup (from earlier parts)

- Total flows per day: $N = 10^7$
- Probability a flow is malicious: $P(\text{malicious}) = 10^{-6}$
- Probability a flow is legitimate: $P(\text{legitimate}) = 1 - 10^{-6}$
- Detection rate: $P(\text{alarm} \mid \text{malicious}) = 1$
- False positive rate: $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

## Solution via Bayes' Theorem

By Bayes' theorem:

$$P(\text{legitimate} \mid \text{alarm}) = \frac{P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate})}{P(\text{alarm})}$$

### Step 1: Compute $P(\text{alarm})$ by the law of total probability

$$\begin{aligned}
P(\text{alarm}) &= P(\text{alarm} \mid \text{malicious}) \cdot P(\text{malicious}) + P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate}) \\
&= 1 \cdot 10^{-6} + 10^{-5} \cdot (1 - 10^{-6}) \\
&= 10^{-6} + 10^{-5} - 10^{-11} \\
&= \frac{10^5}{10^{11}} + \frac{10^6}{10^{11}} - \frac{1}{10^{11}} \\
&= \frac{100000 + 1000000 - 1}{10^{11}} \\
&= \frac{1099999}{10^{11}}
\end{aligned}$$

### Step 2: Compute the numerator

$$\begin{aligned}
P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate}) &= 10^{-5} \cdot (1 - 10^{-6}) \\
&= 10^{-5} - 10^{-11} \\
&= \frac{10^6}{10^{11}} - \frac{1}{10^{11}} \\
&= \frac{999999}{10^{11}}
\end{aligned}$$

### Step 3: Apply Bayes' theorem

$$\begin{aligned}
P(\text{legitimate} \mid \text{alarm}) &= \frac{999999 / 10^{11}}{1099999 / 10^{11}} \\
&= \frac{999999}{1099999} \\
&\approx 0.909091
\end{aligned}$$

## Alternative verification using expected counts

From Questions B.2 and B.3:
- Expected number of false alarms per day: $99.9999$
- Expected total alarms per day: $109.9999$

Thus:

$$P(\text{false} \mid \text{alarm}) = \frac{\text{expected false alarms}}{\text{expected total alarms}} = \frac{99.9999}{109.9999} = \frac{999999}{1099999} \approx 0.909091.$$

## Answer

$$\boxed{P(\text{alarm is false}) = \frac{999999}{1099999} \approx 0.9091 \text{ (approximately 90.91\%)}}$$

Despite the seemingly high accuracy of the IDS (perfect detection of malicious flows and a false positive rate of only $10^{-5}$), **roughly 91% of all alarms are false positives**. This is because the base rate of malicious flows is extremely low ($10^{-6}$), so the overwhelming majority of alarms originate from the vast number of legitimate flows.
