# TLS – Perfect Forward Secrecy (PFS)

**Principle**

Perfect forward secrecy (PFS) guarantees that the compromise of a long‑term private key (e.g., the server’s RSA/ECDSA signing key) does **not** enable an attacker to decrypt past TLS sessions that used that key.  The core idea is that the *session key* used to protect application data is derived from an **ephemeral** key exchange that is fresh for each handshake and is not stored after the connection ends.

---

### 1. Ephemeral Key‑Exchange

TLS achieves PFS by employing a key‑exchange algorithm that generates a **temporary (ephemeral) key pair** for every handshake:

- **DHE** – Diffie‑Hellman Ephemeral (finite‑field DH)
- **ECDHE** – Elliptic‑Curve Diffie‑Hellman Ephemeral

The server (and optionally the client) creates a fresh private exponent \(a\) (or \(k\) for EC) and the corresponding public value \(g^a\) (or \(k\cdot G\)). These public values are signed with the long‑term certificate key so that the peer can authenticate the party, but the private exponent is never transmitted and is discarded after the handshake.

### 2. Derivation of the Master Secret

Both parties compute the **shared secret**:

\[ \text{pre‑master} = g^{ab} \quad \text{or} \quad \text{pre‑master} = (k_B\!\cdot G)^{k_A} \]

where \(b\) (or \(k_B\)) is the peer’s ephemeral private value.  The pre‑master secret is fed into the TLS PRF (pseudo‑random function) together with the two random nonces exchanged in the `ClientHello`/`ServerHello`.  The PRF outputs the **master secret**, from which the symmetric traffic keys are derived.

Because the pre‑master secret depends on the *ephemeral* private values, an adversary who later obtains the server’s long‑term signing key cannot reconstruct the shared secret; the missing component is the private exponent that was never stored.

### 3. Confidentiality of Past Sessions

If the long‑term private key is compromised at time \(t\), the attacker can:

1. Verify signatures on past handshakes (since the public key is public).
2. **But** cannot compute the shared secret for any past session because the required ephemeral private exponent \(a\) (or \(k\)) was destroyed after the handshake.

Consequently, recorded ciphertexts from prior connections remain indecipherable – this is the essence of *perfect forward secrecy*.

---

### 4. Practical TLS Versions

- TLS 1.2 and TLS 1.3 enable PFS by default when the cipher suite includes `DHE` or `ECDHE` (TLS 1.2) or when using any TLS 1.3 cipher suite, which always performs an (EC)DH key exchange.
- RSA key‑exchange cipher suites (e.g., `TLS_RSA_WITH_AES_...`) **do not** provide PFS because the premaster secret is encrypted directly with the server’s long‑term RSA key.

---

### 5. Summary

PFS in TLS is achieved by:
1. Performing an **ephemeral Diffie‑Hellman** key exchange for every session.
2. Signing the exchanged DH parameters with the long‑term certificate key to authenticate the parties.
3. Discarding the ephemeral private values after the handshake, so that knowledge of the long‑term private key does not enable reconstruction of past session keys.

With these steps, past encrypted traffic stays confidential even if long‑term keys are later exposed.
