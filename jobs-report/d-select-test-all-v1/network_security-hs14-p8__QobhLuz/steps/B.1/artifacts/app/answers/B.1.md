# Question B.1 – Security problems of exposing recursive DNS to the Internet

**Reason 1 – Amplification‑and‑reflection DDoS attacks**

When the enterprise’s recursive resolver is reachable from the public Internet it can be abused as a *DNS reflector*. An attacker sends DNS queries with a spoofed source address (the victim’s IP) to the resolver. Because the resolver is authoritative for the internal zones or simply performs recursion, it will issue one or more outbound queries to other name servers, collect the responses and finally send a (much larger) answer back to the spoofed source address.  This amplification factor (often >10×) lets the attacker generate massive traffic toward the victim while only sending a small amount of traffic of his own.  The enterprise therefore becomes part of a botnet that can be used to launch DDoS attacks against arbitrary targets, and its own network may also be flooded with the return traffic.

**Reason 2 – Cache‑poisoning / information leakage**

A public recursive resolver can be probed by anyone on the Internet.  An attacker can issue crafted queries that cause the resolver to cache malicious or forged records (e.g., a bogus `A` record for a corporate domain).  Subsequent legitimate internal users who rely on the same resolver will obtain the poisoned entry and be redirected to an attacker‑controlled host, enabling phishing, man‑in‑the‑middle, or malware distribution.  Moreover, because the resolver is reachable externally, an attacker can enumerate the cache contents (via “zone‑transfer‑like” techniques or timing attacks) and learn which internal hostnames and services have been looked up recently, leaking internal network topology and potentially sensitive domain names.

Both of these issues arise precisely because the resolver is *exposed* to the Internet, contrary to the principle that recursive resolvers should be confined to trusted networks.
