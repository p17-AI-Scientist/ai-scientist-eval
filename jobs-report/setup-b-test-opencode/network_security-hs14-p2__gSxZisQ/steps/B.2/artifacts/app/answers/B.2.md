# Answer B.2: Advantage and Disadvantage of Network-Level DoS Attacks (from the Attacker's Point of View)

## Advantage: Low Effort and Resource Asymmetry

Network-level DoS attacks offer a significant **resource asymmetry** in the attacker's favour. An attacker can overwhelm a target using resources that are trivially small compared to the target's capacity.

For example, a **SYN flood** attack exploits the TCP three-way handshake by sending a massive number of SYN packets with spoofed source addresses. The target allocates a half-open connection state (memory and CPU) for each SYN, but the attacker only needs to send a few bytes per packet. Similarly, **amplification attacks** (e.g., DNS amplification, NTP amplification) leverage legitimate services that return responses far larger than the queries, allowing the attacker to multiply their impact. A few kilobytes of outbound traffic from the attacker can generate gigabytes of traffic directed at the target.

From the attacker's perspective, this means:

- **No need to compromise the target** — the attacker does not need to exploit vulnerabilities, gain authentication, or understand the application logic. Simply saturating the network link or exhausting a network-layer resource (e.g., connection tables, bandwidth) is sufficient.
- **Simplicity of execution** — the attacks operate at the transport or network layer (OSI layers 3–4), which requires less sophistication than application-layer (layer 7) attacks. Tools like `hping3`, `slowloris`-style generators, or botnets can automate these attacks with minimal configuration.
- **Scalability via botnets** — by controlling a distributed set of compromised hosts (a botnet), a single attacker can coordinate a large-scale attack from many sources, evading simple IP-based blocking.

In short, the attacker achieves **maximum disruption with minimum investment** — a classic asymmetry that makes network-level DoS attacks highly attractive.

## Disadvantage: High Detectability and Ease of Mitigation

Network-level DoS attacks have a critical weakness from the attacker's perspective: they are **easier to detect and mitigate** than application-layer attacks.

Because these attacks produce **obvious and anomalous network signatures**, defenders can respond quickly:

- **Volume anomalies are trivial to detect.** A sudden spike in inbound traffic, an unusual ratio of protocol flags (e.g., SYN packets without corresponding ACKs), or traffic from/to unexpected sources is readily flagged by intrusion detection systems (IDS), netflow analysers, and monitoring tools.
- **Mitigations are straightforward and mature.** Network-layer protections include:
  - **Rate limiting** — capping the number of packets or connections per source IP.
  - **Blackholing / sinkholing** — routing attack traffic to a null interface.
  - **SYN cookies** — eliminating the state exhaustion caused by SYN floods without dropping legitimate connections.
  - **Anycast and CDN-based scrubbing** — distributing and filtering attack traffic before it reaches the target.
  - **BGP-based DDoS mitigation** — upstream providers can absorb or divert volumetric attacks at their edge.
- **Source IP traceability.** Unless the attacker uses IP spoofing (which complicates bidirectional communication) or a botnet (which requires initial compromise effort), the attacker's own IP is visible in the packets, enabling legal traceability and countermeasures.
- **Legal risk.** Network-level DoS attacks often violate computer misuse laws (e.g., CFAA in the US, Computer Misuse Act in the UK) and are clearly distinguishable from legitimate traffic, making prosecution more straightforward.

## Conclusion

| **Advantage** | **Disadvantage** |
|---|---|
| Low resource requirement for the attacker relative to the target's resources (resource asymmetry). No need to compromise the target or understand application logic. Attacks are simple to execute at the network/transport layer. | Attacks produce clear, detectable anomalies and are easily mitigated with well-established countermeasures (SYN cookies, rate limiting, scrubbing). Source IPs are visible (unless spoofed), aiding traceability and legal accountability. |

The attacker benefits from a favourable **attack/defend asymmetry in terms of resource effort**, but suffers from a **favourable defender position in terms of detectability and mitigability**.
