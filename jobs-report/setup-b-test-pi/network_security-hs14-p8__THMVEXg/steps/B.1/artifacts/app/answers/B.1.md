# Question B.1: Security Problems of Allowing Recursive Queries from the Internet

Making a DNS resolver open (i.e., accepting recursive queries from arbitrary Internet clients rather than only from the enterprise's internal network) introduces several significant security risks:

---

## 1. DNS Amplification Attacks (Abuse as a Reflected/Amplified DoS Weapon)

An open recursive resolver can be weaponized by an attacker for **amplification/reflection attacks** against third parties. The attacker sends a DNS query to the enterprise's resolver but **spoofs the source IP address** in the IP header to be that of a victim. Because the resolver is open, it accepts and processes the query, then sends the (often large) response to the victim's IP address.

- **Amplification factor**: Many DNS record types (e.g., ANY queries, DNSSEC-signed responses) can return responses significantly larger than the original query (often 10×–50× amplification), magnifying the attack traffic.
- **Impact on the enterprise**: The enterprise's network bandwidth will be consumed by outbound responses to the spoofed victim, potentially saturating the Internet link and degrading service for legitimate users. The enterprise may also be blamed by third parties for facilitating attacks and could face upstream filtering or blackhole routing.
- **Impact on the wider Internet**: The actual victim (which could be any entity on the Internet) is flooded with DNS responses, potentially causing a denial of service.

By restricting recursive access to internal clients only, the enterprise mitigates this risk, since an external attacker cannot easily spoof and target third parties through their resolver.

---

## 2. Cache Poisoning Attacks Leading to Misdirection of Enterprise Users

An open resolver is exposed to a vastly larger set of potential attackers who can attempt to **poison its DNS cache**. In a cache poisoning attack, the attacker sends crafted DNS responses to the resolver before the legitimate response arrives, hoping to insert a fake record (e.g., pointing `www.example-corp.com` to a malicious IP address).

- **How it harms the enterprise**: If the enterprise resolver's cache is poisoned, **all internal users** querying that resolver will receive the poisoned response and be silently redirected to malicious infrastructure. This enables:
  - **Phishing** — users are sent to convincing fake login pages.
  - **Malware distribution** — downloads are redirected to malicious servers.
  - **Man-in-the-middle** — if HTTPS is not properly validated, further exploitation becomes possible.
- **Why openness exacerbates the risk**: An open resolver is queried from a globally diverse set of sources, increasing the number of attack vectors. Attackers can send thousands of forged responses per second, increasing the statistical chance of guessing the query ID (UDP) or exploiting race conditions. A resolver restricted to internal clients reduces the attack surface considerably.

---

## 3. Resource Exhaustion and Denial of Service Against Internal Users

When the resolver is open to the Internet, any unauthenticated external entity can send recursive queries, potentially flooding the resolver with:

- **A large volume of queries**, consuming CPU, memory, and network bandwidth that should be reserved for legitimate internal traffic.
- **Expensive queries** (e.g., queries for DNSSEC records, large DNSKEY or RRSIG sets) that require additional cryptographic verification.

This resource exhaustion can **deny legitimate enterprise users** access to DNS resolution, effectively crippling their ability to browse, access cloud services, or communicate — a denial-of-service against the enterprise's own operations.

---

## 4. Information Leakage

An open resolver can be used by an external attacker to perform **DNS enumeration**:
- The attacker can query for records of domains the enterprise operates (subdomains, MX records, TXT/SPF records, etc.), potentially learning internal infrastructure details, mail server configurations, and other sensitive information.
- By analyzing response timing and content, an attacker may infer internal network structure or the presence of specific services.

A resolver limited to internal clients prevents external reconnaissance through DNS queries.

---

## Summary

| Risk | Consequence |
|------|-------------|
| Amplification attacks | Bandwidth abuse, legal/compliance issues, collateral damage to third parties |
| Cache poisoning | Internal users redirected to malicious sites (phishing, malware) |
| Resource exhaustion | Internal users lose DNS resolution (DoS against the enterprise itself) |
| Information leakage | External reconnaissance of enterprise infrastructure |

Best practice: **Restrict recursive DNS service to authenticated, internal clients only** (e.g., via ACLs based on IP subnets), while allowing external queries to use the resolver only for **authoritative/forwarding** purposes for domains the enterprise administers. This is a fundamental principle in DNS security outlined by RFC 1912 and numerous security guidelines.
