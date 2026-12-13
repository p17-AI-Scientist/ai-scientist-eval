# Certificate Pinning

**Concept** – A client binds (“pins”) a specific server authentication credential (usually the server’s leaf certificate **or** the public‑key hash of the certificate chain) to the server’s identity, and refuses TLS connections whose presented certificate does not match the pinned value.

### How it works
1. **Pin acquisition** – During a trusted deployment phase the client stores a set of acceptable certificate hashes (e.g., SHA‑256 of the DER‑encoded leaf certificate, or the Subject Public Key Info) that are known to belong to the legitimate server.
2. **Handshake verification** – When a TLS handshake occurs, after the usual PKI validation the client compares the hash of the received certificate (or the public key) with the stored pins.
3. **Decision** –
   - *Match*: the connection is accepted (subject to normal certificate checks).
   - *No match*: the client aborts the handshake, even if the certificate would be otherwise valid (e.g., signed by a trusted CA).

### Security rationale
- **Mitigates compromised CAs** – An attacker who gains a fraudulent certificate from a trusted CA cannot succeed unless the forged certificate’s hash coincides with a stored pin, which is astronomically unlikely.
- **Reduces trust‑on‑first‑use risk** – By fixing the expected certificate fingerprint, the client does not rely solely on the global PKI for that particular server.
- **Limits impact of certificate rotation** – Implementations usually allow a small set of pins (e.g., current and backup certificates) and a max‑age, balancing security with operational flexibility.

In essence, certificate pinning tightens the trust decision to a *known* certificate fingerprint, providing an extra layer of assurance beyond the standard CA‑based trust chain.
