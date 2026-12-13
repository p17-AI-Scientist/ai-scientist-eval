# Question B.2 – Expected number of false alarms

For each of the \(10^{7}\) observed flows we consider two mutually exclusive categories:

* **Malicious** – occurs with probability \(p_{m}=10^{-6}\).
* **Legitimate** – occurs with probability \(1-p_{m}=1-10^{-6}=0.999999\).

A false alarm is generated only when a **legitimate** flow raises an alarm. The probability that a legitimate flow raises an alarm is given as \(p_{fa}=10^{-5}\).

The expected number of false alarms \(E_{fa}\) per day is therefore:

\[
E_{fa}=\text{total flows}\times \Pr\text{(legitimate)}\times \Pr\text{(alarm | legitimate)}
=10^{7}\times (1-10^{-6})\times 10^{-5}.
\]

Since \(1-10^{-6}=0.999999\), we have

\[
E_{fa}=10^{7}\times 0.999999\times 10^{-5}=10^{7}\times 10^{-5}\times 0.999999
=100\times 0.999999=99.9999\approx 100.
\]

Thus, on average **about 100 false alarms** are generated each day.
