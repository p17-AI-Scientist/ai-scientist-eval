# Problem 4 – Question A

**What are the main security goals of the TLS Protocol?**

---

The Transport Layer Security (TLS) protocol is designed to provide four fundamental security objectives for communication over an insecure network such as the Internet.  Each goal is inter‑related, and the protocol combines cryptographic primitives and protocol mechanisms to achieve them.

1. **Confidentiality**
   * **Goal:** Prevent an eavesdropper from learning the plaintext of the exchanged application data.
   * **How TLS achieves it:** After the handshake a symmetric session key (or a pair of keys for client‑to‑server and server‑to‑client) is derived.  All application records are encrypted with an AEAD cipher suite (e.g., AES‑GCM, ChaCha20‑Poly1305).  The use of authenticated encryption ensures that ciphertext cannot be decrypted without possession of the secret key.

2. **Integrity (and Authentication of Data)**
   * **Goal:** Detect any alteration, insertion, deletion, or replay of transmitted data.
   * **How TLS achieves it:** Each encrypted TLS record carries a Message Authentication Code (MAC) in legacy CBC‑HMAC suites, or, more commonly today, the integrity tag of an AEAD cipher.  The recipient verifies the tag before processing the plaintext; a mismatch aborts the connection, guaranteeing that any tampering is detected.

3. **Authentication of the Communication Endpoints**
   * **Goal:** Ensure that each party is communicating with the intended counterpart and not an impostor (e.g., a man‑in‑the‑middle).
   * **How TLS achieves it:** The server presents an X.509 certificate signed by a trusted Certificate Authority (CA).  The client validates the certificate chain, checks revocation status, and verifies that the server’s identity (hostname) matches the certificate’s Subject‑Alternative‑Name.  Optional client authentication (mutual TLS) works analogously with a client‑issued certificate.

4. **Forward Secrecy (Perfect Forward Secrecy)**
   * **Goal:** Protect past session keys even if the long‑term private keys of either party are later compromised.
   * **How TLS achieves it:** By using an **ephemeral** key‑exchange method (e.g., DHE, ECDHE) during the handshake, fresh Diffie‑Hellman parameters are generated for each session.  The resulting shared secret is not derivable from the static private keys, so compromise of those keys does not enable decryption of previously recorded traffic.

---

### Summary
Together, confidentiality, integrity, authentication, and forward secrecy form the core security guarantees of TLS.  They enable parties to exchange data safely over a hostile network while limiting the impact of credential compromise and ensuring that the parties truly know with whom they are communicating.
