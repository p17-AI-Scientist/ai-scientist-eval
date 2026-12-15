# Question A: Availability

**Answer: No, you cannot guarantee a 99.99% availability SLA with only the given infrastructure.**

## Reasoning

### 1. System Availability in Series

In a cloud service, the servers and the networking infrastructure are **components in series** — both must be operational simultaneously for the service to be available to clients. Assuming their failures are independent, the overall system availability $A_{\text{system}}$ is the product of the individual component availabilities:

$$A_{\text{system}} = A_{\text{servers}} \times A_{\text{network}}$$

### 2. Numerical Calculation

$$A_{\text{servers}} = 99.99\% = 0.99990$$
$$A_{\text{network}} = 99.999\% = 0.99999$$

$$A_{\text{system}} = 0.99990 \times 0.99999 = 0.999890001 \approx 99.989\%$$

### 3. Comparison with the SLA Target

The SLA target is **99.99%**, but the achievable system availability is **99.989%**.

$$99.989\% < 99.99\%$$

Therefore, the SLA **cannot be met** with the current infrastructure as described.

### 4. Intuitive Explanation: The "Weakest Link" Principle

The overall availability of a series system is always **less than or equal to the weakest (lowest) individual component availability**:

$$A_{\text{system}} \le \min(A_{\text{servers}}, A_{\text{network}})$$

Here, the server infrastructure at 99.99% is the bottleneck. Even though the networking is more reliable (99.999%), its superior reliability cannot compensate for the servers being less reliable. The combined availability (99.989%) is actually *lower* than either component alone, because there are two independent points of failure — the service goes down if **either** the servers **or** the network fails.

### 5. Downtime Perspective

Over one year (365 days), the expected downtime for each component is:

- **Servers alone:** $(1 - 0.99990) \times 365 \times 24 \times 3600 \approx 3,154$ seconds ($\approx 52.6$ minutes)
- **Network alone:** $(1 - 0.99999) \times 365 \times 24 \times 3600 \approx 315$ seconds ($\approx 5.3$ minutes)
- **Combined (series):** $(1 - 0.99989) \times 365 \times 24 \times 3600 \approx 3,469$ seconds ($\approx 57.8$ minutes)
- **SLA allowance:** $(1 - 0.99990) \times 365 \times 24 \times 3600 \approx 3,154$ seconds ($\approx 52.6$ minutes)

The combined expected downtime (~57.8 min/year) exceeds the SLA allowance (~52.6 min/year).

### 6. How to Achieve the SLA

To offer a 99.99% SLA, you would need to **add redundancy** to the server infrastructure (e.g., active-active failover across multiple data center regions) so that the overall availability rises above 99.99%. For example, if the server availability could be improved to 99.999% through redundancy:

$$A_{\text{system}} = 0.99999 \times 0.99999 = 0.999980001 \approx 99.998\% > 99.99\%$$

This would satisfy the SLA. However, with the current single-tier server infrastructure at 99.99%, the answer remains **no**.
