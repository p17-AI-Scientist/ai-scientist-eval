# Question B.1 — Why Open Recursive Queries from the Internet Are a Security Problem

Allowing recursive DNS queries from arbitrary Internet sources turns the enterprise's DNS resolver into an **open recursive resolver**, which introduces several serious security concerns. Below are two primary reasons.

---

## 1. DNS Amplification and Reflection Attacks

### Mechanism

An open recursive resolver can be abused by attackers as an **amplification node** in distributed denial-of-service (DDoS) attacks. The attacker sends DNS queries to the resolver with a **spoofed source IP address** (the victim's address) — typically requesting records that produce large responses, such as DNSSEC-enabled responses (RRSIG records) or ANY queries. The resolver then replies to the spoofed source address with a response that can be significantly larger (often 10–50×) than the query.

### Why This Is a Problem

- **Enterprise liability and reputation**: The attacker's traffic is attributed to the enterprise's IP address range. The enterprise becomes an unwitting amplifier, and investigators tracing the attack will point to the enterprise's infrastructure.
- **Bandwidth exhaustion**: Large volumes of amplified traffic can saturate the enterprise's outbound network links, degrading or disrupting all other services.
- **Legal consequences**: The enterprise may receive complaints from affected third parties, become blocked by upstream providers, or face regulatory scrutiny for participating in attacks originating from its infrastructure.
- **Abuse of resources**: Even absent spoofed source IPs, an open resolver invites unrestricted query volume, consuming CPU, memory, and bandwidth that should be reserved for legitimate internal users.

### Relevant Mitigations (RFC 7919 / IETF Best Current Practice)

Open resolvers should restrict recursion to **authorized clients only** (e.g., via RFC 1918 private address ranges or explicit allowlists), use response rate limiting (RRL), and disable or heavily constrain ANY queries and DNSSEC features when appropriate.

---

## 2. Cache Poisoning (DNS Spoofing) Attacks

### Mechanism

DNS is traditionally stateless and connectionless, operating over UDP. When a resolver performs recursion, it sends queries and waits for responses without a built-in mechanism to verify which response corresponds to which query beyond a 16-bit transaction ID and, optionally, source port. An attacker on the network path (or a malicious actor who can inject packets) can flood the resolver with **forged responses** containing bogus resource records before the legitimate answer arrives.

An open recursive resolver is a far more attractive and feasible target because:

- It generates many more concurrent lookups (increasing the probability that a forged response matches a pending query's transaction ID).
- It processes queries from many sources, providing a larger pool of transaction IDs to guess.
- The attacker has more opportunities to observe and correlate query patterns.

### Why This Is a Problem

- **Redirected traffic**: Successful cache poisoning causes legitimate DNS lookups to return malicious IP addresses, silently redirecting enterprise users to attacker-controlled sites for phishing, malware distribution, or credential theft.
- **Man-in-the-middle**: If poisoned records point to attacker infrastructure, the attacker can intercept and modify communications (e.g., HTTPS sessions where HSTS has not yet taken effect).
- **Persistence**: Poisoned entries remain cached until the TTL expires, meaning all subsequent queries are silently poisoned without further attack effort.
- **Internal resource compromise**: Poisoning can also affect internal zone names, redirecting traffic to internal services through attacker proxies.

### Why Restricting Recursion Helps

Limiting recursion to authorized internal clients dramatically reduces the number of in-flight queries, shrinking the window of vulnerability. Furthermore, internal networks are typically more controlled and trusted, making it harder for attackers to intercept and inject forged responses.

---

## Summary

| Risk | Impact | Root Cause |
|------|--------|------------|
| Amplification/DDoS abuse | Enterprise becomes an attack weapon; bandwidth exhaustion; legal & reputational damage | Open resolver accepts queries from any Internet source |
| Cache poisoning | Users redirected to malicious sites; data interception; service compromise | Unauthenticated, easily spoofed DNS responses reach a high-volume resolver |

Both attacks stem from the same root misconfiguration — exposing a recursive resolver to the untrusted Internet — and the standard mitigation is to allow recursive queries only from authorized clients.
