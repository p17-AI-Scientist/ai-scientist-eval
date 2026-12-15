# Availability and DoS – Question A

**Can we offer a 99.99 % SLA for the cloud service?**

---

### Given data
- **Server‑side infrastructure** availability (supplier):
  \[ A_{srv}=99.99\% = 0.9999 \]
- **Network infrastructure** availability (supplier):
  \[ A_{net}=99.999\% = 0.99999 \]

Both components must be operational simultaneously for the cloud service to be reachable by a client.  Assuming the two infrastructures are **independent** (the failure of one does not cause the other to fail), the overall availability of the service is the product of the two availabilities:

\[\begin{aligned}
A_{total}&=A_{srv}\times A_{net} \\
&=0.9999 \times 0.99999 \\
&=0.999890001 \[5pt]
&=99.9890001\%\end{aligned}\]

### Comparison with the desired SLA
The target SLA is 99.99 % (\(0.9999\)).  The calculated overall availability is
\[99.9890001\% < 99.99\%\] by about **0.001 %** (≈ 10 minutes per year).
Therefore the service **cannot** guarantee the 99.99 % SLA with the given single‑instance server and network supplies.

### Why the difference matters
Even a small shortfall (≈ 10 min/year) violates a contractual SLA because the provider must be able to **prove** that the promised availability is met in *all* measurement periods (typically monthly).  A single month of 99.989 % would already be below the 99.99 % threshold, leading to penalties.

---

### What would be required to reach the SLA?
To reach or exceed 99.99 % you would need **additional redundancy**:
1. **Server redundancy** – e.g., two or more independent server clusters in active‑active or active‑standby mode.  The combined server availability would then be higher than 99.99 % (e.g., for two identical servers, \(1-(1-0.9999)^2 \approx 99.99999\%\)).
2. **Network redundancy** – multiple ISP links or path diversity so that the effective network availability is greater than 99.999 %.
3. **Maintenance windows** must be scheduled such that they do not overlap, and fail‑over mechanisms must be proven to work within the SLA measurement window.

With such redundancy the overall availability becomes:
\[ A_{total}=A_{srv,red}\times A_{net,red} \ge 0.9999, \]
where each term is the *effective* availability after redundancy.

---

## Conclusion
Using a single‑instance server offering 99.99 % and a single network link offering 99.999 % yields an overall availability of **99.989 %**, which is *below* the desired 99.99 % SLA.  Consequently, you **cannot** safely commit to a 99.99 % SLA without adding redundancy (or otherwise improving one of the components) to raise the combined availability to meet or exceed the target.
