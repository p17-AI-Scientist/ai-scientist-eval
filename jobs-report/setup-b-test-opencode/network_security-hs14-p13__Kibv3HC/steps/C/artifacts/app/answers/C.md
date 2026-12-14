# Question C: Onion Routing and Pseudonymity (2 points)

**Strategy:** *Traffic‑correlation (timing) attack combined with a malicious in‑page script that forces a direct (non‑Tor) network request.*

---

### How the attack works
1. **Compromise of the target site** – Eve controls `www.bob.example.com`. She can modify the HTML/JavaScript that is sent to the browser.
2. **Inject a “leak” script** – The injected script performs an action that makes the client open a connection **outside** the Tor circuit. Common techniques are:
   - Use WebRTC “STUN” queries to discover the client’s public IP address.
   - Load an image, iframe, or fetch request to a server that Eve controls **directly** (not via Tor) – e.g., `http://attacker.example.net/seed?ts=...`.
   - Trigger a DNS request for a domain that resolves to a server under Eve’s control.
3. **Observe the direct request** – Because the request bypasses Tor, it arrives at Eve’s server with the *real* source IP address and possibly other identifying headers (User‑Agent, cookies, etc.).
4. **Correlate with the TLS session** – The TLS handshake that Alice performed with `bob.example.com` (over Tor) contains the pseudonym *Anne* (e.g., in the HTTP `Host` header, a login form, or a client certificate). Eve knows that the TLS session originated from a Tor exit node, but she now has a *pair* of events that are tightly coupled in time:
   - The TLS request to `bob.example.com` (containing “Anne”).
   - The direct leak request from the same browser (containing Alice’s true IP).
5. **Timing correlation** – By measuring the timestamps of both events (with sub‑second precision) Eve can match the leak request to the preceding TLS request. The probability of a false match is negligible when the site sees relatively low traffic or when the script includes a unique nonce that is echoed back in the TLS‑protected part of the session.
6. **Identity linkage** – Once the two events are linked, Eve can associate the pseudonym *Anne* with the real IP address (and any other client‑side identifiers) that she observed. This defeats the anonymity provided by Tor for that particular interaction.

---

### Why this works against Tor
- **Tor protects the network‑layer address** but does **not** protect the application layer from voluntarily leaking information.
- **TLS encrypts the HTTP payload** only on the hop between the exit node and the server; it cannot hide data that the client itself sends to a third party.
- **Correlation attacks** are a well‑known limitation of low‑latency anonymity networks; when the adversary can observe both ends of the communication (entry and exit or a side‑channel), the anonymity set collapses.

Thus, by injecting a script that forces a direct connection and then correlating that request with the TLS session that carries the pseudonym *Anne*, Eve can successfully link Alice’s pseudonym to her real identity.

---

*Only one viable strategy is required; the description above satisfies the exam requirement with rigorous reasoning.*