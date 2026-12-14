# Question B.3 (0.5 points)

**How many alarms will be generated in total per day, on average?**

---

### Given data
- Total number of flows observed per day: \(N = 10^{7}\).
- Probability a flow is malicious: \(p_{m}=10^{-6}\).
- Probability a malicious flow raises an alarm (true‑positive rate): \(p_{tp}=1\).
- Probability a legitimate (non‑malicious) flow raises an alarm (false‑positive rate): \(p_{fp}=10^{-5}\).

### Expected number of malicious flows (true positives)
From Question B.1 we have the expected number of malicious flows:
\[E[M] = N \times p_{m} = 10^{7} \times 10^{-6} = 10.\]
Since every malicious flow triggers an alarm, the expected number of **true alarms** is also 10.

### Expected number of false alarms
A false alarm occurs when a legitimate flow (probability \(p_{l}=1-p_{m}\)) raises an alarm.  The expected number of false alarms is:
\[E[F] = N \times p_{l} \times p_{fp}
        = 10^{7} \times (1-10^{-6}) \times 10^{-5}
        = 10^{7} \times 10^{-5} \times (1-10^{-6})
        = 100 \times 0.999999
        \approx 99.9999 \approx 100.\]
Thus about 100 false alarms are generated per day.

### Total expected alarms
The total number of alarms is the sum of true and false alarms (linearity of expectation):
\[E[\text{total alarms}] = E[\text{true alarms}] + E[\text{false alarms}]
                         = 10 + 100
                         \approx 110.\]

---

**Answer:** On average, roughly **110 alarms per day** are generated (≈10 true alarms and ≈100 false alarms).