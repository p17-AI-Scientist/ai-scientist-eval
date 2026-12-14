# Reasons why allowing recursive queries from the Internet is a security problem

1. **Amplification Attacks (DNS Amplification)**
   - DNS recursive resolvers typically return much larger responses than the queries they receive.
   - Attackers can exploit this by sending small, spoofed queries to the open resolver with a forged source IP address (the victim's IP).
   - The resolver then sends large responses to the victim's IP, potentially overwhelming their network with traffic.
   - This creates a distributed reflection and amplification attack, where the resolver unwittingly becomes part of the attack infrastructure.

2. **Cache Poisoning Vulnerabilities**
   - When a resolver accepts queries from untrusted sources, it becomes more vulnerable to cache poisoning attacks.
   - Attackers can send malicious responses to queries they've initiated, potentially poisoning the resolver's cache with incorrect DNS data.
   - This tainted information can then be served to legitimate internal clients, redirecting them to malicious sites or disrupting services.
   - The open nature of the resolver makes it easier for attackers to predict transaction IDs and source ports, increasing the success rate of poisoning attempts.