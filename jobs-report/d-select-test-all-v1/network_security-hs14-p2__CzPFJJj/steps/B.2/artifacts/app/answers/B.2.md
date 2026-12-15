# Question B.2 – Network‑level DoS attacks

**Advantage (for the attacker)**

- **Low cost and low technical barrier** – A network‑level denial‑of‑service attack (e.g., SYN flood, UDP flood, amplification attack) can be launched with minimal resources.  The attacker only needs a modest amount of bandwidth or can rent/botnet‑controlled hosts for a few dollars per hour.  Because the attack exploits the victim’s network stack rather than a specific application, the attacker does not have to understand the target’s software internals; a simple script or a ready‑made tool is sufficient.  This makes it attractive when the attacker wants a quick disruption without investing in sophisticated exploits.

**Disadvantage (for the attacker)**

- **High visibility and attribution risk** – Network‑level floods generate large volumes of traffic that are easy to detect with standard network‑monitoring and intrusion‑detection systems.  The traffic patterns (e.g., spoofed source IPs, unusual packet rates) are logged at upstream routers and ISPs, providing investigators with data that can be used to trace the attack back to the attacker’s infrastructure (especially if a botnet is used).  Consequently, the attacker faces a greater chance of being identified, black‑listed, or legally prosecuted compared with more covert attacks such as application‑level exploits.

*Both points are expressed from the attacker’s perspective, highlighting a practical benefit (low effort/cost) and a significant drawback (exposure and traceability).*