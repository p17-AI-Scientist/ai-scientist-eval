# Question A – Availability (2 points)

**Can we offer a 99.99 % availability SLA for the cloud service?**

---

### Reasoning

1. **Supplied component availabilities**
   * Server infrastructure (S): 99.99 %  = 0.9999
   * Network infrastructure (N): 99.999 % = 0.99999

2. **Assumption of independence**
   The two infrastructures are provided by different suppliers and we treat their failures as statistically independent. Under this assumption the overall availability (A) of the composite service is the product of the individual availabilities:
   \[
   A = S \times N
   \]

3. **Calculation**
   ```python
   S = 0.9999
   N = 0.99999
   A = S * N  # 0.999890001
   ```
   This yields:
   \[
   A = 0.999890001 \approx 99.9890\%\
   \]

4. **Comparison with the required SLA**
   * Required SLA: 99.99 % = 0.9999
   * Calculated availability: 0.999890001 < 0.9999

   The calculated availability is **0.0099 % lower** than the target (99.989 % vs 99.990 %).

5. **Conclusion**
   Because the combined availability of the supplied server and network components does **not** meet the 99.99 % threshold, we cannot responsibly promise a 99.99 % availability SLA for the cloud service **unless** we add additional redundancy (e.g., multiple independent servers or network paths) or obtain components with higher individual availabilities.

---

**Answer:** No, we cannot guarantee a 99.99 % availability SLA based solely on the given server (99.99 %) and network (99.999 %) availabilities, because their combined reliability is approximately 99.989 %, which falls short of the required level.
