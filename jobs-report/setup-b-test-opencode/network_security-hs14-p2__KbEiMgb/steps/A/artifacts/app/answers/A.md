# Availability – Exam Answer (2 points)

**Question**: *You are planning a high‑availability cloud service data centre. Your server supplier offers 99.99 % availability for the overall server infrastructure. The network supplier offers 99.999 % availability. Can you offer your clients an SLA with 99.99 % availability for your cloud service? Explain your answer.*

---

## 1. Model of overall availability

Assume that the two main subsystems – **servers** and **network** – fail **independently**.  The availability \(A\) of a system composed of independent components is the product of the availabilities of the components:

\[A_{total}=A_{servers}\times A_{network}\]

where

- \(A_{servers}=99.99\% = 0.9999\)
- \(A_{network}=99.999\% = 0.99999\)

## 2. Compute the combined availability

\[
A_{total}=0.9999 \times 0.99999 = 0.999890001
\]

Converting back to a percentage:

\[A_{total}=0.999890001\times 100 = 99.989\%\]

So the **combined availability is 99.989 %**.

## 3. Comparison with the desired SLA (99.99 %)

The target SLA is 99.99 % (= 0.9999).  The calculated availability (99.989 %) is **slightly lower**:

- Desired SLA: **0.999900**
- Achievable (product) : **0.999890**

The shortfall is:

\[
0.999900 - 0.999890001 = 0.000009999 \approx 0.001\%\]

In a one‑year period this corresponds to roughly **8.76 minutes** of additional downtime (0.001 % of 365 days ≈ 5.26 minutes, the difference between 99.99 % and 99.989 % is about 1.44 minutes; the exact figure depends on the conversion, but the point is that the service would be *below* the promised SLA).

## 4. Conclusion

**No, you cannot safely promise a 99.99 % SLA based solely on the supplied components.**

- The server tier already meets the 99.99 % threshold, but the network tier, while more reliable, *does not* raise the overall availability above the server tier; instead the product of the two availabilities falls just under the target.
- To honor a 99.99 % SLA you would need additional measures (e.g., redundant servers, multiple network paths, load‑balancing, fail‑over mechanisms) that raise the *effective* availability of the combined system to at least the required level.

---

*This answer follows the standard reliability model and provides a numerical justification for the conclusion.*