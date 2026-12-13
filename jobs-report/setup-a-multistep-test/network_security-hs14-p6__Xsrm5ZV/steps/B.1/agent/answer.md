**/app/answers/B.1.md**

```markdown
## Certificate Pinning

Certificate pinning is a client‑side security technique that restricts which public keys or certificates a client will accept for a particular service (identified by hostname and port). Instead of trusting *any* certificate that is valid according to the X.509 chain‑of‑trust up to a root CA, the client **pins** a specific certificate (or its public‑key hash, SPKI hash, subject name, etc.) that is known to belong to the legitimate server. The client then verifies that the certificate presented during the TLS handshake matches the pinned value; if it does not, the connection is aborted.

### How it works

1. **Pin definition**  
   - The application (or the operating system) stores a *pin* – typically a cryptographic hash of the server’s public key (`SHA‑256(SPKI)`) or the full DER‑encoded leaf certificate.  
   - The pin may be hard‑coded in the app binary, delivered via a secure update mechanism, or obtained out‑of‑band (e.g., by an administrator).

2. **TLS handshake**  
   - The server presents its certificate chain. The client first validates the chain in the usual way (signature checks, expiration, revocation, etc.).  
   - After successful chain validation, the client extracts the public key (or whole certificate) from the leaf certificate and computes the same hash that was pinned.

3. **Pin verification**  
   - If the computed hash **exactly matches** one of the stored pins, the connection proceeds.  
   - If no match is found, the client treats the connection as untrusted and aborts, regardless of the chain’s validity.

### Security rationale

- **Mitigation of CA compromise** – An attacker who obtains a fraudulent certificate from any trusted CA could normally impersonate the server. Pinning limits trust to a specific key, so even a valid CA‑signed certificate will be rejected unless it contains the pinned key.
- **Protection against rogue intermediaries** – Man‑in‑the‑middle attacks that rely on forged certificates (e.g., via compromised CAs, mis‑issued certificates, or compromised private keys) are thwarted because the attacker cannot reproduce the exact pinned value.
- **Binding to a known key** – The pin essentially creates a *static* trust anchor that is tighter than the dynamic trust anchors supplied by the PKI.

### Practical considerations

| Issue | Explanation |
|-------|--------------|
| **Key rotation** | Because pins are static, a server key change must be coordinated with the client (e.g., by shipping a new app version or using multiple pins to allow a transition period). |
| **Pinning scope** | Pins can be applied per‑host, per‑sub‑domain, or globally; finer granularity reduces collateral damage when a pin becomes stale. |
| **Backup pins** | Best practice (as in HPKP) is to store at least two pins: the current key and a backup key, to survive key loss without breaking service. |
| **Revocation** | Pinning bypasses traditional CA revocation mechanisms; if a pinned key is compromised, the only remedy is to update the pins on all clients. |

### Summary

Certificate pinning tightens the trust model of TLS by anchoring the client’s trust to a **specific known public key or certificate**, rather than to any certificate signed by any trusted CA. This dramatically reduces the attack surface presented by compromised or malicious CAs, at the cost of increased operational complexity for key management and deployment.
