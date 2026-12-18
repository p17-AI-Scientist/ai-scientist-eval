# Answer B.3 – Service‑level DoS (1 point)

**Question:** *Give one advantage and one disadvantage of service‑level DoS attacks from the point of view of the attacker.*

---

### Advantage for the attacker

**Targeted impact on critical business functions**

- **Reasoning:**  A service‑level DoS attack (sometimes called an *application‑layer* or *service‑level* DoS) focuses on exhausting a specific service feature—e.g., the login endpoint, a database query, or a payment API—rather than flooding the network as a whole.  By attacking the precise function that generates revenue or enables essential user interaction, the attacker can cause disproportionate business loss while using relatively little traffic.
- **Exam‑style justification:**  Because the service logic often requires expensive operations (cryptographic verification, database look‑ups, external API calls), a modest number of crafted requests can saturate the backend resources.  The attacker therefore achieves a high *damage‑to‑effort* ratio: fewer packets, lower bandwidth, yet the victim may suffer severe revenue loss, reputational damage, or SLA penalties.

### Disadvantage for the attacker

**Higher complexity and need for protocol/application knowledge**

- **Reasoning:**  To succeed, the attacker must understand the internals of the target service—its API contract, authentication mechanisms, request formats, and resource‑intensive code paths.  This often requires reconnaissance, reverse engineering, or insider information.
- **Exam‑style justification:**  The preparatory work (e.g., building valid HTTP requests, crafting payloads that trigger expensive database queries) consumes time and expertise.  Moreover, any change in the service (patches, rate limiting, CAPTCHAs) can render the attack ineffective, forcing the attacker to constantly adapt.  This complexity raises the operational cost and reduces the anonymity of the attacker compared with blunt network‑level flooding.

---

**Summary:**
- *Advantage:* Service‑level DoS attacks can inflict large business impact with relatively low traffic by abusing expensive application logic.
- *Disadvantage:* They require detailed knowledge of the target’s protocol and application, increasing the attacker’s effort, complexity, and exposure to detection.
