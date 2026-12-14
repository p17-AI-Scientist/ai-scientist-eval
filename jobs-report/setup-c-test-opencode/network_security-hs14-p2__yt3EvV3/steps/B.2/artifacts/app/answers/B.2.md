# Question B.2: Network-Level DoS Attacks — Advantage and Disadvantage (from the Attacker's View)

## Advantage

**Network-level DoS attacks are straightforward to launch and can generate very high traffic volumes without needing to exploit application-layer software vulnerabilities.**

Because these attacks target the network and transport layers (e.g., SYN floods, UDP floods, ICMP floods, or amplification/reflection attacks), the attacker does not need deep knowledge of the target's application code, specific software versions, or known CVEs. The attack exploits fundamental properties of the IP/TCP/UDP protocols themselves, which are universally implemented. This makes the attack broadly applicable across many different services and systems.

Additionally, amplification/reflection variants can produce traffic volumes far exceeding the attacker's own bandwidth, as a small spoofed request triggers a much larger response from a public server toward the target.

## Disadvantage

**Network-level DoS attacks generate high-visibility traffic that is easy to detect and increasingly mitigated by modern defenses.**

Because these attacks produce abnormal traffic patterns (e.g., massive SYN packets without completing handshakes, extreme UDP volume, or unusual ICMP bursts), they are readily flagged by intrusion detection/prevention systems, anomaly-based monitoring, and flow analysis tools. Once detected, defenders can apply countermeasures such as traffic rate limiting, blackholing, SYN cookies, or diverting traffic through scrubbing centers/CDNs to absorb and filter the attack traffic.

Furthermore, volumetric network attacks consume substantial attacker resources — launching a successful multi-gigabit or multi-terabit attack requires either a large botnet or the attacker's own high-bandwidth infrastructure, making it costly and logistically challenging to sustain.
