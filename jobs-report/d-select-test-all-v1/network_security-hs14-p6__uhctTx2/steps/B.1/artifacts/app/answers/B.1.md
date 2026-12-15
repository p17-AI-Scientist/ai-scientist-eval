# TLS System Improvements – Question B.1

**Certificate Pinning – Brief Explanation**

Certificate pinning is a technique used to strengthen the security of TLS (Transport Layer Security) connections by restricting which server certificates (or public keys) a client will accept for a given host. Instead of relying solely on the standard certificate‑validation chain – where a client trusts any certificate that chains to a root CA present in its trust store – the client “pins” a specific certificate (or its public‑key fingerprint, hash, or a set of trusted hashes) to the server identity.

### How it works
1. **Selection of a Pin:**
   - During a secure deployment the server’s leaf certificate (or its public‑key) is selected as the *pin*.
   - The client application is shipped with this pin embedded (hard‑coded, stored in a configuration file, or retrieved securely the first time and cached).
2. **Connection Attempt:**
   - The client initiates a TLS handshake with the server and receives the certificate chain presented by the server.
3. **Verification:**
   - The client performs the normal X.509 validation (signature chain, expiration dates, revocation checks, etc.).
   - **Additional check:** the client compares the leaf certificate (or its public‑key hash) against the pinned value.
   - The connection is accepted **only if** the pin matches; otherwise the handshake is aborted, even if the certificate would be otherwise trusted by the root‑CA store.

### Security Benefits
- **Mitigates CA‑Compromise:** An attacker who obtains a fraudulent certificate from a compromised or rogue CA cannot succeed unless the forged certificate matches the pin.
- **Prevents Man‑in‑the‑Middle (MitM) Attacks:** Even if a MitM presents a valid‑chain certificate, the pin comparison will fail.
- **Reduces Trust‑Anchor Surface:** The client’s trust is narrowed from an entire CA hierarchy to a single known certificate/public‑key.

### Limitations
- **Operational Risk:** Certificate renewal or re‑issuance requires updating the pin on all clients; otherwise legitimate connections break.
- **Key‑Rotation Complexity:** Pinning to a public‑key (rather than the leaf certificate) can alleviate renewal issues, but still requires coordination when the key changes.
- **Potential for Pin‑Sticking:** If a compromised pinned key is not rotated promptly, the pin itself becomes an attack vector.

In summary, certificate pinning augments the standard PKI trust model by fixing a specific certificate or public‑key for a server, thereby limiting the set of acceptable credentials and providing stronger protection against compromised certificate authorities and man‑in‑the‑middle attacks.
