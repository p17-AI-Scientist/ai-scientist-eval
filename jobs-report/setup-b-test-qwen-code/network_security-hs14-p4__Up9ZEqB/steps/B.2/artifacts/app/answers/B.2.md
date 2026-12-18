# Question B.2 – Expected number of false alarms per day

The IDS processes $10^{7}$ flows daily.  A flow can be either **malicious** or **legitimate**.

### 1. Expected number of legitimate flows
The expected number of malicious flows (from part B.1) is:
$$E[\text{malicious}] = 10^{7}\times10^{-6}=10.$$
Hence the expected number of legitimate (non‑malicious) flows is:
$$E[\text{legitimate}] = 10^{7} - 10 = 9{,}999{,}990.$$

### 2. False‑alarm probability for a legitimate flow
For a legitimate flow the probability that the IDS raises an alarm (a false positive) is $p_{\text{FP}} = 10^{-5}$.

### 3. Expected false alarms
The expected number of false alarms is the product of the number of legitimate flows and the false‑alarm probability:
$$\begin{aligned}
E[\text{false alarms}] &= E[\text{legitimate}]\times p_{\text{FP}} \\
&= (10^{7} - 10)\times 10^{-5} \\
&= 10^{2} - 10\times10^{-5} \\
&= 100 - 0.0001 \\
&\approx 100.
\end{aligned}$$

Thus, on average **about 100 false alarms** are generated per day (the subtraction of $0.0001$ is negligible for practical purposes).
