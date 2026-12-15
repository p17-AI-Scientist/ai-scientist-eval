# Question B.3 – Service‑level DoS attacks

**Advantage (for the attacker)**

- **Low cost of impact per compromised host** – A service‑level DoS attack targets an entire application or service (e.g., a web‑mail service, a DNS resolver) rather than a single IP address.  By flooding the *service* the attacker can affect *all* legitimate users of that service with a relatively modest amount of traffic.  This amplifies the return on the attacker’s investment: the bandwidth or bot‑net required to cause a noticeable outage is often lower than the bandwidth needed to take down a comparable number of individual hosts.

**Reasoning**: The attacker does not need to discover or compromise many distinct targets; the attack traffic is directed at a single well‑known endpoint (port, URL, API).  Consequently the same botnet or amplification technique can generate a large denial of service for many victims at once, which is especially attractive when the attacker’s resources are limited.

---

**Disadvantage (for the attacker)**

- **Higher chance of detection and mitigation** – Service‑level DoS attacks generate a conspicuous, high‑volume traffic pattern that is easy for network operators and intrusion‑detection systems to recognise.  Because the traffic is directed at a single, well‑known service, defensive measures (rate‑limiting, scrubbing centres, anycast dispersion, CDN caching) can be deployed quickly and effectively.  The attacker therefore faces a greater risk that the attack will be mitigated, traced back through traffic‑shaping or upstream filtering, and that the effort will be wasted.

**Reasoning**: Unlike low‑and‑slow attacks or distributed attacks that blend with normal traffic, a service‑level flood stands out in flow‑statistics and triggers automated mitigation.  The attacker must expend additional resources to evade detection (e.g., using encryption, rotating botnets), which reduces the net benefit of the attack.

---

*Both points are framed from the attacker’s perspective, as required.*