### Reasons for Security Problems with Allowing Recursive Queries from the Internet

1. **Amplification Attacks**:

   Allowing recursive queries from the Internet can be exploited in Distributed Denial of Service (DDoS) attacks. Attackers can send small DNS queries with spoofed IP addresses to the enterprise's resolver. The resolver, in turn, sends large responses to the spoofed IP addresses, which are often the IP addresses of the attackers' victims. This results in a significant amplification of the attack traffic, overwhelming the victims' networks.

   The amplification factor is high because DNS responses are typically much larger than the corresponding queries. For example, a 60-byte query can result in a 400-byte response, leading to a 6.67x amplification. This makes DNS resolvers attractive targets for amplification attacks.

2. **Cache Poisoning**:

   Open recursive resolvers are more vulnerable to cache poisoning attacks. In cache poisoning, an attacker sends forged DNS responses to the resolver's cache, causing it to return incorrect data to clients. This can redirect users to malicious websites, leading to phishing attacks, malware distribution, or other malicious activities.

   The risk of cache poisoning increases when the resolver is open to the Internet because attackers can send a large number of queries from different source IP addresses, increasing the chances of successful poisoning. Moreover, open resolvers can be used to poison the caches of other resolvers, amplifying the impact of the attack.

   Cache poisoning can have severe consequences, as it can compromise the security and privacy of the enterprise's users. For example, it can allow attackers to intercept sensitive information, such as login credentials, or to distribute malware to the users' devices.