# RSA vs. Diffie‑Hellman (DH) Key‑Exchange in TLS

**RSA key‑exchange**
- The client generates a *pre‑master secret* (random bytes) and encrypts it with the server’s **long‑term RSA public key** (obtained from its certificate).
- The server decrypts the ciphertext with its **private RSA key**, obtaining the same pre‑master secret.
- From this secret the TLS PRF derives the master secret and the subsequent traffic keys.
- *Key property*: the server’s private RSA key is directly involved in the derivation of the session keys.  If this private key is ever compromised, all past sessions that used RSA‑ke (and whose ciphertexts are recorded) can be decrypted – **no forward secrecy**.

**Diffie‑Hellman (DH / ECDH) key‑exchange**
- Both client and server generate **ephemeral** DH key pairs \((g^{a}, a)\) and \((g^{b}, b)\) for the handshake.
- They exchange the public values \(g^{a}\) and \(g^{b}\).  Each side computes the shared secret \(g^{ab}\) (or \(\text{ECDH}(a,b)\)).
- The shared secret is fed into the TLS PRF to obtain the master secret and traffic keys.
- The server’s long‑term key (RSA/ECDSA) is used **only for authentication** (signing the ServerKeyExchange).  The session keys are derived solely from the *ephemeral* DH values, which are discarded after the handshake.
- Consequently, compromising the server’s long‑term private key does **not** reveal past session keys – **perfect forward secrecy** (when using (EC)DHE).

**Main difference**
- **RSA** encrypts a secret with a *static* public key; the private key is needed to recover the secret, linking session security to the longevity of that private key.
- **DH‑based** exchange creates a *shared secret* from *ephemeral* key pairs; the long‑term key only authenticates the exchange, and the secret cannot be recovered from the long‑term private key alone.  This structural distinction yields forward secrecy for DH and not for RSA.
