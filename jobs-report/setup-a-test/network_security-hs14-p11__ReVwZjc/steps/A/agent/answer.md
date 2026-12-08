# Question A: Cost-effectiveness of vulnerability choice for building a botnet

For a cyber criminal seeking to build a **botnet**, it is generally more cost-effective to use **well-known vulnerabilities** rather than to buy the latest vulnerability information.

1. **Zero-day information is expensive and scarce.**  
   New vulnerability information—especially a reliable, remotely exploitable zero-day with a working exploit—commands a high price because it is rare, has a limited useful lifetime, and is valuable to many actors. The criminal must also pay for exploit development, testing, and operational integration, and the exploit may be patched or detected soon after use.

2. **Known vulnerabilities are cheap or free and highly automatable.**  
   Public vulnerabilities and exploits (N-days) are available at little or no cost. Exploit kits, scanning tools, and botnet builders can automate mass exploitation. Because many systems remain unpatched—especially IoT devices, legacy systems, and poorly managed servers—the attacker can infect a large number of hosts at low marginal cost per host.

3. **Botnets are commodity infrastructure.**  
   A botnet does not usually require compromising one specific high-value target. It requires **scale**: many low-value hosts that can send spam, launch DDoS attacks, mine cryptocurrency, or proxy traffic. For this purpose, widely known vulnerabilities with large vulnerable populations are sufficient and economically rational.

4. **The expected value of a zero-day is lower for commodity crime.**  
   A zero-day is better suited to targeted, high-value operations where stealth and access to a specific system matter. Using it to build a broad botnet exposes it to detection and patching, reducing its value. In contrast, known vulnerabilities can be used repeatedly against unpatched populations.

**Caveat:** If the goal is a stealthy, targeted compromise of a high-value network, buying a latest vulnerability may be justified. But for the typical goal of building a botnet for commodity criminal activity, well-known vulnerabilities are more cost-effective because they are cheap, scalable, and exploit a large pool of unpatched hosts.
