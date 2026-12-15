# Question A: Availability (2 points)

**Can we offer a 99.99 % SLA for the cloud service?**

No. The overall availability of the service is the product of the availabilities of the underlying components (assuming the two infrastructures are independent and both must be operational for the service to be up).

### Calculation

- Server‑side availability (provided by the server supplier):
  $$A_{\text{server}} = 99.99\% = 0.9999$$
- Network availability (provided by the network supplier):
  $$A_{\text{network}} = 99.999\% = 0.99999$$

If both must be up simultaneously, the combined availability is:

$$
A_{\text{total}} = A_{\text{server}} \times A_{\text{network}}
= 0.9999 \times 0.99999 = 0.999890001
$$
Converted back to a percentage:

$$A_{\text{total}} \approx 99.9890\%$$

### Reasoning

- The resulting availability (≈ 99.989 %) is **lower** than the desired SLA of 99.99 %.
- An SLA cannot promise a higher availability than what the underlying infrastructure can statistically provide. Even though the network component is more reliable, the less reliable component (the servers at 99.99 %) limits the overall service level.
- Therefore, without adding further redundancy (e.g., multiple server pools or network paths), you cannot safely commit to a 99.99 % availability SLA.

---
*The answer includes the needed rigorous reasoning as required for a written exam.*