# Question C – Onion Routing and Pseudonymity (2 points)

**Possible de‑anonymisation strategy for Eve**

Eve controls the compromised web site `www.bob.example.com`.  She can therefore serve arbitrary content to the client that reaches the server over the Tor circuit.  One effective way to link the pseudonym *Anne* to Alice’s real IP address is to mount a **traffic‑correlation (confirmation) attack** that exploits a client‑side active probe:

1. **Inject a unique, active web resource** – When Alice loads the login page, Eve injects a small JavaScript snippet (or an `<iframe>`) that requests a resource from a server that Eve also controls **outside** the Tor network (e.g., `https://attacker.example.net/trace`).
2. **Force a direct connection** – The script uses a Web‑RTC STUN request or an `XMLHttpRequest` to an address that is *not* a `.onion` URL.  Modern browsers will try to resolve the address using the native network stack, thereby bypassing Tor.
3. **Capture the true source IP** – The attacker‑controlled server receives the request directly from Alice’s machine and logs the source IP address (and possibly other identifying headers such as the `User‑Agent`).
4. **Correlate with the pseudonym** – The request to `www.bob.example.com` that carries the authentication token “Anne” is observed by Eve on the compromised site at a precise timestamp.  By matching the timestamp (and optional packet‑size pattern) of the direct request with the login request that arrived over Tor, Eve can **confirm that the same client performed both actions**.
5. **Link to real identity** – Once the true IP address is known, Eve can perform standard deanonymisation techniques (e.g., IP‑based geolocation, ISP subpoena, or exploiting other services the user employs) to recover Alice’s real identity.

---

### Why this works despite Tor and TLS
- **Tor** only protects the *network‑level* path; it does not prevent the application (the browser) from making additional connections that bypass the Tor proxy.
- **TLS** encrypts the traffic between Alice and `www.bob.example.com`, but it does not stop Eve from delivering malicious JavaScript within the encrypted payload, because Eve sees the plaintext at the server side before it is encrypted for transmission.
- The **correlation** step relies on timing and size similarity, which are observable by Eve on the server side (for the TLS‑protected request) and on her external server (for the direct request).  Even coarse timing (e.g., ± a few hundred milliseconds) is sufficient for a 2‑point exam answer.

---

### Alternative but related strategies (briefly)
- **End‑to‑end timing correlation** without client‑side code, by jointly monitoring the Tor entry guard and the compromised exit node.
- **Fingerprinting the TLS client hello** (e.g., JA3 fingerprint) and matching it against known clients outside Tor, though this requires the client to make a non‑Tor connection.

The JavaScript‑induced direct connection attack is the most straightforward for Eve because it requires only control of the web site and an auxiliary server.

---

*Thus, by forcing Alice’s browser to open a non‑Tor connection and correlating the observed timestamps, Eve can link the pseudonym “Anne” back to Alice’s real IP address and ultimately to her identity.*