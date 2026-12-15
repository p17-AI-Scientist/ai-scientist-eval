# Question A: Availability

## Answer: No, you cannot offer a 99.99% availability SLA.

### Reasoning

When two infrastructure components are required in sequence (i.e., a client must traverse the network to reach the servers), the overall availability of the system is determined by the **series composition** of their individual availabilities. Both the network infrastructure and the server infrastructure must be available simultaneously for the cloud service to be accessible to clients.

Let:
- $A_{\text{server}} = 0.9999$ (99.99% server availability)
- $A_{\text{network}} = 0.99999$ (99.999% network availability)

The overall system availability $A_{\text{system}}$ is:

$$A_{\text{system}} = A_{\text{server}} \times A_{\text{network}} = 0.9999 \times 0.99999 = 0.999890001$$

Equivalently:

$$A_{\text{system}} = 99.9890001\%$$

The resulting availability of **99.9890001%** is strictly **less than** the promised SLA of 99.99%.

### Downtime Analysis

An equivalent way to see this is through annual downtime:

- One year = $365 \times 24 \times 60 = 525{,}600$ minutes
- Allowed downtime for a 99.99% SLA: $525{,}600 \times (1 - 0.9999) = 52.56$ minutes/year
- Combined system downtime: $525{,}600 \times (1 - 0.999890001) \approx 57.83$ minutes/year

The combined infrastructure introduces approximately 57.83 minutes of downtime per year, which exceeds the 52.56 minutes permitted by a 99.99% SLA by about 5.27 minutes.

### Intuitive Explanation

The bottleneck principle applies: the overall system cannot be more available than its **least available** component. Since the server infrastructure (99.99%) is less available than the networking infrastructure (99.999%), the combined availability will always be below 99.99%. Each time the servers experience an outage (which occurs with probability 0.01%), the service is unavailable regardless of how reliable the network is. Therefore, the total service availability is strictly worse than the server availability alone.

### Conclusion

You **cannot** ethically or technically offer a 99.99% availability SLA when the combined infrastructure availability is only 99.9890001%. You would need to either:

1. Improve the server infrastructure availability beyond 99.99% (and ideally to at least 99.999% to match the network), **and/or**
2. Lower the offered SLA to approximately 99.989% (or below), **and/or**
3. Implement additional redundancy (e.g., multiple independent server clusters or network paths) to increase the effective availability of the overall system above 99.99%.
