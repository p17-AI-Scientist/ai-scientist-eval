# Question B.4 (0.5 points)

**What is the probability that a generated alarm is false?**

---

### Definitions and previously derived quantities
- Total daily flows observed by the IDS: \(N = 10^{7}\).
- Probability a flow is malicious: \(p_{m}=10^{-6}\).
- Probability a malicious flow raises an alarm (true‑positive rate): \(p_{tp}=1\).
- Probability a legitimate flow raises an alarm (false‑positive rate): \(p_{fp}=10^{-5}\).
- Probability a flow is legitimate: \(p_{l}=1-p_{m}\).

From the earlier sub‑questions we have the expected numbers of alarms:
- **True alarms (malicious flows):**
  \[E[\text{true}] = N\,p_{m}\,p_{tp}=10^{7}\times10^{-6}\times1 = 10.\]
- **False alarms (legitimate flows):**
  \[E[\text{false}] = N\,p_{l}\,p_{fp}=10^{7}\times(1-10^{-6})\times10^{-5}\approx 100.\]
- **Total alarms:**
  \[E[\text{total}] = E[\text{true}] + E[\text{false}] \approx 10 + 100 = 110.\]

### Deriving the false‑alarm probability
The probability that a randomly selected alarm is false is the ratio of the expected number of false alarms to the expected total number of alarms:

\[
P(\text{alarm is false}) = \frac{E[\text{false}]}{E[\text{total}]}
= \frac{N\,p_{l}\,p_{fp}}{N\,p_{m}\,p_{tp} + N\,p_{l}\,p_{fp}}
= \frac{p_{l}\,p_{fp}}{p_{m}\,p_{tp} + p_{l}\,p_{fp}}.
\]

Substituting the numerical values:

\[
P(\text{alarm is false}) = \frac{(1-10^{-6})\times10^{-5}}{10^{-6}\times1 + (1-10^{-6})\times10^{-5}}
\approx \frac{9.99999\times10^{-6}}{1.099999\times10^{-5}}
\approx 0.909090.
\]

Thus the false‑alarm probability is approximately \(0.91\) (or 91 %).

---

**Answer:** About **90.9 %** of the alarms generated each day are expected to be false (≈ 100 false alarms out of ≈ 110 total alarms).