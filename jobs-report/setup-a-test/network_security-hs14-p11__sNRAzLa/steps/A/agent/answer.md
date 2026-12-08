# Question A: Cost-effectiveness of buying a new vulnerability vs. using well-known vulnerabilities to build a botnet

For the specific goal of **building a botnet**, it is generally much more cost-effective for a cyber criminal to use **well-known vulnerabilities** rather than buy the latest vulnerability information.

A botnet requires compromising a **large number of low-value hosts** cheaply and automatically. The attacker does not need a single high-value, stealthy compromise; they need scale. Well-known vulnerabilities—often called **N-day vulnerabilities**—are suitable because:

- Public exploits, proof-of-concept code, scanners, and exploit kits are often freely or cheaply available.
- The attacker can automate scanning and infection across the Internet at very low marginal cost per host.
- Many hosts, especially IoT devices, embedded systems, and legacy systems, remain unpatched for a long time.
- A known vulnerability may be less stealthy, but botnets can tolerate detection and re-infection because individual hosts are disposable.
- The expected cost per compromised host is low due to economies of scale.

Buying the latest vulnerability information—especially a **zero-day**—is usually expensive and risky:

- Vulnerability brokers and exploit developers charge high prices because such information is scarce and valuable for targeted attacks, espionage, or high-impact ransomware.
- Purchasing vulnerability information does not necessarily provide a reliable, weaponized exploit; the attacker may still need substantial development and testing.
- A new vulnerability may be patched or detected quickly, giving a short window of opportunity.
- The attacker may not know how many vulnerable hosts are reachable, so the fixed cost is high and the expected number of compromises is uncertain.
- Zero-days are better suited to **high-value targeted operations**, where a single successful compromise is worth much more than many low-value botnet hosts.

A simple cost model supports this: the attacker wants to minimize the expected cost per compromised host,

\[
\frac{\text{vulnerability cost} + \text{exploit development} + \text{delivery} + \text{operational cost}}{\text{expected number of compromised hosts}}.
\]

For a well-known vulnerability, the vulnerability cost is near zero and the expected number of vulnerable hosts can be very large, so the ratio is small. For a new vulnerability, the fixed cost is high and the infection window and vulnerable population are uncertain, so the ratio is usually much larger.

Therefore, for building a botnet, **well-known vulnerabilities are the more cost-effective choice**. Buying the latest vulnerability information is economically justified mainly when the attacker needs access to specific high-value targets or needs to evade defenses for a short, high-impact operation—not when the goal is mass compromise for a botnet.
