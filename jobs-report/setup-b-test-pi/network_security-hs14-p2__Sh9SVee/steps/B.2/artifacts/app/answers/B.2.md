# Denial of Service – Question B.2

**Question:** *Give one advantage and one disadvantage of network‑level DoS attacks from the point of view of the attacker.*

---

## Advantage for the Attacker
### High impact with relatively low effort per packet
- **Amplification & volumetric nature** – Network‑level attacks (e.g., SYN flood, UDP‑reflection, IP‑spoofed ICMP flood) exploit the fact that the victim’s underlying **transport or routing infrastructure** must process *every* packet that reaches it.  The attacker can generate a huge amount of traffic by sending a modest number of packets or by leveraging reflected traffic from third‑party servers.
- **Low per‑packet cost** – Each packet is usually a few bytes; the attacker can fire millions of packets per second using inexpensive commodity hardware or cloud‑based botnets.  Consequently the **cost‑to‑damage ratio** is favorable: a small monetary investment (or a hijacked botnet) can cause a service outage lasting minutes to days.
- **No need for application‑specific knowledge** – The attacker does not need to understand the victim’s software stack; merely saturating bandwidth or exhausting connection tables is sufficient.  This broad applicability makes the attack easier to launch across many targets.

## Disadvantage for the Attacker
### High visibility and effective mitigation
- **Traffic fingerprintability** – Network‑level floods generate massive amounts of anomalous traffic that can be easily detected by upstream routers, IDS/IPS, or traffic‑analysis systems.  The attack is therefore **highly visible**, making it easier for defenders to identify the source prefixes, apply BGP blackholing, rate‑limit, or deploy scrubbing services.
- **Requirement of large bandwidth or botnet** – To overwhelm a well‑provisioned target (e.g., a large CDN) the attacker must control a botnet or bandwidth comparable to the victim’s capacity (tens or hundreds of Gbps).  Acquiring, maintaining, and coordinating such resources is **expensive and logistically complex**.
- **Legal and attribution risk** – Because the attack travels over the public Internet, the packets can be logged by multiple intermediate networks.  Law‑enforcement agencies can trace the traffic back to the attacker’s ISP or compromised hosts, increasing the risk of attribution and prosecution.

---

### Summary
- **Advantage:** Network‑level DoS attacks can produce a *large destructive effect* with *minimal per‑packet effort* and without needing deep knowledge of the victim’s application, giving the attacker a good cost‑to‑damage ratio.
- **Disadvantage:** The same volumetric nature makes the attack *highly detectable* and forces the attacker to **command substantial bandwidth or a large botnet**, raising operational costs and the likelihood of attribution.
