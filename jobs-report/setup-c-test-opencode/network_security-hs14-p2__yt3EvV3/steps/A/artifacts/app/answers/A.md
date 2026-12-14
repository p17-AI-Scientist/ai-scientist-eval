# Question A: Availability

## Answer: No, we cannot offer a SLA of 99.99% availability.

## Reasoning

In a cloud service data center, the overall service availability is determined by the reliability of all its constituent components working together. The server infrastructure and the networking infrastructure are **in series** from the perspective of system availability: the service is unavailable if *either* the servers are down *or* the networking is down. For components arranged in series, the overall availability is the **product** of the individual availabilities (assuming independence between the two infrastructure failures):

$$A_{\text{overall}} = A_{\text{servers}} \times A_{\text{networking}}$$

Given:

- $A_{\text{servers}} = 99.99\% = 0.9999$
- $A_{\text{networking}} = 99.999\% = 0.99999$

The overall availability of the cloud service is:

$$A_{\text{overall}} = 0.9999 \times 0.99999 = 0.999890001 \approx 99.989\%$$

This is **less than** the target SLA of 99.99%.

### Key Insight

The overall availability of a series system is always **strictly less** than the availability of any individual component (since each factor is less than 1). Therefore, the overall availability can never exceed 99.99% (the lower of the two individual availabilities), let alone meet it.

### Downtime Interpretation

| Scenario | Availability | Downtime per year |
|---|---|---|
| Servers only | 99.99% | ~52.56 minutes |
| Networking only | 99.999% | ~5.26 minutes |
| **Combined (series)** | **~99.989%** | **~57.87 minutes** |

The SLA of 99.99% corresponds to a maximum of ~52.6 minutes of downtime per year. The combined system yields ~57.9 minutes of downtime per year, exceeding this limit by about 5.3 minutes annually.

### Conclusion

**No**, the cloud service cannot guarantee a 99.99% availability SLA. The combined infrastructure availability is approximately **99.989%**, which is below the promised level. To offer a 99.99% SLA, additional measures (such as redundant servers, failover mechanisms, or alternative networking paths) would be needed to improve the overall system availability above the target threshold.
