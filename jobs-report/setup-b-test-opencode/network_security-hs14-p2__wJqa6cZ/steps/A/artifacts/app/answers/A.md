# Question A: Availability

## Answer: No, we cannot guarantee a 99.99% SLA for the cloud service.

## Reasoning

### Assumption: Series Configuration

The server infrastructure and the networking infrastructure are both required for the cloud service to function. That is, both must be operational simultaneously for a client to use the service. This means the two subsystems are arranged in **series** from a reliability perspective. The overall system availability is therefore the product of the individual availabilities (assuming independence between failures of the two subsystems):

$$A_{\text{total}} = A_{\text{servers}} \times A_{\text{network}}$$

### Numerical Calculation

Given:
- $A_{\text{servers}} = 99.99\% = 0.9999$
- $A_{\text{network}} = 99.999\% = 0.99999$

The combined availability is:

$$A_{\text{total}} = 0.9999 \times 0.99999 = 0.999890001 \approx 99.989\%$$

### Comparison with the Target SLA

The achieved availability of **99.989%** is strictly **less than** the target SLA of **99.99%**.

We can also express this in terms of **downtime per year** for clarity:

- Maximum allowable downtime for a 99.99% SLA:
  $$T_{\text{allowed}} = (1 - 0.9999) \times 365 \times 24 \times 3600 \approx 31.54 \text{ minutes/year}$$

- Actual downtime with the given infrastructure:
  $$T_{\text{actual}} = (1 - 0.999890001) \times 365 \times 24 \times 3600 \approx 38.27 \text{ minutes/year}$$

The actual downtime (~38 minutes/year) exceeds the allowed downtime (~31.5 minutes/year), so the SLA would be violated.

### Conclusion

Because the overall system availability in a series configuration is the product of the individual availabilities, and the lower availability of the two subsystems (servers at 99.99%) effectively becomes the bottleneck, the total system availability falls **below** 99.99%. Therefore, **we cannot offer a 99.99% availability SLA to our clients** with the current infrastructure procurement.

### Note

To meet a 99.99% SLA, either:
1. The server infrastructure must be upgraded to at least 99.999% availability, or
2. The networking infrastructure must be upgraded further (though since servers are the weaker link, this alone would not suffice), or
3. Redundant, independent failover mechanisms must be introduced (e.g., active-passive or active-active clustering) to raise the effective availability above 99.99%.
