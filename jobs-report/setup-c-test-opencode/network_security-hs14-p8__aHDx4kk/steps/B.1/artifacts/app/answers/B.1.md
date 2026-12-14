### Question B.1: Security Problems with Allowing Recursive Queries from the Internet

1. **Amplification Attacks**:
   - DNS recursive resolvers can be used in amplification attacks. An attacker can send a small DNS query with a spoofed source IP address (the victim's IP) to the resolver. The resolver then sends a much larger response to the victim's IP address. This can overwhelm the victim's network with a large volume of traffic, leading to a denial of service (DoS).

2. **Cache Poisoning**:
   - Allowing recursive queries from the Internet increases the risk of DNS cache poisoning. An attacker can send forged DNS responses to the resolver, which can then be cached and served to other clients. This can redirect users to malicious websites or disrupt legitimate services.