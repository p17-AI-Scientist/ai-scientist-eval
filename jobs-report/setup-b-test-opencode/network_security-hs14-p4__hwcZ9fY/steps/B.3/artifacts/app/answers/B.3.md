# Question B.3 – Expected total number of alarms per day

The IDS generates an alarm in two situations:

1. **Malicious flow** – every malicious flow raises an alarm (probability = 1).
2. **Legitimate flow** – a legitimate flow raises a false alarm with probability \(10^{-5}\).

From the previous calculations:

* Expected malicious flows per day: \(10^{7}\times10^{-6}=10\).
  Hence expected alarms from malicious flows = \(10\).
* Expected false alarms per day: \(10^{7}\times(1-10^{-6})\times10^{-5}\approx100\).

The total expected number of alarms is the sum of the two independent contributions:

\[
E_{\text{total}} = E_{\text{malicious}} + E_{\text{false}} = 10 + 100 \approx 110.
\]

Therefore, on average **about 110 alarms** are generated each day.
