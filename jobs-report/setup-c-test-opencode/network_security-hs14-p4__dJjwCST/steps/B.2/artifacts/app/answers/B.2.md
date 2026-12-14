# Answer B.2 – Expected number of false alarms

The IDS processes $10^{7}$ flows per day.

* Expected malicious flows (from part B.1):
  $$E_{\text{mal}} = 10^{7}\times10^{-6}=10$$
* Expected legitimate (non‑malicious) flows:
  $$E_{\text{leg}} = 10^{7} - E_{\text{mal}} = 10^{7} - 10 = 9,999,990$$

Each legitimate flow raises an alarm with probability $10^{-5}$.  The expected number of **false alarms** is therefore:

$$\begin{aligned}
E_{\text{false}} &= E_{\text{leg}} \times 10^{-5} \\
&= 9,999,990 \times 10^{-5} \\
&= 99.9999 \approx 100\text{ alarms per day.}
\end{aligned}$$

Thus, on average **about 100 false alarms** will be generated each day.
