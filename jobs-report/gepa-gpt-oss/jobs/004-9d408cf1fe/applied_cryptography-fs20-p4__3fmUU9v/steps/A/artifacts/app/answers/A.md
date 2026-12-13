# Problem 4 – Question A

**Question:** *What are the main security goals of the TLS protocol?*

---

TLS (Transport Layer Security) is designed to provide a set of *security properties* for communication over an insecure network.  The three canonical goals—often listed in the TLS specification (RFC 8446) and in the cryptographic literature—are:

1. **Confidentiality**
   * The data exchanged between the client and the server must remain secret to any eavesdropper.  TLS achieves this by establishing a shared secret (the *master secret*) during the handshake and then encrypting all application‑layer records with symmetric ciphers (e.g., AES‑GCM, ChaCha20‑Poly1305).  The encryption prevents passive adversaries from learning the plaintext even if they can capture the entire traffic trace.

2. **Integrity (and Authentication of Data)**
   * Every TLS record is protected by a Message Authentication Code (MAC) or an authenticated‑encryption mode.  This guarantees that any modification of the ciphertext (by a man‑in‑the‑middle or a network attacker) will be detected by the receiver, causing the connection to abort.  In modern TLS versions the AEAD constructions combine confidentiality and integrity in a single primitive, but the logical goal remains the same: ensure that the received data is exactly what was sent.

3. **Authentication of the Parties (Server and optionally Client)**
   * TLS must allow the client to verify the identity of the server (and, when mutual authentication is used, the server to verify the client).  This is accomplished using **public‑key certificates** signed by a trusted Certificate Authority (CA).  The handshake validates the certificate chain and checks that the server’s public key is bound to its claimed hostname.  Successful authentication prevents **impersonation attacks** and enables the establishment of the shared secret only with the intended party.

---

### Additional, derived goals

While the three items above are the primary goals, they give rise to a few secondary objectives that are usually expressed in the TLS literature:

- **Forward Secrecy** – by using ephemeral Diffie‑Hellman (DHE/ECDHE) key exchange, compromise of long‑term private keys does not compromise past session keys.
- **Replay Resistance** – the use of nonces (client and server random values) and sequence numbers ensures that captured messages cannot be replayed successfully.
- **Graceful Downgrade Protection** – the protocol includes mechanisms (e.g., the *downgrade sentinel* in the Finished messages) that prevent an active attacker from forcing the connection to fall back to a weaker version or cipher suite.

These secondary goals are **derived** from the main goals of confidentiality, integrity, and authentication, and they are explicitly addressed in modern TLS versions (1.2 and 1.3).

---

**In summary**, the main security goals of TLS are:

1. **Confidentiality** – hide the plaintext from eavesdroppers.
2. **Integrity & Data Authenticity** – detect any alteration of transmitted data.
3. **Authentication of endpoints** – verify the identity of the server (and optionally the client) to prevent impersonation.

These goals are met through a combination of public‑key certificates, authenticated key‑exchange, and authenticated encryption of application data.
