# TLS – Perfect Forward Secrecy (PFS)

**Principle** – *Use an *ephemeral* key‑exchange algorithm whose private component is generated **per‑connection** and discarded after the handshake.*

1. **Key‑exchange phase**
   - The client and server run a Diffie–Hellman‑like protocol (e.g. DHE, ECDHE).
   - Each party creates a fresh random private exponent \(a\) / \(b\) for *this* TLS session only.
   - The public values \(g^{a}\) and \(g^{b}\) are signed with the server’s long‑term certificate so that the peer can authenticate the peer’s identity.
2. **Derivation of the master secret**
   - Both sides compute the shared secret \(K = g^{ab}\) (or the elliptic‑curve analogue).  This value is never transmitted.
   - The master secret, and consequently all traffic‑encryption keys, are derived from \(K\) together with the transcript of the handshake (via the TLS PRF).
3. **Ephemeral nature**
   - After the handshake finishes the private exponents \(a\) and \(b\) are securely erased.
   - The only material that could enable decryption of past traffic is the *session‑specific* \(K\).  Because the long‑term server private key was **not** used to compute \(K\), compromising that long‑term key later does **not** reveal \(K\).
4. **Resulting security property**
   - An attacker who records the TLS traffic and later obtains the server’s private signing key cannot reconstruct the past shared secrets, because the necessary ephemeral private values are gone.
   - Thus the confidentiality of previously established sessions remains protected – this is *perfect forward secrecy*.

In summary, TLS achieves PFS by **pairing a standard certificate‑based authentication with an ephemeral Diffie‑Hellman key exchange**, ensuring that each session’s encryption keys are independent of long‑term keys and are discarded after use.
