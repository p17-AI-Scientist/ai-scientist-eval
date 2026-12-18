# Availability Analysis: Can We Offer a 99.99% SLA?

## Answer: No (with important nuance)

**In general, no — you cannot reliably offer a 99.99% availability SLA to your clients based solely on these two component assurances.** The overall service availability will be **worse** (lower) than 99.99%.

---

## Detailed Analysis

### 1. Series Availability Model

A cloud service depends on **all** of its underlying infrastructure layers operating simultaneously. Both the server infrastructure and the networking infrastructure must be available for any client request to succeed. This is a **series (cascade) dependency**:

$$A_{\text{total}} = A_{\text{servers}} \times A_{\text{network}}$$

where $A$ denotes the probability of availability (expressed as a decimal).

### 2. Numerical Calculation

Given:

- $A_{\text{servers}} = 99.99\% = 0.9999$
- $A_{\text{network}} = 99.999\% = 0.99999$

The overall availability is:

$$A_{\text{total}} = 0.9999 \times 0.99999 = 0.999890001 \approx 99.989\%$$

Expressed in terms of annual downtime:

- 99.99% availability → $\approx 52.56$ minutes of downtime per year
- 99.989% availability → $\approx 52.62$ minutes of downtime per year

The difference is small in absolute terms ($\sim 3.6$ seconds per year), but **the total availability is strictly less than 99.99%**.

### 3. Key Principle

When components are in series, the overall availability is always **less than or equal to the worst individual component**:

$$A_{\text{total}} \le \min(A_i)$$

This is because:

$$A_{\text{total}} = A_{\text{servers}} \times A_{\text{network}} \le A_{\text{servers}}$$

(since $A_{\text{network}} \le 1$).

In our case, $A_{\text{total}} < A_{\text{servers}} = 99.99\%$, so the SLA target cannot be met.

### 4. Important Caveats

The answer above assumes:

- **Statistical independence**: The server and network failures are independent events. If they share common failure modes (e.g., a power surge affecting both, or a configuration error spanning both layers), the actual availability could be even **worse** than the product calculation.
- **These are the only two components**: In practice, a cloud service also depends on storage, DNS, load balancers, the application layer itself, and other subsystems. Each additional component in series further degrades overall availability. This only makes the situation worse.

### 5. How to Actually Achieve 99.99%

To offer a 99.99% SLA, you would need to **improve the effective availability of the server tier** (or other components) so that the overall product meets the target. This can be done through:

- **Redundancy within a tier** (parallel subsystems), e.g., active-passive or active-active server clusters, which improves the effective $A_{\text{servers}}$ above 99.99%.
- **Cross-data-center failover**, where failures in one data center are masked by another.
- **Careful architectural decomposition** that isolates failure domains so that not all components are in a simple series chain.

### 6. Conclusion

Based on the stated infrastructure availabilities alone, the cascaded (series) availability is approximately **99.989%**, which falls short of the 99.99% SLA target. The networking layer, while excellent at 99.999%, cannot compensate for the fact that series availability compounds the weaknesses of each layer. To meet the SLA, the server infrastructure's effective availability must be improved beyond 99.99% through additional redundancy or architectural measures.
