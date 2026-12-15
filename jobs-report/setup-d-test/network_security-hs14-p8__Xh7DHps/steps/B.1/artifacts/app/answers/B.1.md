# Question B.1 — Why Open Recursive Resolvers Are a Security Problem

When an enterprise DNS resolver accepts recursive queries from arbitrary sources on the Internet (i.e., it becomes an *open recursive resolver*), it exposes the enterprise to multiple serious security risks. Two of the most significant reasons are described below.

---

## Reason 1: Abuse for Reflective/Denial-of-Service Amplification Attacks

**Problem.** An open recursive resolver can be weaponised by attackers to launch *amplification* denial-of-service (DoS) attacks against third-party targets.

**How the attack works.** An attacker sends DNS queries to the enterprise's open resolver, but spoofs the source IP address in the IP/UDP header so that it matches the IP address of a victim. The resolver, unaware of the spoofing, processes the recursive query and sends the (often substantially larger) response to the victim's IP address instead of to the attacker. This is the *reflection* phase.

The *amplification* factor arises because a small, maliciously crafted query (sometimes only ~60 bytes) can elicit a much larger response (often 280+ bytes for standard DNS, and up to several kilobytes when DNSSEC signatures or oversized records are involved). Typical amplification factors range from 5x to 50x, and in some cases much higher.

**Why this is a security problem for the enterprise.**

- **Bandwidth exhaustion and resource consumption.** The enterprise's internet link and resolver infrastructure bear the cost of serving the attack traffic, potentially degrading or disrupting service for legitimate internal users.
- **Reputational and legal risk.** The enterprise's IP address appears as the *source* of a large-volume attack. Victims and their ISP can report this traffic, potentially leading to the enterprise's IP being blacklisted or its upstream provider cutting connectivity.
- **Lack of control.** The enterprise is being used as an unwitting attack platform. It gains no benefit from the traffic and has no way to know in advance which targets will be chosen by the attacker.

This is the single most widely cited and operationally impactful reason for the security community's insistence that recursive resolvers must not be open to the Internet.

---

## Reason 2: Increased Exposure to Cache Poisoning (DNS Spoofing) Attacks

**Problem.** By making the resolver accessible from the Internet, an attacker gains the ability to submit a very large number of queries, dramatically increasing the chances of successfully *poisoning* the resolver's cache.

**How the attack works.** A DNS cache poisoning attack targets the resolver's response to a particular query. An attacker must be able to guess the *transaction ID* (a 16-bit field in the DNS header) and/or forge a response from the authoritative name server that arrives before the legitimate response. When the resolver accepts the forged response, the malicious record is cached, and subsequent queries for the same name return the poisoned answer (e.g., redirecting users to a malicious IP address).

The *Damballa/Belkin attack* and subsequent research have shown that making the resolver reachable from the Internet gives attackers a much wider attack surface:

- **More queries = more guesses.** The 16-bit transaction ID space (65 536 possible values) can be brute-forced within seconds if the attacker can flood the resolver with many queries and observe which responses are accepted. An open resolver accessible from the Internet makes this flooding trivial.
- **Server-Side Request Forgery (SSRF) via DNS.** An attacker may not need direct access to the resolver at all if they can induce an internal system to send a query through it (e.g., via web applications, NTP, or SNMP). The open resolver then acts as a pivot for SSRF-like attacks, allowing the attacker to resolve arbitrary internal hostnames or even exfiltrate information via DNS lookups to attacker-controlled domains.

**Why this is a security problem for the enterprise.**

- **User traffic can be redirected.** Once poisoned, users resolving names for the enterprise's own services (web servers, mail servers, internal tools) may be redirected to attacker-controlled hosts, enabling phishing, credential theft, or malware distribution.
- **Man-in-the-middle (MitM) potential.** If the attacker can poison DNS resolution for a site the enterprise communicates with, the attacker can intercept sensitive data in transit.
- **Persistence.** Poisoned records remain in the cache for the TTL of the injected record, meaning all users (not just the attacker's target) are affected until the cache entries expire.
- **Lateral movement within the enterprise.** If the resolver also resolves internal names (common in enterprise environments), cache poisoning can expose internal infrastructure, undermining network segmentation.

---

## Summary

| Risk | Impact | Mechanism |
|---|---|---|
| Amplification DDoS | Bandwidth exhaustion, reputation damage, legal liability | Spoofed-source queries reflected and amplified by open resolver |
| Cache poisoning | Traffic redirection, credential theft, MitM, lateral movement | Brute-force transaction IDs and inject malicious records into resolver cache |

Both risks stem from the same root cause: restricting recursive queries to trusted internal clients limits the attack surface to known, authenticated sources. Opening recursion to the Internet exposes the resolver to the full, untrusted threat landscape of the global Internet.
