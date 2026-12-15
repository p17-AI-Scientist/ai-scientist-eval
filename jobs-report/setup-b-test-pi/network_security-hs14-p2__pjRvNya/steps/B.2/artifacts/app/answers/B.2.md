# Question B.2: Advantage and Disadvantage of Network-Level DoS Attacks

## Advantage: Simplicity of Execution

From the attacker's point of view, a key advantage of network-level (Layer 3/Layer 4) DoS attacks is their **simplicity**. These attacks — such as TCP SYN floods, UDP floods, or ICMP floods — only require the attacker to generate and send large volumes of packets. There is no need to understand the target's application logic, protocol state machines, or content structure. An attacker with minimal technical skill or a basic script can launch a functional network-level DoS attack. This low barrier to entry makes network-level attacks accessible and widely usable.

## Disadvantage: High Resource/Bandwidth Cost

A significant disadvantage of network-level DoS attacks from the attacker's perspective is that they typically **require substantial bandwidth and computing resources**. To overwhelm a target's network capacity, the attacker must generate traffic volume comparable to or exceeding the target's bandwidth — for example, a 1 Gbps target requires the attacker to sustain a multi-gigabit flood. This often necessitates a large botnet or expensive dedicated infrastructure, which is costly, difficult to acquire, and increases the risk of detection and attribution. In contrast, application-layer attacks can achieve similar disruption with far less bandwidth, making the network-level approach resource-intensive and economically unfeasible against well-provisioned targets.
