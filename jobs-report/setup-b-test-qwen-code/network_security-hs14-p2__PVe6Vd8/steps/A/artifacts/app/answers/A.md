# Answer A – Availability (2 points)

**Can we offer a 99.99 % SLA for the cloud service?**

---

### 1. Model of availability

For a service that depends on several independent subsystems, the *overall* availability \(A_{total}\) is the product of the availabilities of the individual subsystems:

\[
A_{total}=\prod_{i} A_{i}
\]

This assumes failures are independent and that the service is unavailable whenever **any** of the required subsystems is down.

### 2. Given component availabilities

| Component          | Availability (decimal) | Availability (percentage) |
|-------------------|------------------------|----------------------------|
| Server infrastructure | 0.9999                | 99.99 %                     |
| Network infrastructure | 0.99999               | 99.999 %                    |

### 3. Compute the combined availability

\[
A_{total}=0.9999\times0.99999 = (1-10^{-4})(1-10^{-5})
\]

Expanding the product:

\[
A_{total}=1-10^{-4}-10^{-5}+10^{-9}=1-1.09\times10^{-4}=0.999891
\]

Converting back to a percentage:

\[
A_{total}=0.999891\times100\% = 99.9891\%\approx 99.989\%
\]

### 4. Comparison with the desired SLA

The target SLA is **99.99 %** (i.e. 0.9999). The computed availability of the combined system is **99.9891 %**, which is *slightly lower* than the required 99.99 % (by about 0.0009 %).

### 5. Conclusion

Because the overall availability is the product of the two independent availabilities, the service cannot **guarantee** a 99.99 % SLA with the given components alone. The network is more reliable than required, but the server infrastructure (the weakest link) limits the total to ≈99.989 %.

To legally offer a 99.99 % SLA you would need to increase the server‑side availability (e.g., by adding redundant servers, fail‑over clusters, or a higher‑availability tier) so that the product of all critical components meets or exceeds 0.9999.

---

**Answer:** *No, you cannot safely advertise a 99.99 % SLA with the given numbers, because the combined availability of server and network is approximately 99.989 %, which falls short of the SLA target.*