```markdown
1. **Amplification of Distributed Denial of Service (DDoS) Attacks**:
   By allowing recursive queries from the Internet, the enterprise's resolver can be used as an amplifier in DDoS attacks. Attackers can send small DNS queries with spoofed source IP addresses to the resolver, which then responds with much larger responses to the spoofed IP addresses. This can overwhelm the target systems with a large volume of traffic, leading to a denial of service.

2. **Exposure of Internal Network Information**:
   Recursive DNS queries can reveal internal network information. Attackers can query the resolver for internal domain names, which can provide insights into the enterprise's internal infrastructure. This information can be used to launch more targeted attacks, such as phishing, man-in-the-middle attacks, or other forms of network exploitation. Additionally, the resolver's cache can be probed to gather information about recent queries made by internal users, potentially exposing sensitive information.
```
