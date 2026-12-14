# Question B.3 – Service‑level DoS (1 point)

**Advantage (for the attacker)**

- **Higher impact per request** – A service‑level (application‑layer) DoS attack targets the specific functionality of a service (e.g., an HTTP POST that triggers a heavyweight database query, a DNS recursive query, or a TLS handshake).  Each malicious request forces the server to execute costly application logic, consuming CPU, memory, and I/O far beyond what a comparable network‑level packet would.  Consequently, the attacker can achieve a denial of service with a relatively low request rate, making the attack more efficient and harder to detect solely by bandwidth monitoring.

**Disadvantage (for the attacker)**

- **Requires detailed knowledge and precise crafting** – To exploit a service‑level vulnerability the attacker must understand the target’s protocol, API, or application logic and construct requests that trigger the expensive operation.  This preparation time, plus the need to keep the request format valid to avoid early rejection by input validation or Web Application Firewalls, makes the attack more complex and less “plug‑and‑play” than a raw network flood.

---

*Both points are expressed from the attacker’s perspective, as requested.*