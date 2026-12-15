# Answer B.2: Expected false alarms per day (0.5 points)

**Answer:** Approximately **100 false alarms** are generated per day on average.

**Reasoning**

1. **Total number of flows per day:** $N = 10^{7}$.
2. **Probability a flow is malicious:** $p_{m}=10^{-6}$.
3. **Expected number of malicious flows:** $E[m] = N\times p_{m}=10^{7}\times10^{-6}=10$ (as computed in part B.1).
4. **Number of legitimate (non‑malicious) flows:**
   $$\begin{aligned}
   E[\text{legitimate}] &= N - E[m] \\
   &= 10^{7} - 10 \\
   &= 9{,}999{,}990 \approx 10^{7}\;\text{(the subtraction of 10 is negligible for the expectation).}
   \end{aligned}$$
5. **False‑alarm probability for a legitimate flow:** $p_{f}=10^{-5}$.
6. **Expected false alarms:**
   $$\begin{aligned}
   E[\text{false alarms}] &= E[\text{legitimate}]\times p_{f} \\
   &= (10^{7} - 10)\times10^{-5} \\
   &= 10^{7}\times10^{-5} - 10\times10^{-5} \\
   &= 100 - 0.0001 \\
   &\approx 100.
   \end{aligned}$$

Thus, on average **about one hundred** false alarms will be raised each day.

---

*The calculation follows a straightforward expectation model, treating the numbers of flows and probabilities as independent and applying linearity of expectation.*
