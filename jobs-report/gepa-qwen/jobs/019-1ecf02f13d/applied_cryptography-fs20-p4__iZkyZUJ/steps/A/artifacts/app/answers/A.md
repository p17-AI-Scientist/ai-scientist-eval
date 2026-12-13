# Problem 4A — Main Security Goals of the TLS Protocol

Transport Layer Security (TLS) is a cryptographic protocol designed to provide secure communication over a computer network (most commonly the Internet). Its main security goals are the following four, which correspond precisely to the services TLS provides for its communicating endpoints.

---

### 1. Confidentiality (Privacy)

**Goal:** Prevent any third party from reading the data exchanged between the two parties.

**How TLS achieves it:** After the handshake completes, TLS establishes shared symmetric session keys (via the key-agreement or key-exchange mechanism, e.g. ECDHE, DHE, RSA key transport). All application data is encrypted using a symmetric cipher (e.g. AES-GCM, ChaCha20-Poly1305). Thus, eavesdroppers on the network cannot recover plaintext from the ciphertext.

---

### 2. Data Integrity

**Goal:** Ensure that data has not been modified, inserted, deleted, or replayed during transit.

**How TLS achieves it:** TLS computes a Message Authentication Code (MAC) or an authentication tag (in AEAD modes such as AES-GCM) over every record of application data using keys derived during the handshake. A receiver verifies the MAC/tag before processing the record; any tampering causes verification to fail and the connection to be terminated. TLS also includes explicit sequence numbers in the MAC/AD computation, which prevents replay attacks.

---

### 3. Server Authentication

**Goal:** Allow the client to be certain of the identity of the server it is communicating with, so that it does not establish a secure channel with an impersonator (a man-in-the-middle).

**How TLS achieves it:** During the handshake the server presents a X.509 certificate containing its public key, issued and digitally signed by a trusted Certificate Authority (CA). The client validates the certificate chain against its built-in trust store, checks the server name (via Subject Alternative Name), and verifies the signature. In server-authenticated key exchange (e.g. ECDHE), the server also proves possession of the private key by signing handshake transcripts (the `ServerKeyExchange` / `ServerFinished` messages). Client authentication is optional but can be achieved similarly via client certificates.

---

### 4. Non-Repudiation of the Handshake (Authenticated Handshake)

**Goal:** Ensure that both parties have cryptographically agreed on the parameters of the session (including the master secret and negotiated cryptographic algorithms), so that neither party can later deny that a particular session was established.

**How TLS achieves it:** Every TLS record carries the handshake messages through a `finished` message that is a keyed MAC over the entire handshake transcript (using keys derived from the handshake). This binds both parties to the negotiated parameters. This property is sometimes described as providing **endpoint authentication of the session** and prevents a party from disputing that the connection occurred under the negotiated terms.

---

### Summary Table

| Security Goal          | Threat Mitigated                           | TLS Mechanism                                    |
|------------------------|--------------------------------------------|--------------------------------------------------|
| Confidentiality        | Eavesdropping / passive disclosure         | Symmetric encryption of application data         |
| Data Integrity         | Active tampering / modification in transit | MAC / AEAD authentication tag per record         |
| Server Authentication  | Man-in-the-middle impersonation            | X.509 certificates + PKI trust model             |
| Authenticated Handshake| Session parameter repudiation              | `Finished` messages keyed over handshake transcript |

These four goals together make TLS suitable as the foundation for secure web browsing (HTTPS), email, messaging, and many other application-layer protocols.
