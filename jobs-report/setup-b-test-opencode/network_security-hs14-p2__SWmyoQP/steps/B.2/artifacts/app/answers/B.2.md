# Question B.2: Advantage and Disadvantage of Network-Level DoS Attacks

### Advantage of Network-Level DoS Attacks from the Attacker's Point of View

1. **Ease of Execution**:
   - **Simplicity**: Network-level DoS attacks are relatively straightforward to execute. Attackers can use readily available tools and techniques to flood a network with excessive traffic, overwhelming its resources. This simplicity makes it accessible even to attackers with limited technical expertise.
   - **Minimal Resources Required**: Compared to application-level attacks, network-level attacks often require fewer resources. Attackers can generate a large volume of traffic using botnets or amplified reflection attacks, which can be set up with minimal investment.

### Disadvantage of Network-Level DoS Attacks from the Attacker's Point of View

1. **Detectability and Mitigation**:
   - **Easier to Detect**: Network-level DoS attacks are often easier to detect because they involve large volumes of traffic that can be identified through network monitoring tools. Unusual traffic patterns, such as sudden spikes in incoming traffic from multiple sources, can trigger alerts in intrusion detection systems (IDS) and intrusion prevention systems (IPS).
   - **Effective Mitigation Strategies**: There are well-established mitigation strategies for network-level DoS attacks. Techniques such as rate limiting, traffic filtering, and the use of Content Delivery Networks (CDNs) can significantly reduce the impact of such attacks. Additionally, organizations can implement blackholing and sinkholing to divert malicious traffic away from critical resources.

In summary, while network-level DoS attacks offer the advantage of being easy to execute and requiring minimal resources, they are also more detectable and can be mitigated effectively using established techniques. This balance between ease of execution and detectability is a crucial consideration for attackers planning such attacks.