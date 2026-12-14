# Question B.2 (0.5 points)

**How many false alarms will be generated per day, on average?**

---

Definitions:
- Total daily flows observed by the IDS: \(N = 10^{7}\).
- Probability a flow is malicious: \(p_{m}=10^{-6}\).
- Consequently, probability a flow is legitimate (non‑malicious): \(p_{l}=1-p_{m}=1-10^{-6}\).
- Probability that a *legitimate* flow raises an alarm (false positive rate): \(p_{fp}=10^{-5}\).

A **false alarm** occurs when a legitimate flow triggers an alarm.  The expected number of false alarms \(E[F]\) is therefore:

\[E[F] = N \times p_{l} \times p_{fp}\]

Plugging in the numbers:

\[E[F] = 10^{7} \times (1-10^{-6}) \times 10^{-5}
        = 10^{7} \times 10^{-5} \times (1-10^{-6})
        = 100 \times (1-10^{-6})
        \approx 100 \times 0.999999
        \approx 99.9999 \approx 100.
\]

Thus, on average **about 100 false alarms** are generated each day.

---

*The slight reduction from exactly 100 is due to the tiny fraction of flows that are malicious; for practical purposes the answer is 100 false alarms per day.*