# Question B.1 – Attacks on DNS

**Reason 1 – Amplification‑based DDoS attacks**

When the resolver is reachable from the Internet it can be used as an open recursive service.  An attacker can send a small DNS query (e.g., a DNS‑EDNS(0) request with a large *payload* size) that causes the resolver to issue a much larger response toward a victim’s IP address (by spoofing the victim’s address as the source of the query).  Because the resolver will perform the full recursive resolution and return the complete answer (often several kilobytes), the attacker can amplify the traffic by a factor of 10–100×.  The enterprise’s infrastructure therefore becomes a powerful *reflector* that can be abused to launch high‑volume DDoS attacks against arbitrary targets, exhausting bandwidth and causing service disruption for the enterprise itself as well as for the victim.

**Reason 2 – Cache‑poisoning / information leakage**

An external client can force the resolver to resolve arbitrary domain names and subsequently query the cache.  By observing the timing of responses or by deliberately triggering cache‑misses, an attacker can infer which names have been recently looked up by internal users (a classic *dns‑exfiltration* or *side‑channel* attack).  Moreover, if the resolver is configured to allow non‑authenticated recursive queries, it may be exposed to *cache‑poisoning* attacks (e.g., Kaminsky‑style or NSEC‑based injection) that alter the resolver’s cache for domains used inside the company.  Once poisoned, internal clients receive forged DNS records, which can be used for **phishing**, **malware delivery**, or **man‑in‑the‑middle** attacks against internal services.  The enterprise thus loses confidentiality and integrity of its internal name resolution.

These two problems—(1) the resolver becoming a DDoS amplification reflector and (2) the increased surface for cache‑poisoning and information‑leakage—demonstrate why exposing a recursive resolver to the public Internet is a serious security risk.
