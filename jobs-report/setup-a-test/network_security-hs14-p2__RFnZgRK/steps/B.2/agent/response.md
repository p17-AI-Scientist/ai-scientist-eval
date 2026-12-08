

**Advantage: Low Resource Overhead and Amplification**
From the attacker's perspective, a primary advantage of network-level DoS attacks is their **efficiency and low barrier to entry**. Unlike application-layer attacks, which require deep knowledge of the target's specific software logic and often complex payload construction, network-level attacks exploit fundamental protocol behaviors at Layer 3 or 4 (e.g., TCP, UDP, ICMP).
*   **Amplification:** Attackers can leverage amplification and reflection techniques, where a small request from the attacker triggers a disproportionately large response from third-party servers directed at the target. This allows an attacker to generate massive volumetric impact using relatively low bandwidth and processing power on their own infrastructure.
*   **Simplicity:** The attack does not require interactive exploitation; it relies on "flooding" resources, making it scalable and automated.

**Disadvantage: High Visibility and Ease of Mitigation**
The most significant disadvantage for the attacker is that network-level attacks are **highly visible and easy to mitigate**.
*   **Detectability:** These attacks produce clear traffic signatures, such as abnormal packet rates, high packet-to-byte ratios, or specific protocol state anomalies (e.g., a high number of half-open TCP connections). These patterns are easily detected by standard Firewalls, Intrusion Detection Systems (IDS), and IPS devices.
*   **Mitigation Effectiveness:** Because the signatures are generic to the protocol rather than the application, mitigation techniques like rate-limiting, SYN cookies, and IP-based blackholing are straightforward to implement and generally effective.
*   **Blindness:** Furthermore, if the attacker relies on IP spoofing to hide their identity (common in network attacks), they suffer from "blindness." Since the source IP is falsified, the attacker cannot receive responses from the target, making it difficult to verify if the traffic is actually reaching the target or effectively consuming resources.