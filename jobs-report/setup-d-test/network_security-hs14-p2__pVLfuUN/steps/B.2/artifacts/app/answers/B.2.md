# Question B.2 — Advantage and Disadvantage of Network-Level DoS Attacks from the Attacker's Perspective

## Advantage: High leverage / asymmetric cost

A network-level DoS attack allows the attacker to inflict significant disruption while expending relatively modest resources. Network-level attacks (e.g., SYN floods, UDP floods, ICMP floods, DNS amplification) target the low-cost-to-generate, high-bandwidth nature of protocol traffic. Because network-layer packets are small and cheap to craft, the attacker can consume the victim's bandwidth, firewall state, or connection table with far fewer resources than the victim needs to expend in processing and absorbing that traffic.

In amplification variants (e.g., DNS or NTP amplification), the attacker sends a small request to a third-party service that responds with a much larger message directed at the victim. This multiplies the attacker's effective bandwidth without requiring additional infrastructure, further improving the cost asymmetry. From the attacker's perspective, this means a small botnet or even a single machine can overwhelm a much larger target.

## Disadvantage: Relatively easy to mitigate and trace

Network-level attacks operate at the IP/transport layers, where traffic is readily inspectable and filterable by intermediate network devices. Because the malicious packets are typically indistinguishable from legitimate traffic at the packet level (they use standard protocols and port numbers), the attacker benefits from simplicity, but the traffic patterns are also highly recognizable. Network operators can deploy mitigations such as:

- **Rate limiting** and traffic shaping at ISP or enterprise firewalls.
- **Blackholing** (RST/ICMP unreachable) or **sinkholing** of the attack traffic.
- **Stateful inspection** to detect and drop excessive SYN or UDP packets per source IP.
- **Upstream scrubbing** services that absorb the volumetric attack before it reaches the victim.

These mitigations are widely available, often automated, and can be deployed by the victim or their ISP with little downtime. From the attacker's viewpoint, this means the attack may be short-lived or ineffective unless the attacker has access to a very large botnet. Additionally, the traffic sources are observable at the network perimeter, making attribution and subsequent legal action feasible for investigators.
