# B.2 – Advantages and disadvantages of network‑level DoS attacks (1 point)

## Advantage (for the attacker)

**High impact with relatively little technical sophistication**  

Network‑level DoS attacks (e.g., SYN‑flood, UDP‑flood, amplification attacks) exploit the **volumetric nature of the transport layer**. By simply overwhelming the target’s inbound bandwidth or connection‑handling tables, the attacker can cause a total service outage without needing to understand the application’s internal logic or to craft payloads that trigger specific code paths.

*Reasoning*  

| Aspect | Explanation |
|--------|-------------|
| **Low development effort** | The attacker only needs a tool that can generate large amounts of traffic (e.g., `hping`, `LOIC`, botnet scripts). No reverse‑engineering of the service is required. |
| **Scalable effect** | The denial scales linearly (or super‑linearly when amplification is used) with the amount of traffic the attacker can emit, allowing a small botnet to saturate a 100 Mbps link and a large botnet to cripple gigabit links. |
| **Immediate impact** | Once the traffic flood starts, the target’s network stack is overloaded almost instantly, producing a noticeable service disruption within seconds. |

Thus, from the attacker’s perspective the ease of execution and the potential for a large, rapid impact constitute a clear advantage.

---

## Disadvantage (for the attacker)

**Easily detectable and mitigatable by network‑level defenses**  

Because network‑level DoS attacks generate abnormal traffic patterns (e.g., a sudden spike in SYN packets, packets with spoofed source addresses, or unusually high amplification ratios), they are **readily visible to intrusion‑detection systems, traffic‑shaping appliances, and upstream providers**.  

*Reasoning*  

| Aspect | Explanation |
|--------|-------------|
| **Signature‑based detection** | Many DoS vectors have characteristic packet headers (e.g., SYN packets with no ACK, identical payloads) that IDS/IPS can flag and block. |
| **Rate‑limiting and scrubbing** | ISPs and CDNs can deploy rate‑limiters or traffic‑scrubbing services that drop excess traffic before it reaches the victim, nullifying the attack. |
| **Source‑address spoofing countermeasures** | Anti‑spoofing filters (e.g., BCP 38) reduce the efficacy of amplification attacks that rely on forged source IPs, forcing the attacker to use real addresses that can be traced. |
| **Legal traceability** | The large volume of traffic often traverses intermediate networks that log flow data, increasing the risk of attribution and prosecution. |

Consequently, while network‑level DoS attacks are simple to launch, they are also **highly observable and can be mitigated** by standard defensive mechanisms, representing a significant drawback for the attacker.
