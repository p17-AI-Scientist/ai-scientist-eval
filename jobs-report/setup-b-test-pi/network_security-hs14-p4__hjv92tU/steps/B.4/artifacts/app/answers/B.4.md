# Answer B.4: Probability that an alarm is false (0.5 points)

**Answer:** The probability that a generated alarm is false is

$$\displaystyle P(\text{false}\mid\text{alarm}) = \frac{E[\text{false alarms}]}{E[\text{total alarms}]} = \frac{100}{110}=\frac{10}{11}\approx 0.91.$$

**Reasoning**

1. From part B.2 we have the expected number of false alarms per day:
   $$E[\text{false alarms}] = (10^{7}-10)\times10^{-5} \approx 100.$$
2. From part B.3 we have the expected total number of alarms per day (true‑positive + false):
   $$E[\text{total alarms}] = E[\text{true alarms}] + E[\text{false alarms}] = 10 + 100 = 110.$$
3. Assuming the day‑long alarm generation process is stationary and that the expectation approximates the long‑run average, the proportion of alarms that are false is given by the ratio of the expected false alarms to the expected total alarms.
4. Substituting the values:
   $$P(\text{false}\mid\text{alarm}) = \frac{100}{110}=\frac{10}{11}\approx 0.9091,$$ i.e. about **90.9 %** of the alarms are false.

---

*The calculation follows standard probability reasoning: the conditional probability of a false alarm given that an alarm occurs equals the expected number of false alarms divided by the expected total number of alarms, under the assumption of independence and large numbers typical for exam‑style expectations.*