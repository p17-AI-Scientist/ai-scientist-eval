# TLS – Perfect Forward Secrecy (PFS)

**Principle**

Perfect Forward Secrecy is achieved in TLS when the *session key* used to protect a connection is derived from **ephemeral, random key‑exchange material** that is **not stored** after the handshake. Consequently, even if an adversary later obtains the server’s long‑term private key (e.g., the RSA/ECDSA signing key from the certificate), the previously established session keys cannot be recomputed, and past recordings of the encrypted traffic remain unreadable.

---

## 1. Ephemeral Diffie–Hellman (DHE / ECDHE) in the TLS Handshake

1. **Server authentication** – The server signs its ephemeral Diffie‑Hellman parameters with its long‑term private key `sk_S`. This binds the DH exchange to the server’s identity and prevents a man‑in‑the‑middle from injecting arbitrary parameters.

2. **Generation of fresh DH values** – For each handshake the server (and optionally the client) creates a fresh DH key pair:
   - Server: `(g, p, g^{b})` for classic DH or a random elliptic‑curve point `Q_S = b·G` for ECDHE.
   - Client: `(g^{a})` or `Q_C = a·G`.
   The exponents `a` and `b` are chosen uniformly at random for *every* connection.

3. **Derivation of the shared secret**
   ```
   K = (g^{a})^{b} = (g^{b})^{a}   (classic DH)
   K = a·Q_S = b·Q_C             (ECDHE)
   ```
   Both parties compute the same value `K` but an eavesdropper who sees only the public values cannot solve the discrete‑log problem to recover `a` or `b`.

4. **Key‑material expansion** – `K` is fed into the TLS PRF (Pseudo‑Random Function) together with the handshake transcript to derive the **master secret** and, subsequently, the symmetric traffic keys.

5. **Ephemeral key disposal** – After the handshake the temporary private DH exponents `a` and `b` are securely erased. No long‑term secret is ever stored that could be used to recompute `K`.

---

## 2. Why Compromise of the Long‑Term Private Key Does Not Break Past Sessions

* Let `sk_S` be the server’s long‑term signing key. An attacker who later obtains `sk_S` can verify the server’s signatures on *future* handshakes, but the signatures contain **only the signed DH parameters**, not the secret exponents `a` or `b`.
* The past session key depends on the **ephemeral DH secret `K`**, which is computationally independent of `sk_S` (assuming the hardness of the Diffie‑Hellman problem).
* Therefore, even with `sk_S` the attacker cannot recover `K` from the recorded handshake, and consequently cannot derive the master secret or the traffic keys.

---

## 3. Formal Statement

> A TLS handshake provides Perfect Forward Secrecy if for any two sessions `i` and `j` (with `i ≠ j`) the session keys `k_i` and `k_j` are computationally independent; i.e., knowledge of any long‑term secret `sk` (certificate private key) does **not** allow an efficient algorithm to compute `k_i` given the transcript of session `i`.
>
> In TLS this is achieved by employing an **ephemeral Diffie‑Hellman** key‑exchange (DHE or ECDHE) where the DH exponents are freshly generated per session and discarded afterwards.

---

## 4. Summary

* **PFS in TLS =** use of **ephemeral** key‑exchange (DHE/ECDHE) + authentication of the DH parameters with the server’s long‑term signing key.
* The **session key** is derived from a **one‑time shared secret** that cannot be reconstructed from the long‑term private key.
* Consequently, a compromise of the server’s private key does **not** expose past encrypted communications.

---

*References*: RFC 5246 (TLS 1.2) §7.4.3, RFC 8446 (TLS 1.3) §2.1.
