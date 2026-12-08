Let \(N=10^7\) be the total number of flows per day, and let \(p_m=10^{-6}\) be the probability that a flow is malicious.

**True alarms.** The expected number of malicious flows is

\[
\mathbb{E}[M] = N p_m = 10^7 \cdot 10^{-6} = 10.
\]

Since every malicious flow raises an alarm with probability \(1\), the expected number of true alarms is \(10\).

**False alarms.** The expected number of legitimate flows is

\[
\mathbb{E}[N-M] = N(1-p_m) = 10^7(1-10^{-6}) = 9{,}999{,}990.
\]

Each legitimate flow raises an alarm with probability \(10^{-5}\), so the expected number of false alarms is

\[
9{,}999{,}990 \cdot 10^{-5} = 99.9999.
\]

**Total alarms.** By linearity of expectation,

\[
\mathbb{E}[\text{total alarms}]
= \mathbb{E}[\text{true alarms}] + \mathbb{E}[\text{false alarms}]
= 10 + 99.9999
= 109.9999.
\]

Thus, on average, the IDS generates

\[
\boxed{109.9999 \approx 110}
\]

alarms per day.
