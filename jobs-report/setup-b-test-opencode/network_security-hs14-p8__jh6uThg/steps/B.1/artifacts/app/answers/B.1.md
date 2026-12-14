# Question B.1 – Security Problems of Exposing an Internal Recursive Resolver to the Internet

When an organization configures its internal DNS resolver to accept recursive queries from any host on the Internet, the resolver becomes a valuable asset for attackers and a liability for the enterprise. Two major security problems arise:

---
## 1. Amplification‑and‑Reflection DDoS Vector

**Reasoning:**
- A recursive resolver will take any DNS query it receives, follow the delegation chain, and return the final answer (or an error) to the *source address* of the query.
- An attacker can spoof the source IP address of the query to be that of a victim. The resolver then sends a relatively large DNS response (often several hundred bytes, especially for DNSSEC‑signed or DNS‑based‑authentication‑of‑named‑entities responses) to the victim’s address.
- Because the attacker can generate many such spoofed queries, the victim receives a flood of unsolicited traffic whose total volume may be orders of magnitude larger than the attacker’s outbound bandwidth – a classic **reflection/amplification** attack.
- Open resolvers are a well‑known component of *DNS amplification* botnets (e.g., the Memcached‑style attacks). By exposing an internal resolver, the enterprise inadvertently contributes to the global DDoS ecosystem and may also become the *target* of a retaliation‑style attack that exhausts its own network resources.

**Implications for the enterprise:**
- Loss of bandwidth and increased latency for legitimate services.
- Possible black‑listing of the enterprise’s IP ranges by upstream providers.
- Legal or reputational consequences for enabling a DDoS platform.

---
## 2. Information Leakage and Cache‑Poisoning Opportunities

**Reasoning:**
- Recursive resolvers maintain a cache of recent query results. By allowing arbitrary external clients to trigger recursion, an attacker can *probe* the cache state, deducing which internal or private names have been recently resolved (e.g., `printer.local`, `vpn.corp.example`). This is a side‑channel that reveals aspects of the internal network topology and naming conventions.
- Moreover, the attacker can craft malicious queries (e.g., *cache‑poisoning* attempts using *DNSSEC‑bypass* techniques or *NSEC* record manipulation). If the resolver’s configuration is weak (e.g., lax bailiwick checks, disabled DNSSEC validation), the attacker may inject forged records, causing internal users to receive falsified DNS data.
- Even when DNSSEC is enabled, the resolver still must perform validation; a malicious client can flood it with crafted queries that force validation of large DNSSEC chains, exhausting CPU and memory (a **resource‑exhaustion DoS**). This is sometimes called a *cache‑flush* or *validation‑storm* attack.

**Implications for the enterprise:**
- Exposure of internal hostnames and services to the public Internet, violating confidentiality.
- Potential for man‑in‑the‑middle attacks on internal clients when poisoned records are cached.
- Degradation of resolver performance, leading to delayed name resolution for legitimate internal users.

---
## Summary

Allowing recursive queries from the Internet turns an internal DNS resolver into a public service that can be abused for **(1) amplification‑based DDoS attacks** and **(2) information leakage / cache‑poisoning attacks**. Both undermine the security posture of the enterprise by exposing internal network details, enabling denial‑of‑service conditions, and possibly facilitating broader attacks against the organization’s infrastructure.
