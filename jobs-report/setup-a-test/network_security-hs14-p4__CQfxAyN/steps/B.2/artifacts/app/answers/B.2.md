A false alarm is an alarm raised by a legitimate (non-malicious) flow.

There are on average
\[
N_{\text{mal}} = 10^7 \cdot 10^{-6} = 10
\]
malicious flows per day, so the expected number of legitimate flows is
\[
N_{\text{leg}} = 10^7 - 10 = 9{,}999{,}990.
\]

Each legitimate flow raises an alarm with probability \(10^{-5}\). Therefore the expected number of false alarms per day is
\[
\mathbb{E}[\text{false alarms}]
= N_{\text{leg}} \cdot 10^{-5}
= 9{,}999{,}990 \cdot 10^{-5}
= 99.9999.
\]

So, on average, there are approximately **100 false alarms per day** (exactly \(99.9999\) per day under the stated model).
