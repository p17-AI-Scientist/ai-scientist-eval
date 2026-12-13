# Answer A – Availability (2 points)

## Can we offer a 99.99 % SLA?

**Short answer:** *No.*  With the given components the best‑case overall availability is the product of the two independent availabilities, which is **≈ 99.989 %**, i.e. below the required 99.99 %.

---

## Detailed reasoning

### 1. Model of availability
- Let \(A_s\) be the availability of the **server infrastructure** supplied by the server vendor.
- Let \(A_n\) be the availability of the **network infrastructure** supplied by the network vendor.
- We assume that failures of the two infrastructures are **statistically independent** (the usual assumption when they are provided by different vendors and use separate physical assets).
- The service is up only when **both** the server *and* the network are up.  Hence the overall availability \(A_{total}\) is the joint probability of both being available:
  \[
  A_{total}=A_s \times A_n
  \]

### 2. Plug in the numbers
- Server availability: \(A_s = 99.99\% = 0.9999\)
- Network availability: \(A_n = 99.999\% = 0.99999\)


\[
A_{total}=0.9999 \times 0.99999 = 0.999890001 \approx 99.9890\%
\]

### 3. Compare with the target SLA
- Desired SLA: \(99.99\% = 0.9999\)
- Calculated maximum achievable availability: \(99.9890\% < 99.99\%\)

Thus the combined system **does not meet** the 99.99 % target.

### 4. Why the product is lower than each component
- The product of two numbers each < 1 is always smaller than the smallest of them.  In this case the network is slightly more reliable, but the *weakest link* (the server) dominates the combined reliability.
- Even a perfect network (100 %) would leave the overall availability at the server’s 99.99 %.

### 5. What would be required to reach 99.99 %?
- **Increase the server availability** (e.g., add redundancy, use multiple data‑center zones) so that \(A_s\) is higher than 99.99 %.
- **Introduce additional fail‑over mechanisms** that make the server layer effectively *more* than 99.99 % (for example, two independent server farms each at 99.99 % yields a combined availability of \(1-(1-0.9999)^2 = 99.9999\%).
- **Explicitly bound dependence**: if the two infrastructures are not truly independent (e.g., both share a power source), the simple product is a best‑case estimate; the real availability could be even lower.

---

## Conclusion
Given the supplied availabilities and the independence assumption, the highest attainable overall availability is about **99.989 %**, which falls short of the **99.99 %** SLA you wish to promise.  Therefore you cannot legally offer a 99.99 % SLA for the cloud service without further engineering measures that raise the server layer’s reliability or add additional redundancy.