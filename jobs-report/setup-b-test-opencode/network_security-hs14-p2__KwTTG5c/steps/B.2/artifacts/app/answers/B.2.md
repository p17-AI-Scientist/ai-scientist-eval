# Answer B.2 – Attacker‑Perspective on Network‑Level DoS (1 point)

## Advantage (for the attacker)
**Low‑cost, high‑impact disruption**
- **Explanation:**  Network‑level DoS attacks (e.g., SYN flood, UDP flood, amplification attacks) target the victim’s **network stack** and **bandwidth**.  By sending a massive volume of packets, the attacker can overwhelm the victim’s inbound link or processing capacity with relatively inexpensive resources (a botnet, cloud instances, or even a single high‑throughput connection).  The cost per unit of traffic is low, especially when the attacker uses reflection/amplification techniques that leverage third‑party servers to multiply the traffic.  Consequently, a modest investment can cause a disproportionate denial of service, which is attractive from a strategic or extortionist standpoint.

---

## Disadvantage (for the attacker)
**Easily detectable and mitigatable at the network edge**
- **Explanation:**  Because the attack traffic is voluminous and often exhibits characteristic patterns (e.g., malformed SYN packets, repetitive source ports, or abnormal traffic spikes), network‑defence devices such as firewalls, intrusion‑prevention systems, and ISP‑level scrubbing centers can **detect** the anomaly quickly.  Mitigation techniques—rate‑limiting, black‑holing, BGP blackholing, DDoS mitigation services—can be deployed with minimal delay, cutting off the attacker’s traffic.  Moreover, the attacker’s IP addresses (or the reflectors used in amplification) may be exposed, leading to legal attribution or retaliation.  Hence the attack’s **success window** is often short and requires constant adaptation, raising operational complexity for the attacker.

---

## Summary
- **Advantage:** The attacker can achieve a large denial‑of‑service effect at low cost by flooding the target’s network bandwidth.
- **Disadvantage:** The same high‑volume traffic is conspicuous, making it relatively easy for defenders to detect, filter, and block, thereby limiting the attack’s effectiveness and increasing the attacker’s exposure.