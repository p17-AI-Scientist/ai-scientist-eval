# Reasons for Security Problem

1. **Amplification Attacks**: Allowing recursive queries from the Internet can make the enterprise's resolver vulnerable to DNS amplification attacks. In such attacks, an attacker sends a small DNS query with a spoofed IP address (the victim's IP) to the open resolver. The resolver then sends a much larger response to the victim's IP, potentially overwhelming the victim's network with traffic. This can lead to denial-of-service (DoS) conditions for the victim.

2. **Cache Poisoning**: Open recursive resolvers are more susceptible to cache poisoning attacks. In cache poisoning, an attacker sends forged DNS responses to the resolver, hoping to overwrite valid DNS records in the resolver's cache. If successful, the attacker can redirect the enterprise's users to malicious sites or intercept their communications. This is a significant security risk as it can lead to data breaches, phishing attacks, or malware distribution.

By restricting recursive queries to internal networks only, the enterprise can mitigate these risks and enhance its overall security posture.
