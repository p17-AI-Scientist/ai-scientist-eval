Total alarms per day are the sum of alarms on malicious flows (true alarms) and alarms on legitimate flows (false alarms).

- Expected malicious flows per day:
  \[
  10^7 \cdot 10^{-6} = 10.
  \]
  Each malicious flow raises an alarm with probability \(1\), so these contribute
  \[
  10 \cdot 1 = 10
  \]
  alarms per day.

- Expected legitimate flows per day:
  \[
  10^7 - 10 = 9{,}999{,}990.
  \]
  Each legitimate flow raises an alarm with probability \(10^{-5}\), so these contribute
  \[
  9{,}999{,}990 \cdot 10^{-5} = 99.9999
  \]
  false alarms per day.

Therefore the expected total number of alarms per day is
\[
10 + 99.9999 = 109.9999.
\]

Equivalently, using the law of total probability,
\[
\mathbb{E}[\text{alarms}]
= 10^7\left(10^{-6}\cdot 1 + (1-10^{-6})\cdot 10^{-5}\right)
= 109.9999.
\]

So, on average, the IDS generates approximately **110 alarms per day** (exactly \(109.9999\) per day under the stated model).
