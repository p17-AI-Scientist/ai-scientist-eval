# Question B.2 – Network‑level DoS (1 point)

**Advantage (for the attacker)**

- **Low cost and high impact per unit effort** – A network‑level DoS attack (e.g., TCP SYN flood, UDP flood, or amplification attack) can be launched by sending a large volume of packets that require only modest bandwidth from the attacker’s side.  Because the victim’s network stack must allocate resources for each incoming packet, a relatively small amount of attacker‑generated traffic can saturate the victim’s bandwidth, CPU, or connection table, causing a denial of service.  This asymmetry makes the attack cheap to mount while still yielding a disruptive effect.

**Disadvantage (for the attacker)**

- **Easily detectable and mitigable** – Network‑level attacks generate conspicuous traffic patterns (high packet rates, unusual source IPs, or malformed headers) that are readily identified by intrusion‑detection systems, traffic‑shaping appliances, or upstream providers.  Once detected, the traffic can be filtered, black‑holed, or the attacker’s IPs can be blocked, which limits the attack’s longevity and may expose the attacker’s infrastructure to traceability.

---

*Both points are expressed from the attacker’s perspective, as required.*