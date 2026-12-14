# Answer B.3 – Expected total number of alarms per day

The IDS sees $10^{7}$ flows daily.

* **Malicious flows** (from part B.1):
  $$E_{\text{mal}} = 10^{7}\times10^{-6}=10$$
  All malicious flows raise an alarm, so the expected number of **true alarms** is also 10.

* **Legitimate flows**:
  $$E_{\text{leg}} = 10^{7} - E_{\text{mal}} = 9,999,990$$
  Each legitimate flow raises a false alarm with probability $10^{-5}$, giving:
  $$E_{\text{false}} = 9,999,990\times10^{-5}=99.9999\approx 100$$

* **Total alarms** (true + false):
  $$\begin{aligned}
  E_{\text{total}} &= E_{\text{true}} + E_{\text{false}} \\
  &= 10 + 99.9999 \\
  &= 109.9999 \approx 110\text{ alarms per day.}
  \end{aligned}$$

Therefore, on average **about 110 alarms** will be generated each day.
