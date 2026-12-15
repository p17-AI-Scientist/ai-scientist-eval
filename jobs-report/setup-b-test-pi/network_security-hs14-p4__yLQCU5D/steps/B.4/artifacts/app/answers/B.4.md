# Question B.4: Probability That an Alarm Is False

## Problem

We are asked to compute the probability that an alarm is false — i.e., given that an alarm has been raised, what is the probability it corresponds to a legitimate (non-malicious) flow? In probability notation:

$$P(\text{legitimate} \mid \text{alarm})$$

This is a classic application of **Bayes' theorem**.

## Solution

By the definition of conditional probability:

$$P(\text{legitimate} \mid \text{alarm}) = \frac{P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate})}{P(\text{alarm})}$$

where the denominator (the total probability of an alarm) is expanded via the law of total probability:

$$P(\text{alarm}) = P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate}) + P(\text{alarm} \mid \text{malicious}) \cdot P(\text{malicious})$$

### Step 1: Compute the components

- $P(\text{malicious}) = 10^{-6}$
- $P(\text{legitimate}) = 1 - 10^{-6}$
- $P(\text{alarm} \mid \text{malicious}) = 1$
- $P(\text{alarm} \mid \text{legitimate}) = 10^{-5}$

### Step 2: Compute $P(\text{alarm})$

$$P(\text{alarm}) = (10^{-5})(1 - 10^{-6}) + (1)(10^{-6})$$

$$= 10^{-5} - 10^{-11} + 10^{-6}$$

$$= 10^{-5} + 10^{-6} - 10^{-11}$$

$$= 0.00001 + 0.000001 - 0.00000000001$$

$$= 0.000011 - 0.00000000001 = 0.00001099999 = 1.099999 \times 10^{-5}$$

### Step 3: Compute $P(\text{legitimate} \mid \text{alarm})$

The numerator is:

$$P(\text{alarm} \mid \text{legitimate}) \cdot P(\text{legitimate}) = 10^{-5} \times (1 - 10^{-6}) = 10^{-5} - 10^{-11} = 0.00000999999$$

Thus:

$$P(\text{legitimate} \mid \text{alarm}) = \frac{0.00000999999}{0.00001099999}$$

$$= \frac{9,\!999,\!990 \times 10^{-12}}{10,\!999,\!990 \times 10^{-12}} = \frac{9,\!999,\!990}{10,\!999,\!990}$$

$$\approx 0.909091$$

### Alternative computation using expected counts

Since we computed expected counts in B.2 and B.3:

$$P(\text{legitimate} \mid \text{alarm}) = \frac{\mathbb{E}[\text{false alarms}]}{\mathbb{E}[\text{total alarms}]} = \frac{99.9999}{109.9999}$$

$$= \frac{99.9999}{109.9999} \approx 0.909091$$

## Answer

The probability that an alarm is false is approximately **0.9091** (or **90.91%**).

In other words, when the IDS generates an alarm, there is roughly a **91% chance** that it is a false alarm — underscoring the critical importance of understanding base rates in security operations.
