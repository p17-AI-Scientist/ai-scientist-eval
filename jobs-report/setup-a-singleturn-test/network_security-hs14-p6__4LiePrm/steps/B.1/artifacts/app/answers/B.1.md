# B.1 – Certificate Pinning  

Certificate pinning is a defensive technique that binds (or “pins”) a client’s trust to a specific server certificate or to a specific set of public keys, rather than to any certificate that is merely signed by a trusted Certificate Authority (CA) present in the client’s root store.  

### Core Idea  

1. **Trust Reduction** – In the standard PKI model the client trusts *any* certificate that chains to a root CA it trusts.  If an attacker compromises a CA, obtains a fraudulent certificate, or the CA mistakenly issues one, the client will accept the attacker’s certificate and the TLS connection can be hijacked.  

2. **Pinning Mechanism** – The client stores (pins) a *hash* of the expected server certificate, the server’s public key, or a set of acceptable public‑key hashes.  During the TLS handshake the client examines the server’s presented certificate chain:  
   * It verifies the normal X.509 validation (signature, expiration, revocation, etc.).  
   * It then computes the hash of the relevant certificate/key and checks that it matches one of the pinned values.  
   * If the hash does not match, the handshake is aborted, even if the certificate is otherwise valid.  

3. **Result** – The attacker must now present the exact same certificate (or a certificate containing the same public key) that the client has pinned.  Because the attacker cannot forge a certificate signed by a trusted CA *and* matching the pinned hash without possessing the private key of the pinned certificate, the attack surface is dramatically reduced.

### Why It Improves Security  

- **Mitigates CA Compromise** – Even if a CA is compromised and issues a malicious certificate for the target domain, the client will reject it because the hash does not match the pinned value.  
- **Defends Against Mis‑issuance** – Accidental or malicious issuance of a fraudulent certificate by a legitimate CA is also blocked.  
- **Reduces Trust‑Chain Length** – The client’s trust decision no longer depends on the entire chain of trust; it relies on a single known good value.  

### Practical Variants  

| Pinning Target | What Is Pinned | Typical Use |
|----------------|----------------|-------------|
| **Certificate Pinning** | Full X.509 certificate (including serial number, validity period) | Simple but fragile – any legitimate certificate renewal breaks the pin. |
| **Public‑Key Pinning** | Subject Public Key Info (SPKI) hash (SHA‑256) | More robust: can tolerate certificate re‑issuance as long as the key stays the same. |
| **CA Pinning** | Hash of a trusted intermediate or root CA | Allows rotating leaf certificates while restricting which CAs may be used. |

### Limitations & Deployment Considerations  

1. **Certificate Renewal** – If the server changes its certificate or rotates keys without updating the pinned value on all clients, legitimate connections are unintentionally rejected (a “pin‑break”).  
2. **Operational Overhead** – Maintaining pins requires a secure distribution channel (e.g., app bundle, configuration management) and a process for safely updating them.  
3. **Scope** – Pinning is most practical for high‑value services (e.g., banking apps, corporate APIs) where the client base can be updated in a controlled manner.  
4. **Fallback Strategies** – Some implementations allow a “backup” pin (e.g., a secondary key) to enable key rotation without immediate client updates.

### Formal Reasoning  

Let *C* be the set of certificates accepted by a conventional PKI validation algorithm and let *P* be the set of certificates whose public‑key hash equals a pinned value *h*. The effective acceptance set under pinning is  

\[
A = C \cap P.
\]

If an attacker obtains a forged certificate *c\_f* such that *c\_f* ∈ *C* (because a compromised CA signed it), then *c\_f* ∉ *P* unless the attacker also knows the private key corresponding to *h*. Hence

\[
c_f \notin A,
\]

and the handshake fails. This reduction in the acceptance set directly translates to a lower probability of a successful man‑in‑the‑middle or impersonation attack, satisfying the security goal of *binding* the client to a known authentic key.  

---  

**In summary**, certificate pinning strengthens TLS by fixing the client’s trust to a specific server certificate or public key, thereby neutralising attacks that exploit compromised or malicious CAs and ensuring that only the legitimately‑possessed private key can complete a successful handshake.
