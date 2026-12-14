# DNS Security — Question B.1

## Two Reasons Why Exposing a Recursive Resolver to the Internet Is a Security Problem

### 1. Open Resolver Abuse for DNS Amplification DDoS Attacks

An enterprise resolver that accepts recursive queries from arbitrary source IPs on the Internet is an **open resolver**. Attackers can exploit it as a high-bandwidth amplification vector in distributed denial-of-service (DDoS) attacks.

**Mechanism:** The attacker sends DNS queries to the open resolver, forging the source IP address in the UDP packet header to be the victim's address. Because the resolver is configured to perform recursive resolution for any client, it processes the query and sends the (often much larger) response to the victim. DNS responses can be **10× to 50× larger** than the query — particularly for responses with many records, large TXT/SPF records, DNSSEC-signed responses, or ANY queries. This amplification factor, multiplied by the resolver's bandwidth and the sheer scale of the botnet controlling the attacker's traffic, can easily generate multi-gigabit or multi-terabit traffic floods.

**Impact on the enterprise:** The resolver's own network link becomes saturated, degrading or completely disrupting DNS resolution for legitimate internal users. In severe cases, the enterprise may also be held accountable for traffic originating from its IP range, potentially leading to its IP addresses being blacklisted by upstream providers or participating ISPs.

**Mitigation:** Restrict recursion to trusted clients only (e.g., internal subnets), implement rate limiting, and block `ANY` queries.

### 2. Internal Network Reconnaissance and Information Disclosure

An internet-facing recursive resolver leaks the enterprise's internal DNS namespace and network topology to unauthorized external parties.

**Mechanism:** When an external attacker queries the resolver, they can enumerate internal hostnames, subdomains, IP address ranges, service records (e.g., mail servers, domain controllers, development/staging servers), and other DNS metadata (via SOA records, zone transfers if misconfigured, etc.). Even without zone-transfer access, a comprehensive scan of the internal zone reveals the structure of the enterprise's infrastructure — which hosts exist, which services they run, and how the network is segmented.

**Impact on the enterprise:** This information serves as **free reconnaissance** for subsequent targeted attacks. An attacker can correlate discovered hostnames and IP addresses with publicly known vulnerabilities, craft phishing emails referencing internal services, target specific high-value assets (e.g., domain controllers, VPN gateways, CI/CD servers), or even perform lateral movement by mapping out which internal hosts are most critical. Additionally, if the resolver is configured to forward internal queries to external authoritative servers (or if split-horizon DNS is not implemented), the attacker may be able to resolve **internal-only names** that should never be reachable from the Internet, effectively bypassing the perimeter security model.

**Mitigation:** Implement split-horizon DNS (internal resolvers for internal names, external resolvers for public names), strictly limit recursive query sources, and ensure internal zones are not resolvable from the Internet-facing resolver.
