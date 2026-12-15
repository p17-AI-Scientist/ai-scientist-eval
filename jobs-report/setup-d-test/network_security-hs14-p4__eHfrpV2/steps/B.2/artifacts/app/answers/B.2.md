# Answer to Question B.2

**Problem recap**
- Total flows per day: $10^{7}$
- Probability a flow is malicious: $10^{-6}$
- Probability a malicious flow raises an alarm: $1$ (all malicious flows trigger an alarm)
- Probability a legitimate (non‑malicious) flow raises an alarm (false positive): $10^{-5}$

**Goal**: Compute the expected (average) number of *false* alarms generated per day.

**Derivation**

A false alarm occurs when a flow is *legitimate* **and** it raises an alarm.  For each individual flow the probability of this event is
\[
P(\text{legitimate})\times P(\text{alarm}\mid\text{legitimate})
= (1-10^{-6})\times 10^{-5}.
\]
Using linearity of expectation, the expected number of false alarms in a day is the total number of flows multiplied by that per‑flow probability:
\[
E[\text{false alarms}] = 10^{7}\times (1-10^{-6})\times 10^{-5}.
\]
Evaluating the expression with Python (to avoid any rounding mistakes):
```python
flows = 10**7
p_mal = 1e-6
p_fp = 1e-5
expected_false = flows * (1 - p_mal) * p_fp
print(expected_false)  # → 99.9999…
```
The calculation yields **approximately $100$ false alarms per day**.

**Result**

$$\boxed{\text{Average false alarms per day }\approx 100}$$

This value is the expected count; the actual daily number will vary around 100 due to randomness, but on average the IDS will generate about one hundred false alarms each day.
