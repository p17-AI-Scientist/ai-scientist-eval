# DNS Security — Question B.1: Why Allowing Recursive Queries from the Internet Is a Problem

---

## Reason 1: The Resolver Becomes an Open Relay for DNS Amplification DDoS Attacks

An enterprise DNS resolver that accepts recursive queries from arbitrary Internet sources is an **open resolver**. Open resolvers are a well-known building block for **DNS amplification/reflection DDoS attacks**.

**How it works:** An attacker crafts a small DNS query (e.g., ~60 bytes) and spoofs the source IP address so that it appears to belong to the victim. This query is sent to the open resolver, which processes it recursively and sends a large response (potentially several thousand bytes, especially for DNSSEC-signed zones or records with many resource records) to the spoofed IP — the victim. The **amplification factor** (response size ÷ query size) can easily exceed 50× or even 100×.

**Why this harms the enterprise:**

- The enterprise's DNS server is conscripted into the attack. Its **outbound bandwidth** is consumed sending responses to multiple victims, potentially saturating the organization's Internet connection and degrading or blocking legitimate traffic.
- The enterprise's IP ranges may end up on **DNSBLs (DNS Black Lists)** or ISP abuse complaint lists, resulting in the organization's traffic being deprioritized or blocked by upstream providers.
- The enterprise could face **legal and reputational consequences**, as it appears to be providing infrastructure for criminal activity.

This is a direct consequence of allowing unrestricted recursion: a resolver that blindly answers recursive queries from any source on the Internet is trivially exploitable at scale.

---

## Reason 2: Information Disclosure and Increased Exposure to Cache Poisoning

### 2a — Internal Network Reconnaissance

Recursive queries from the Internet enable **DNS-based reconnaissance** against the enterprise's internal infrastructure:

- An attacker can query the open resolver for subdomains, MX records, TXT (including SPF, DKIM) records, and internal CNAME targets. This reveals the organization's internal domain hierarchy, mail architecture, CDN choices, and possibly internal hostnames.
- The resolver's **response behavior** (e.g., NXDOMAIN vs. valid response, or DNSSEC NSEC/NSEC3 proofs) can be used for domain enumeration and to determine which subdomains exist.

Even if the internal zones are not directly delegated to the public resolver, queries may traverse into internal forwarders or return authoritative answers for the organization's own public zones, leaking information that aids further attacks (e.g., targeted phishing with accurate infrastructure details).

### 2b — Expanded Attack Surface for Cache Poisoning

By accepting recursive queries from the global Internet, the resolver faces a vastly larger number of concurrent transactions. Each DNS query generates a transaction ID, uses a (often weak) 16-bit random source port, and involves timing-sensitive race conditions with authoritative servers. **More queries mean more opportunities** for an attacker to:

- Flood the resolver with fraudulent responses from a forged authoritative server, attempting to win the race and **poison the cache** with malicious records.
- Perform **rebinding attacks** or redirect internal users to attacker-controlled servers.
- Exploit any weaknesses in the resolver's implementation (e.g., predictable transaction IDs, insufficient source-port entropy).

DNSSEC mitigates cache poisoning, but many enterprises run resolvers without full DNSSEC validation. Even with DNSSEC, an open resolver's availability is degraded by the extra load from bogus responses.

---

## Summary

Allowing Internet-sourced recursive queries on an enterprise DNS resolver:

1. **Turns the server into an open relay** exploitable for DNS amplification DDoS attacks, endangering the enterprise's own connectivity and reputation.
2. **Leads to information disclosure** (internal topology, zone records) and **widens the attack surface** for cache poisoning and other DNS-layer attacks.

The standard mitigation is to restrict recursive queries to known, trusted clients (e.g., the enterprise's internal networks via ACLs) while optionally providing a separate, hardened public resolver for legitimate external users.
