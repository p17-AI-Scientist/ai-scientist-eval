# B.3 — Advantage and Disadvantage of Service-Level DoS Attacks (Attacker's Perspective)

## Advantage: Low Resource (Bandwidth) Requirement

Service-level (Layer 7) DoS attacks are extremely **resource-efficient for the attacker**. Unlike volumetric (network-layer) attacks that require flooding the target with massive amounts of traffic — often needing botnets or reflected/amplified traffic to generate sufficient bandwidth — a service-level attack exploits inefficiencies in the application itself.

For example, a single malicious HTTP POST request that triggers an expensive database query or a recursive function call on the server can consume disproportionate server resources (CPU, memory, disk I/O). As a result, an attacker can launch a highly effective service-level DoS attack from a **single machine** with minimal bandwidth, rather than requiring a large-scale botnet or high-bandwidth infrastructure. This significantly lowers the barrier to entry, reducing both the cost and the infrastructure needed to carry out a successful attack.

## Disadvantage: Higher Complexity and Detectability

From the attacker's point of view, service-level DoS attacks are **more complex to design and execute**, and they are **easier for defenders to detect and mitigate** compared to volumetric attacks.

Because service-level attacks operate at the application layer, they must target specific application logic, protocols (e.g., HTTP, DNS application queries), or API endpoints. This requires the attacker to understand the target application's behaviour, which increases preparation time and effort. Moreover, these attacks often resemble legitimate traffic, making them amenable to mitigation via Web Application Firewalls (WAFs), rate limiting, behavioural anomaly detection, CAPTCHAs, and API throttling — all of which are well-established defensive techniques. Consequently, the attacker faces a higher risk of the attack being blocked without the attack generating the overwhelming volume that would otherwise saturate the defender's capacity and prevent such fine-grained mitigation.
