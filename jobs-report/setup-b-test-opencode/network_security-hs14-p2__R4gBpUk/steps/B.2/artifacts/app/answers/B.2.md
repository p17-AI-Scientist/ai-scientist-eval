# Question B.2: Advantages and Disadvantages of Network‑Level DoS Attacks (Attacker Perspective)

## Advantage
### High impact with minimal effort per request
- **Amplification of effect**: Network‑level DoS attacks (e.g., SYN flood, UDP flood, amplification attacks) target the victim’s **bandwidth, connection‑handling tables, or routing infrastructure**.  A single malicious packet can trigger a much larger response from the victim or a third‑party reflector (as in DNS or NTP amplification).  Consequently, the attacker can **exhaust a large amount of the victim’s resources** while sending relatively few bytes of traffic.
- **Low cost of execution**: The attacker only needs to generate raw packets or use compromised hosts (botnets).  No sophisticated application‑level logic or exploitation of software bugs is required, reducing development time and the risk of detection during the preparation phase.
- **Scalability**: By leveraging a botnet, the attacker can increase the attack bandwidth proportionally to the number of compromised machines, making the attack **easily scalable** without changing the underlying technique.

> **Resulting benefit:** The attacker attains a **high return‑on‑effort** – substantial service disruption for a modest investment in infrastructure.

---

## Disadvantage
### High exposure and traceability of the traffic source
- **Network‑level traffic is visible**: Packets travel over the public Internet and can be captured by intermediate routers, ISP monitoring systems, or the victim’s own traffic‑analysis tools.  Unlike application‑level attacks that may hide inside legitimate‑looking payloads, raw flood traffic often contains **characteristic patterns** (e.g., repetitive IP/port combinations, constant packet sizes) that are easy to fingerprint.
- **Mitigation and attribution**: Defences such as **Ingress/Egress filtering (BCP‑38)**, **rate‑limiting**, **black‑holing**, and **DDoS scrubbing services** can quickly identify and filter the offending traffic.  Once filtered, the attacker’s traffic is **nullified**, wasting the attacker’s bandwidth.
- **Legal risk**: Because the source IPs (or at least the direction of traffic) are observable, law‑enforcement agencies can issue subpoenas to ISPs for logs, especially when the attacker fails to adequately spoof or anonymize the traffic.  This increases the probability of **legal repercussions**.

> **Resulting drawback:** The attacker faces a **greater chance of detection, mitigation, and attribution**, which can lead to loss of botnet resources, blocked IPs, or legal consequences.

---

## Summary
From the attacker’s perspective, network‑level DoS attacks provide the **advantage of high impact with low per‑packet effort and easy scalability**, while suffering the **disadvantage of high visibility, easier mitigation, and increased risk of attribution**.
