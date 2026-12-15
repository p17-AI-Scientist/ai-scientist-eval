# Denial of Service – Question B.3

**Question:** *Give one advantage and one disadvantage of service‑level DoS attacks from the point of view of the attacker.*

---

## Advantage for the Attacker
### Precise impact with low bandwidth requirements
- **Targeted resource exhaustion** – Service‑level attacks (e.g., HTTP‑GET flood, SQL‑injection‑induced heavy queries, XML‑entity expansion, or application‑layer authentication brute‑force) abuse the *logic* of a specific service.  By crafting a request that forces the server to perform expensive computation, database access, or memory allocation, the attacker can **consume a large amount of the victim’s internal resources while sending only a modest amount of network traffic**.
- **High efficiency** – Because the victim’s own CPU, RAM, or database engine does the heavy lifting, the attacker does **not need gigabits of outbound bandwidth**.  A few hundred well‑crafted requests per second can be sufficient to saturate the service, making the attack feasible even from a single compromised host.
- **Stealthiness** – The traffic often resembles legitimate client traffic (valid HTTP methods, correct protocol framing), which can evade simple volumetric‑filtering devices.  The attacker can blend the malicious requests among normal traffic, reducing the chance of early detection.

## Disadvantage for the Attacker
### Need for detailed knowledge of the target service
- **Application‑specific prerequisite** – To mount an effective service‑level DoS the attacker must understand **exactly how the victim’s application processes requests** (e.g., URL routing, query parameters, resource‑intensive code paths).  This typically requires reconnaissance, reverse‑engineering, or insider information, which is **time‑consuming and may expose the attacker to detection**.
- **Limited scalability** – Unlike pure network‑level floods that can be amplified by a botnet, service‑level attacks are constrained by the **complexity of the request** and often cannot be trivially parallelised across many bots without risking duplicate or malformed payloads.  Scaling the attack to affect a high‑capacity service may therefore demand a **large, well‑co‑ordinated botnet that can each generate correctly formed, resource‑heavy requests**.
- **Higher chance of counter‑measures** – Because the attack exploits a specific code path, defenders can often **patch the vulnerable functionality, add request throttling, CAPTCHA, or rate‑limiting**.  Once the specific vector is identified, the attacker’s tool becomes ineffective, reducing the longevity of the attack.

---

### Summary
- **Advantage:** Service‑level DoS attacks achieve *high impact with low outbound bandwidth* by forcing the victim’s own application to exhaust its internal resources, and they can be relatively stealthy as the traffic appears legitimate.
- **Disadvantage:** They require *detailed knowledge of the target’s application* and careful crafting of requests, making the attack harder to prepare, less easily scalable, and more vulnerable to targeted mitigation after discovery.
