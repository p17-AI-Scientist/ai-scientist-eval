# TLS – Perfect Forward Secrecy (PFS)

**Principle**:  In a TLS session the *key‑exchange* algorithm is chosen so that the long‑term private keys (the server’s RSA/ECDSA signing key) are never used to derive the bulk encryption keys. Instead, each session generates an *ephemeral* key pair, performs a Diffie‑Hellman (DH) or Elliptic‑Curve Diffie‑Hellman (ECDH) exchange, and derives the symmetric master secret from the shared DH secret.  The master secret is then used (via the TLS PRF) to produce the traffic‑encryption keys.

**Why this gives forward secrecy**:
1. **Ephemeral keys** – The DH/ECDH private exponent is generated *per‑session* and discarded after the handshake.  No long‑term secret is involved in the computation of the shared secret.
2. **Hardness of DH problem** – An attacker who later compromises the server’s long‑term signing key cannot retroactively compute the DH shared secret because solving the Diffie‑Hellman problem (or the elliptic‑curve analogue) without the ephemeral private exponent is computationally infeasible.
3. **Key separation** – The server’s signing key is used only to authenticate the handshake (e.g., signing the ServerKeyExchange or the certificate); the actual encryption keys are derived from the DH exchange.  Consequently, exposure of the signing key does not reveal past session keys.

**Result**:  Even if an adversary obtains the server’s private key after a TLS session has terminated, they cannot decrypt the previously recorded traffic because the session keys were never derivable from that private key.  This property—*perfect forward secrecy*—is therefore achieved by employing authenticated **(EC)DHE** key‑exchange mechanisms in TLS.
