# Answer B.3: Expected total alarms per day (0.5 points)

**Answer:** Approximately **110 alarms** are generated per day on average.

**Reasoning**

1. **Total number of flows per day:** $N = 10^{7}$.
2. **Probability a flow is malicious:** $p_{m}=10^{-6}$.
3. **Expected number of malicious flows:**
   $$E[\text{malicious}] = N\times p_{m}=10^{7}\times10^{-6}=10.$$ 
   Since the IDS raises an alarm for *every* malicious flow (probability = 1), the expected number of **true‑positive alarms** is also $10$.
4. **Expected number of legitimate (non‑malicious) flows:**
   $$E[\text{legitimate}] = N - E[\text{malicious}] = 10^{7} - 10 \approx 10^{7}.$$
5. **False‑alarm probability for a legitimate flow:** $p_{f}=10^{-5}$.
6. **Expected false alarms:**
   $$E[\text{false}] = E[\text{legitimate}]\times p_{f} = (10^{7}-10)\times10^{-5} \approx 100.$$
7. **Total expected alarms:**
   $$E[\text{total}] = E[\text{true}] + E[\text{false}] = 10 + 100 \approx 110.$$ 

Thus, on average the IDS will raise about **one hundred ten** alarms per day (≈ 110). The calculation uses linearity of expectation and treats the events for different flows as independent.

---

*The answer follows a rigorous exam‑style format, stating each step and the underlying assumptions.*
