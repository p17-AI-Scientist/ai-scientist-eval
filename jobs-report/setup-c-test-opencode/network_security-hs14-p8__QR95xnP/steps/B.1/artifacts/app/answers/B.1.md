# Question B.1: Security Problems of an Open Recursive DNS Resolver

## Reason 1: The Resolver Becomes an Instrument for DNS Amplification and Reflection Attacks

When an enterprise DNS resolver accepts recursive queries from arbitrary Internet hosts, it becomes an **open resolver**. Attackers can exploit this misconfiguration in two closely related ways:

### Reflection attacks
An attacker sends a DNS query to the enterprise resolver but **spoofs the source IP address** of the query to match the IP of a third-party victim. The resolver, acting in good faith, processes the recursive query and sends the response to the spoofed victim. The victim receives unsolicited DNS traffic from the enterprise's network, which can be used to:
- Implicate the enterprise in an attack that did not originate from their infrastructure.
- Generate significant unsolicited traffic at the victim's network.

### Amplification attacks
DNS responses can be substantially larger than queries, providing a high **amplification factor**. For example:
- A typical DNS query may be 30–80 bytes.
- A DNS response (especially with DNSSEC RRSIG records, EDNS0 extensions, or large DNSSEC key records) can be 300–4,000 bytes or more.
- This yields an amplification factor of **~10× to 50× or higher**.

An attacker can simultaneously spoof thousands of victim IPs and query the open resolver, causing the resolver to generate amplified responses directed at all those victims. This turns the enterprise's DNS infrastructure into a powerful, high-bandwidth DDoS amplification engine. The legal, operational, and reputational consequences for the enterprise can be severe — the enterprise's IP address appears as the source of the attack traffic, potentially triggering upstream ISP rate-limiting, blackholing, or even legal action.

**Mitigation:** The resolver should restrict recursive queries to known, authorized clients (internal networks and perhaps VPN users) using **response policy zones (RPZ)**, access control lists (ACLs), or network segmentation. The enterprise should never expose a recursive resolver directly to the public Internet.

---

## Reason 2: Resource Exhaustion and Denial of Service Against Internal Users

Even without spoofed traffic, an open resolver is vulnerable to **direct resource exhaustion attacks** from the Internet, which degrade or destroy the DNS service for legitimate internal users:

### CPU exhaustion
Each recursive query requires the resolver to:
1. Look up its cache; on cache miss, perform multiple iterative queries to authoritative servers.
2. If DNSSEC validation is enabled, perform **cryptographic operations** (signature verification, key validation) for every resolved name — these operations are computationally expensive and cannot be trivially parallelized.

An attacker can flood the resolver with a high rate of queries, including queries for names that are not cached, forcing the resolver into continuous recursive lookups and DNSSEC validation. The resolver's CPU becomes saturated, and it can no longer serve legitimate internal queries promptly.

### Cache exhaustion / cache poisoning
An attacker can flood the resolver with queries for different, rarely-seen names, filling the cache with **low-value or attacker-crafted entries** that push out legitimate cached data. This increases cache miss rates for internal users, forcing more iterative queries and increasing latency for all users.

More critically, this opens the door to **DNS cache poisoning** (also called DNS spoofing). If the resolver is open to the Internet, an attacker can send a very large number of forged DNS responses in parallel, attempting to guess the resolver's transaction ID and port number. The higher the volume of forged responses, the greater the probability of a match. A successful poisoning attack can redirect traffic to attacker-controlled infrastructure, enabling man-in-the-middle attacks, credential harvesting, and malware distribution for all internal users who resolve the poisoned domain.

### Bandwidth exhaustion
An open resolver can be targeted with a volumetric DoS attack that saturates the network interface connecting the resolver to the Internet. Even if the resolver itself is not compromised, the bandwidth consumed by attack traffic leaves insufficient capacity for legitimate DNS resolution queries and responses.

---

## Summary

| Threat Category | Impact on Enterprise | Impact on Third Parties |
|---|---|---|
| Amplification/Reflection | Reputational/legal risk; resolver potentially blocked by upstream ISPs | Primary victims suffer DDoS traffic |
| Resource Exhaustion / Cache Poisoning | Internal DNS service degrades or becomes unreliable | N/A |

The core principle is that a DNS resolver should only serve clients it trusts. Allowing the Internet to use it for recursive queries violates this principle and turns the enterprise's infrastructure into an attack vector (amplification) and an easy target (DoS, poisoning).
