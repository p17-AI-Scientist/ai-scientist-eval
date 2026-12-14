# Question B.3: Advantages and Disadvantages of Service‑Level DoS Attacks (Attacker Perspective)

## Definition
A *service‑level* DoS attack targets the logical layer of an application rather than the raw network.  Examples include:
- Exploiting expensive application‑logic (e.g., complex database queries, recursive processing) to consume CPU or memory.
- Sending specially crafted requests that trigger resource‑intensive operations (e.g., image‑processing, PDF rendering, search index look‑ups).
- Abuse of public APIs that have no adequate rate‑limiting.

The goal is to **exhaust the service’s internal resources** so that legitimate users cannot obtain a response.

---

## Advantage for the Attacker
### Higher stealth and lower traceability
1. **Application‑layer traffic blends with legitimate traffic** – The requests often use standard protocols (HTTP/HTTPS, RPC) and valid API calls.  From a network‑monitoring standpoint they appear indistinguishable from normal user traffic.
2. **Bypasses bulk‑traffic mitigations** – Traditional network‑level DDoS scrubbing services focus on anomalous traffic volume, packet size, or protocol flags.  Because the attack volume can be modest (a few hundred requests per second) yet still drain server resources, it can evade size‑based filters.
3. **Easier to hide behind legitimate clients** – An attacker can employ compromised browsers, mobile apps, or cloud instances that each send a few legitimate‑looking requests, making source attribution difficult.

*Result*: The attacker enjoys **greater stealth**, reducing the chance of early detection, black‑holing, or legal attribution.

---

## Disadvantage for the Attacker
### Need for deeper knowledge and higher development effort
1. **Application‑specific knowledge required** – The attacker must understand the target’s internal logic, data models, and which operations are costly.  This often involves reverse‑engineering APIs, reading documentation, or probing the service.
2. **Complex exploit development** – Crafting payloads that reliably trigger the expensive path (e.g., a specially‑formatted query that forces a full table scan) can be time‑consuming and error‑prone.
3. **Lower scalability** – Because the attack relies on the *quality* of each request rather than sheer volume, a small botnet may not be sufficient.  Scaling the attack may require a larger number of compromised hosts that each send sophisticated requests, increasing operational overhead.

*Result*: The attacker faces **higher effort, longer preparation time, and potentially greater exposure** while developing and deploying the attack.

---

## Summary
From the attacker’s viewpoint, a service‑level DoS attack offers the **advantage of stealth**—the traffic looks legitimate and can evade coarse network‑level defenses.  Conversely, it carries the **disadvantage of requiring substantial application‑specific expertise and engineering effort**, making it less trivial to launch and less easily scalable than pure network‑level floods.
