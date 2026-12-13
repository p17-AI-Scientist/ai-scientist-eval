# Question B.4: Probability That an Alarm Is False

## Solution

### Problem statement

We are asked for the probability that an alarm is **false**, i.e., the alarm was raised by a *legitimate* flow. In probabilistic notation:

$$
P(L \mid A),
$$

the posterior probability that a flow is legitimate given that an alarm was triggered.

### Method 1: Using Bayes' Theorem

By Bayes' theorem:

$$
P(L \mid A) = \frac{P(A \mid L) \, P(L)}{P(A)},
$$

where $P(A)$ is the unconditional probability of an alarm, which we computed in Question B.3:

$$
P(A) = P(A \mid M) \, P(M) + P(A \mid L) \, P(L).
$$

Substituting the given values:

- $P(M) = 10^{-6}$, so $P(L) = 1 - 10^{-6}$.
- $P(A \mid M) = 1$.
- $P(A \mid L) = 10^{-5}$.

First compute the denominator:

$$
P(A) = 1 \times 10^{-6} + 10^{-5} \times (1 - 10^{-6}) = 10^{-6} + 10^{-5} - 10^{-11} = 1.1 \times 10^{-5} - 10^{-11}.
$$

Now the numerator:

$$
P(A \mid L) \cdot P(L) = 10^{-5} \times (1 - 10^{-6}) = 10^{-5} - 10^{-11}.
$$

Thus:

$$
P(L \mid A) = \frac{10^{-5} - 10^{-11}}{1.1 \times 10^{-5} - 10^{-11}}.
$$

The $10^{-11}$ terms are negligible relative to $10^{-5}$ (they differ by four orders of magnitude), so to an excellent approximation:

$$
P(L \mid A) \approx \frac{10^{-5}}{1.1 \times 10^{-5}} = \frac{1}{1.1} = \frac{10}{11}.
$$

### Method 2: Direct ratio of expected counts (from B.2 and B.3)

From the previous sub-questions:

- Expected false alarms (legitimate flow raises alarm): $99.9999$.
- Expected true alarms (malicious flow raises alarm): $10$.
- Total expected alarms: $109.9999$.

The fraction of alarms that are false is therefore:

$$
P(L \mid A) \approx \frac{99.9999}{109.9999} = \frac{10}{11} \approx 0.9091.
$$

### Answer

**The probability that an alarm is false is approximately $\dfrac{10}{11} \approx 0.9091$, or about 90.9%.**

Equivalently, the **positive predictive value** (probability that an alarm is genuine) is only about **9.1%**. This means that even with 100% detection sensitivity and a seemingly high specificity (99.999%), the extreme rarity of malicious flows means that roughly **9 out of every 10 alarms are false positives**. This is a direct manifestation of the **base-rate fallacy**: when the prior probability of the event of interest is very low, even a highly specific detector will produce far more false alarms than true detections.
