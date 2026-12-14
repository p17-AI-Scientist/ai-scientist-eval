# Question A: Availability

## Solution

**No, you cannot offer your clients a service-level agreement (SLA) with 99.99% availability.**

### Reasoning

The overall availability of a cloud service depends on all components required for the service to function. When the server infrastructure and the networking infrastructure are both necessary for delivering the service (i.e., they are arranged **in series**), the overall availability is the **product** of the individual availabilities:

$$A_{\text{overall}} = A_{\text{server}} \times A_{\text{network}}$$

Given:
- $A_{\text{server}} = 99.99\% = 0.9999$
- $A_{\text{network}} = 99.999\% = 0.99999$

The overall availability is:

$$A_{\text{overall}} = 0.9999 \times 0.99999 = 0.999890001 \approx 99.989\%$$

### Quantitative Comparison

We can also reason in terms of **downtime** per year (using 365 days = 525,600 minutes):

| Metric | 99.99% SLA | Actual (combined) |
|---|---|---|
| Availability | 99.990% | **99.989%** |
| Allowed downtime | 52.56 min / year | ~57.87 min / year |
| Unavailability ($U = 1 - A$) | 0.010% | 0.011% |

The combined system's availability of **99.989%** falls **below** the claimed 99.99% SLA. Therefore, offering a 99.99% SLA would be **inaccurate** and would expose you to SLA penalty risks.

### Intuitive Explanation

The network infrastructure is *more* available than the server infrastructure (99.999% vs. 99.99%). However, since both are required for the service to work, the **weakest link** (the server, at 99.99%) limits the system. The network's higher availability does *not* compensate for the server's lower availability. In fact, the overall availability is always **strictly less than the lowest individual component's availability** when components are in series:

$$A_{\text{server}} \times A_{\text{network}} < A_{\text{server}} < 99.99\%$$

Thus, the overall availability must be **less than 99.99%**, and it is impossible to guarantee a 99.99% SLA under this architecture.

### What Would Be Required

To meet a 99.99% SLA for the end-to-end service, both the server and network components must individually guarantee **at least** 99.99% availability, and the combination must still yield at least 99.99%. This would require **redundancy** — for example:
- **Server-side redundancy**: Deploying multiple independent server instances (e.g., in different failure domains) so that server availability improves beyond 99.99% to compensate for the network.
- **Network-side redundancy**: Similarly, adding redundant, independent network paths to make the effective network availability approach 100%, thereby shifting the bottleneck away from the network and closer to the server's 99.99%.

Only with such redundant architectures could the combined availability be brought back up to (or above) 99.99%.
