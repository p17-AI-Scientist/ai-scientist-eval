There are \(N = 10^7\) flows per day. A flow is legitimate with probability
\[
1-p = 1-10^{-6} = 0.999999.
\]
So the expected number of legitimate flows per day is
\[
\mathbb{E}[\text{legitimate flows}]
= 10^7(1-10^{-6})
= 10^7 - 10
= 9{,}999{,}990.
\]

A false alarm occurs when a legitimate flow raises an alarm. The probability of this is
\[
q = 10^{-5}.
\]
Therefore the expected number of false alarms per day is
\[
\mathbb{E}[\text{false alarms}]
= \mathbb{E}[\text{legitimate flows}] \cdot q
= 9{,}999{,}990 \cdot 10^{-5}
= 99.9999.
\]

So, on average, the IDS generates approximately
\[
\boxed{100 \text{ false alarms per day}}
\]
(more precisely, \(99.9999\) false alarms per day).
