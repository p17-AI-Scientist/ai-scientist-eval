# Service‑Level (Application‑Layer) DoS – Attacker Perspective (1 point)

**Question**: *Give one advantage and one disadvantage of service‑level DoS attacks from the point of view of the attacker.*

---

## Advantage – High Precision with Low Bandwidth Requirements
1. **Targeted resource consumption** – Service‑level attacks (e.g., HTTP GET/POST floods, Slowloris, SQL‑query floods, XPath‑injection attacks) focus on exhausting *specific* application resources such as worker threads, database connections, or memory buffers.
2. **Low network bandwidth needed** – Because the attack exploits expensive server‑side processing per request, the attacker can achieve denial of service with far fewer packets than a raw network‑level flood.  A few hundred carefully crafted HTTP requests can occupy an entire thread pool, making the attack inexpensive to launch from modest infrastructure.
3. **Easy to blend with legitimate traffic** – Application‑layer requests often look indistinguishable from normal client traffic (valid HTTP headers, normal URLs).  This makes detection by simple volumetric filtering difficult; the attacker can hide behind the expected request pattern, increasing stealth.

These factors give the attacker a **high impact‑to‑cost ratio** and the ability to affect services that have already mitigated bandwidth‑level attacks.

---

## Disadvantage – Higher Implementation Complexity and Counter‑measures
1. **Need for protocol‑level knowledge** – To craft an effective service‑level attack the attacker must understand the target’s application logic, API endpoints, authentication mechanisms, and resource‑allocation patterns.  This often requires reconnaissance, reverse‑engineering, or prior exploitation, raising the skill barrier.
2. **Application‑level defenses** – Modern services employ rate limiting, CAPTCHA challenges, request validation, connection throttling, and behavior‑based anomaly detection.  These controls can block or mitigate malformed or overly frequent requests, forcing the attacker to invest in evasion techniques (e.g., rotating IPs, tampering with request headers), which increases operational cost and risk of detection.
3. **Potential for limited impact** – If the service is horizontally scaled (multiple stateless front‑ends behind a load balancer) or employs caching, a single‑connection or low‑volume application‑layer attack may not saturate the overall capacity, requiring the attacker to generate a larger number of concurrent sessions, thereby diminishing the bandwidth advantage.

Thus, **the main disadvantage is the greater technical sophistication and the likelihood of encountering robust application‑layer mitigations**, which can raise the effort, cost, and exposure for the attacker.

---

*The answer supplies a single clear advantage (high precision, low bandwidth, stealth) and a single clear disadvantage (higher complexity and defensive counter‑measures), each justified with logical reasoning suitable for an exam.*