# Question B.1 — Why allowing Internet recursive queries is a security problem

Allowing recursive DNS queries from the Internet — i.e. operating the enterprise's resolver as an **open resolver** — introduces multiple distinct security risks. Two principal reasons are described below.

---

## 1. Exploitation as a DNS Amplification / Reflection DDoS Attack Vector

When a resolver is reachable by the public Internet, any attacker can send queries to it while **spoofing the source IP address** of the UDP datagram to be the IP address of a third-party victim. The resolver then performs the recursive resolution on behalf of the attacker and sends the (often large) response to the spoofed victim address.

### Amplification factor

A standard DNS query may be just a few dozen bytes, but the corresponding response can be several hundred bytes — and when DNSSEC-signed responses are returned, they routinely exceed **1 400 bytes**. The amplification factor is therefore on the order of **10×–50×** (or more for large RRSETs or anycast-based responses).

### Consequences for the enterprise

- **Collateral damage / legal exposure:** The enterprise's IP address range becomes a participant in a distributed denial-of-service (DDoS) attack. Upstream providers may **blackhole** the enterprise's IP range, causing a self-inflicted outage for legitimate users. The enterprise could also face legal liability or cease-of-service demands.
- **Policy violations:** Most Internet service agreements and cloud-provider terms of service explicitly prohibit operating open resolvers. Non-compliance can result in contract termination.

---

## 2. Resource Exhaustion (Denial of Service) against Internal Services

An open resolver accepts recursive queries from unauthenticated, anonymous sources. Attackers can **flood** the resolver with an arbitrary volume of queries, producing two harmful effects:

### Cache pollution

Every new recursive query may insert a fresh entry into the resolver's cache. An attacker can craft queries for rare or nonexistent domain names, filling the cache with useless entries. Because resolver caches are bounded in size, legitimate cached records (e.g. widely-used corporate services or frequently accessed Internet resources) are **evicted**. Internal users then experience degraded performance because every query must again traverse the full resolution chain to authoritative name servers.

### Direct resource exhaustion

Even without cache pollution, each recursive resolution demands CPU, memory, and network I/O. A sustained attack from many sources (or a single high-bandwidth source) can **saturate the resolver's resources**, making it unresponsive for legitimate internal users. The enterprise's own employees then lose access to both internal and external name resolution — a denial of service of the DNS service itself.

---

## Summary

| Attack | Mechanism | Impact on Enterprise |
|---|---|---|
| Amplification/reflection DDoS | Attacker spoofs victim IP; resolver sends large responses to victim | Enterprise becomes a DDoS amplifier; IP may be blackholed; legal/contractual risk |
| Resource exhaustion | Unrestricted recursive queries flood cache and CPU | Internal users lose DNS resolution; degraded performance or outage |

These two risks are the primary reasons why recursive resolvers should **restrict access to known, trusted clients only** — typically internal network prefixes or authenticated users (e.g. VPN connections) — and never be open to the Internet.
