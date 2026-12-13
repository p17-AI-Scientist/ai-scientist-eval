# Answer B.3 – Attacker‑Perspective on Service‑Level DoS (1 point)

## Advantage (for the attacker)
**Targeted resource exhaustion without high bandwidth**
- **Explanation:**  Service‑level DoS attacks (e.g., application‑layer HTTP GET/POST floods, database query storms, XML‑RPC attacks) aim at the **specific services** that the victim offers rather than saturating the raw network link.  By crafting legitimate‑looking requests that trigger expensive backend processing (CPU‑intensive queries, large object retrievals, or complex business‑logic), the attacker can cause the service to stall while sending **relatively modest traffic volumes**.  This reduces the need for massive bandwidth or large botnets; a small number of compromised hosts can be sufficient if the service is not hardened.  Consequently, the attacker can achieve denial of service at a lower network‑level footprint, making the attack harder to detect by simple traffic‑volume monitoring.

---

## Disadvantage (for the attacker)
**Higher complexity and dependence on service specifics**
- **Explanation:**  To be effective, a service‑level attack must understand the target’s **application protocol, request format, and internal bottlenecks**.  This often requires reconnaissance, custom payload development, and continuous adaptation as the service is patched or rate‑limited.  The attacker also faces **defensive mechanisms** such as CAPTCHAs, authentication requirements, request throttling, and Web Application Firewalls (WAFs).  Implementing the necessary logic (e.g., maintaining session state, solving challenges) adds development overhead and may limit the attack’s scalability compared to blunt network‑level floods.

---

## Summary
- **Advantage:** Service‑level DoS can cripple a target with far less bandwidth by exhausting application resources through crafted legitimate‑looking requests.
- **Disadvantage:** It demands deeper knowledge of the target’s application, more sophisticated tooling, and must evade higher‑level defenses, increasing the attacker’s workload and reducing the ease of launch.