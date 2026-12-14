# Question B.2 – Expected number of false alarms

The IDS processes \(10^{7}\) flows per day.
From the previous calculation the expected number of malicious flows is \(10\), so the expected number of legitimate (non‑malicious) flows is
\[
N_{\text{leg}} = 10^{7} - 10 \approx 9{,}999{,}990.
\]
Each legitimate flow raises an alarm with probability \(p_{\text{false}} = 10^{-5}\).

The expected number \(E_{\text{false}}\) of false alarms is therefore
\[
E_{\text{false}} = N_{\text{leg}} \times p_{\text{false}}
= (10^{7} - 10) \times 10^{-5}
= 100 - 0.0001 \approx 100.
\]
Thus, on average **about 100 false alarms** are generated each day.
