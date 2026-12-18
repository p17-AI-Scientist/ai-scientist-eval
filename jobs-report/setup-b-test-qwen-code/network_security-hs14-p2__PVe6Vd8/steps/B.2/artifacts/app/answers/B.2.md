# Answer B.2 – Network‑level DoS (1 point)

**Question:** *Give one advantage and one disadvantage of network‑level DoS attacks from the point of view of the attacker.*

---

### Advantage for the attacker

**Low cost and high scalability**

- **Reasoning:**  Network‑level DoS attacks, such as SYN floods, UDP floods, or amplification attacks, exploit the victim’s networking stack directly.  The attacker can generate a massive volume of packets with very little computational effort on each packet (often just a few bytes of header).  This allows the attacker to use inexpensive resources – a modest home PC, a botnet node, or even a cloud VM – to produce traffic that overwhelms the target.
- **Exam‑style justification:**  Because the per‑packet processing cost is minimal, the attacker can achieve a high packet‑rate (e.g., millions of packets per second) without needing powerful hardware.  The scalability is further increased when the attacker leverages amplification techniques (e.g., DNS or NTP reflection) that turn a small request into a large response, thereby multiplying the traffic while the attacker’s out‑bound bandwidth remains tiny.

### Disadvantage for the attacker

**High likelihood of traceability and legal consequences**

- **Reasoning:**  Network‑level DoS attacks leave abundant network artefacts (source IPs, packet headers, timing patterns).  Even when the attacker uses IP spoofing, many modern ISPs implement egress filtering (BCP 38) that limits spoofed traffic, and reflected‑amplification attacks expose the victim’s address as the source of the amplified packets, which can be traced back to the attacker’s upstream provider.
- **Exam‑style justification:**  The large volume of traffic makes it easier for defenders and law‑enforcement to capture flow records, perform traffic‑analysis, and issue subpoenas to the upstream ISP.  Consequently, the attacker faces a higher risk of attribution, possible legal action, and the need to invest in additional evasion infrastructure (botnets, anonymising services), which raises the operational cost and complexity of the attack.

---

**Summary:**
- *Advantage:* Network‑level DoS attacks are cheap and can be scaled to very high traffic volumes with minimal per‑packet processing.
- *Disadvantage:* The same high‑volume traffic provides ample forensic evidence, making the attacker more susceptible to detection, traceback, and legal repercussions.
