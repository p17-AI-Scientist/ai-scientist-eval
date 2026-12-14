# Question B.2: Network Level DoS Attacks — Advantages and Disadvantages

## One Advantage from the Attacker's Point of View

**Low cost and simplicity of implementation.** Network-level DoS attacks exploit fundamental protocols and resource asymmetries at the network or transport layer, which means they can be executed with minimal expertise and cheap or freely available tools. For example, a SYN flood exploits the TCP three-way handshake — a basic protocol mechanism that requires only sending a flood of half-open connection requests. Similarly, UDP or ICMP floods rely on generating volumetric traffic. The attacker does not need to understand the application logic, bypass authentication, or develop custom exploits. This low barrier to entry makes network DoS attacks an accessible weapon for even less-skilled adversaries.

## One Disadvantage from the Attacker's Point of View

**Highly traceable and easy to mitigate.** Network-level DoS attacks generate large volumes of detectable traffic patterns (e.g., repetitive SYN packets, uniform UDP payloads) that are straightforward to identify using intrusion detection systems, flow analysis, or threshold-based alerting. Because the traffic is often undifferentiated from legitimate traffic at a glance, defenders can deploy well-established countermeasures such as rate limiting, packet filtering, blackholing, SYN cookies, or upstream scrubbing (e.g., via a DDoS mitigation provider). Additionally, the attacker's infrastructure can be geolocated and the source IPs can be blocked, making it difficult to sustain a long-running attack unless a large botnet is employed. This traceability and ease of mitigation reduce the attack's effectiveness and increase the risk of attribution and legal consequences for the attacker.
