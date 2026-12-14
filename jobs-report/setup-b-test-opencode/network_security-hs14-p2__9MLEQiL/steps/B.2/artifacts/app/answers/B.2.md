# Question B.2: Advantage and Disadvantage of Network-Level DoS Attacks

## Solution

### Advantage: **Low cost and minimal effort from the attacker**

Network-level DoS attacks (e.g., SYN flood, UDP flood, ICMP flood) are **simple to execute and inexpensive** for the attacker. They require minimal infrastructure — a single compromised machine or even the attacker's own system can often generate enough traffic to overwhelm many target networks, especially smaller or mid-sized services. The attacker only needs to generate packets; the target must process each one (allocate resources, maintain state, respond), making the **cost asymmetry** heavily favor the attacker. This simplicity also makes these attacks easy to launch with readily available tools (e.g., LOIC, hping3).

### Disadvantage: **Easy to trace and susceptible to countermeasures**

Network-level DoS attacks are **relatively easy to detect and mitigate**. Because they rely on sending traffic from identifiable (or spoofable but still traceable) network addresses, the attacker's source IP — even if spoofed — can lead investigators through upstream providers to the real origin. Additionally, network-level attacks trigger well-established defenses such as **rate limiting, blackhole routing, ingress filtering (BCP38/BCP84), SYN cookies, and Anycast-based scrubbing**. Modern ISPs and CDNs can absorb or filter volumetric attacks effectively, reducing the attack's impact and increasing the risk of the attacker being identified and held legally accountable.
