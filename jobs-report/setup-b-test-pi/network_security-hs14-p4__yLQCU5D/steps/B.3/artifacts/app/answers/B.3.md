# Question B.3: Total Number of Alarms

## Solution

The total number of alarms per day is the sum of **true alarms** (malicious flows that correctly raise an alarm) and **false alarms** (legitimate flows that incorrectly raise an alarm).

### True alarms

Every malicious flow raises an alarm by definition ($P(\text{alarm} \mid \text{malicious}) = 1$). From Question B.1, the expected number of malicious flows is:

$$\mathbb{E}[\text{true alarms}] = N \times P(\text{malicious}) \times P(\text{alarm} \mid \text{malicious}) = 10^7 \times 10^{-6} \times 1 = 10$$

### False alarms

From Question B.2, the expected number of false alarms is:

$$\mathbb{E}[\text{false alarms}] = N \times P(\text{legitimate}) \times P(\text{alarm} \mid \text{legitimate}) = (10^7 - 10) \times 10^{-5} = 99.9999$$

### Total alarms

By linearity of expectation, the total expected number of alarms is:

$$\mathbb{E}[\text{total alarms}] = \mathbb{E}[\text{true alarms}] + \mathbb{E}[\text{false alarms}] = 10 + 99.9999 = 109.9999$$

Rounding to the nearest whole number:

## Answer

On average, **110** alarms are generated per day.

---

**Remark:** Of these 110 alarms, only 10 (approximately 9.1%) are true positives. This means that **over 90% of all alarms are false positives**, illustrating the significant practical challenge of IDS tuning when the base rate of attacks is very low — even with seemingly strong accuracy figures.
