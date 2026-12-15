# Reasons why allowing recursive DNS queries from the Internet is a security problem

1. **Amplification Attacks**:
   - DNS responses are typically larger than the corresponding queries.
   - Attackers can send queries with a spoofed source IP address matching the target victim.
   - The enterprise's DNS resolver will then send the larger response to the victim, amplifying the volume of data.
   - This can be used in Distributed Denial of Service (DDoS) attacks against third parties, potentially involving the enterprise's resolver in malicious activities and leading to its IP being blacklisted.

2. **Cache Poisoning Vulnerability**:
   - Open resolvers are more vulnerable to cache poisoning attacks.
   - Attackers can send forged responses to the resolver's queries.
   - This can poison the cache with incorrect records, leading to internal users being redirected to malicious sites.
   - It can also enable man-in-the-middle attacks by redirecting traffic through attacker-controlled systems.