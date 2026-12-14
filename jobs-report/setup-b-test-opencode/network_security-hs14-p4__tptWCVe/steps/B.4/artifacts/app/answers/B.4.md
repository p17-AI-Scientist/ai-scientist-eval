# Question B.4: Probability That an Alarm Is False

## Problem Statement

What is the probability that a given alarm is a **false alarm**? In probabilistic terms, we seek:

$$P(\neg M \mid A)$$

the posterior probability that a flow is legitimate given that an alarm has been raised.

## Given Parameters

- $P(M) = 10^{-6}$ — probability a flow is malicious
- $P(\neg M) = 1 - 10^{-6}$ — probability a flow is legitimate
- $P(A \mid M) = 1$ — true positive rate
- $P(A \mid \neg M) = 10^{-5}$ — false positive rate

## Method 1: Bayes' Theorem (Rigorous Derivation)

By Bayes' theorem:

$$P(\neg M \mid A) = \frac{P(A \mid \neg M) \cdot P(\neg M)}{P(A)}$$

The total probability of an alarm is given by the law of total probability:

$$P(A) = P(A \mid M) \cdot P(M) + P(A \mid \neg M) \cdot P(\neg M)$$
$$P(A) = 1 \cdot 10^{-6} + 10^{-5} \cdot (1 - 10^{-6})$$
$$P(A) = 10^{-6} + 10^{-5} - 10^{-11} = 1.1 \times 10^{-5} - 10^{-11}$$

The numerator is:

$$P(A \mid \neg M) \cdot P(\neg M) = 10^{-5} \cdot (1 - 10^{-6}) = 10^{-5} - 10^{-11}$$

Thus:

$$P(\neg M \mid A) = \frac{10^{-5} - 10^{-11}}{10^{-6} + 10^{-5} - 10^{-11}}$$

Since $10^{-11}$ is negligible relative to $10^{-6}$ and $10^{-5}$:

$$P(\neg M \mid A) \approx \frac{10^{-5}}{10^{-6} + 10^{-5}} = \frac{10^{-5}}{1.1 \times 10^{-5}} = \frac{1}{1.1} = \frac{10}{11}$$

More precisely, using the exact values from the expected counts:

$$P(\neg M \mid A) = \frac{\text{expected false alarms}}{\text{expected total alarms}} = \frac{99.9999}{109.9999} \approx 0.9091$$

## Result

$$P(\neg M \mid A) = \frac{10}{11} \approx 90.91\%$$

## Answer

The probability that an alarm is false is **$\dfrac{10}{11}$** (approximately **90.9%**).

## Interpretation

This result is striking: despite the IDS having seemingly strong accuracy metrics (100% detection of malicious flows and only a 0.001% false positive rate), **over 90% of all alarms are false**. This is a well-known consequence of **base rate neglect** (or the base rate fallacy). Because malicious flows are exceedingly rare (only 1 in a million), even a very small false positive rate on the vast majority of legitimate flows swamps the tiny number of true positives. This underscores why alert triage and context enrichment are critical in practice — the raw alarm count is dominated by false positives.
