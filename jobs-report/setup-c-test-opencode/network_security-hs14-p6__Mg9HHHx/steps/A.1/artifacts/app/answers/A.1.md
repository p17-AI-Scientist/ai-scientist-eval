# TLS – Perfect Forward Secrecy (PFS)

**Principle**

Perfect forward secrecy (PFS) guarantees that the compromise of long‑term private keys (e.g., the server’s RSA/ECDSA certificate key) does **not** allow an adversary to decrypt past TLS sessions.  The core idea is that the *session key* used to protect each connection is derived from **ephemeral** key‑exchange material that is generated **fresh for every handshake** and discarded afterwards.

### How TLS achieves PFS
1. **Ephemeral key‑exchange algorithms** – The TLS handshake employs a Diffie‑Hellman (DH) or Elliptic‑Curve Diffie‑Hellman (ECDH) key exchange in *ephemeral* mode, denoted DHE or ECDHE.  The server (and optionally the client) generates a fresh DH/ECDH key pair for the handshake.
2. **Public‑key authentication of the ephemeral parameters** – The server signs its DH/ECDH public parameters with its long‑term certificate key.  This binds the ephemeral values to the authenticated identity and prevents man‑in‑the‑middle attacks.
3. **Derivation of the master secret** – Both parties compute the shared DH/ECDH secret `Z = g^{ab}` (or its elliptic‑curve equivalent).  `Z` is mixed with the transcript of the handshake via the TLS PRF/KDF to produce the *pre‑master secret*, which is then expanded to the *master secret* and finally to the symmetric traffic keys.
4. **Ephemeral keys are discarded** – After the handshake, the DH/ECDH private exponent `a` (or `b`) is erased.  Consequently, even if the server’s long‑term private key is later exposed, an attacker cannot reconstruct `Z` because the ephemeral private exponent is unavailable.

### Resulting security property
* For any recorded TLS session, the only secret that can decrypt its traffic is the *ephemeral* DH/ECDH shared secret, which is never stored long‑term.
* Compromise of the server’s certificate key reveals only the ability to **impersonate the server in future handshakes**, not to retroactively decrypt previously recorded sessions.

Hence, by using **ephemeral Diffie‑Hellman key exchange (DHE/ECDHE)** together with proper signing of the handshake, TLS provides perfect forward secrecy.
