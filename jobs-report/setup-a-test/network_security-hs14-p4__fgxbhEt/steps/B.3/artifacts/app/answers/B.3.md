There are \(N = 10^7\) flows per day. Each flow is either malicious (probability \(p=10^{-6}\)) or legitimate (probability \(1-p\)).

- Expected malicious flows per day:
  \[
  10^7 \cdot 10^{-6} = 10.
  \]
  Since every malicious flow raises an alarm, these contribute \(10\) alarms.

- Expected legitimate flows per day:
  \[
  10^7(1-10^{-6}) = 10^7 - 10 = 9{,}999{,}990.
  \]
  Each legitimate flow raises a false alarm with probability \(10^{-5}\), so the expected number of false alarms is
  \[
  9{,}999{,}990 \cdot 10^{-5} = 99.9999.
  \]

Therefore the expected total number of alarms per day is
\[
10 + 99.9999 = 109.9999.
\]

So, on average, the IDS generates approximately
\[
\boxed{110 \text{ alarms per day}}
\]
(more precisely, \(109.9999\) alarms per day).
