# Question B.4 – Probability that an alarm is false

From the previous sub‑questions we have the expected numbers per day:

* **False alarms** (legitimate flows that raise an alarm):
  \[E_{\text{FA}} = 10^{7}\times(1-10^{-6})\times10^{-5} \approx 100.\]
* **True alarms** (malicious flows, each always raises an alarm):
  \[E_{\text{TA}} = 10^{7}\times10^{-6}=10.\]

The expected total number of alarms is therefore

\[E_{\text{total}} = E_{\text{FA}} + E_{\text{TA}} \approx 100 + 10 = 110.\]

The probability that a randomly selected alarm is false is the ratio of expected false alarms to expected total alarms:

\[
P(\text{false}\mid\text{alarm}) = \frac{E_{\text{FA}}}{E_{\text{total}}}
= \frac{100}{110}
= \frac{10}{11}
\approx 0.909\; (\text{about }90.9\%).
\]

Thus, **approximately 91 % of the alarms generated each day are expected to be false alarms.**