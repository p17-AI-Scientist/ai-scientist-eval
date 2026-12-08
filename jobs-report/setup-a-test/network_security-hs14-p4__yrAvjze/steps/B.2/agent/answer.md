Let \(N=10^7\) be the total number of flows per day, and let \(M\) be the number of malicious flows. The probability that a flow is malicious is \(10^{-6}\), so

\[
\mathbb{E}[M] = N \cdot 10^{-6} = 10^7 \cdot 10^{-6} = 10.
\]

Hence the expected number of legitimate flows is

\[
\mathbb{E}[N-M] = N - \mathbb{E}[M] = 10^7 - 10 = 9{,}999{,}990.
\]

A legitimate flow raises a false alarm with probability \(10^{-5}\). Therefore the expected number of false alarms per day is

\[
9{,}999{,}990 \cdot 10^{-5}
= 99.9999.
\]

Equivalently, using the total number of flows and conditioning on legitimacy,

\[
10^7 (1-10^{-6}) \cdot 10^{-5}
= 10^7 \cdot 10^{-5} \cdot (1-10^{-6})
= 100 \cdot (1-10^{-6})
= 99.9999.
\]

So, on average, the IDS generates

\[
\boxed{99.9999 \approx 100}
\]

false alarms per day.
