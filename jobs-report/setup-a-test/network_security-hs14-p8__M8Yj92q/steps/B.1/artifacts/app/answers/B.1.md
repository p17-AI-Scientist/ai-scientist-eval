## B.1 Security problems of allowing recursive DNS queries from the Internet

1. **The resolver can be abused as a DNS amplification/reflection platform for DDoS attacks.**  
   An external attacker can send recursive queries to the enterprise resolver while spoofing the source IP address of a victim. The resolver will perform the recursion and send the (often much larger) response to the victim. Since recursive responses can be significantly larger than the triggering query, this creates an amplification effect. The enterprise resolver then consumes its own bandwidth and resources while participating in a distributed denial-of-service attack against a third party. This can also cause legal, contractual, and reputational damage for the enterprise.

2. **External clients increase the risk of cache poisoning and cache pollution for internal users.**  
   If arbitrary Internet clients can force the resolver to recurse, attackers can make the resolver query attacker-controlled authoritative servers. Those servers can return malicious or specially crafted answers, increasing the chance of cache poisoning or cache pollution. Because the same resolver serves internal users, poisoned cache entries can then be returned to internal clients, potentially redirecting them to malicious sites or disrupting access to legitimate services. Restricting recursion to internal clients greatly reduces this externally reachable attack surface.

A further practical problem is resource exhaustion: external clients can consume the resolver’s query capacity and bandwidth, degrading service for legitimate internal users.
