# Problem 4 – Question B: TLS Handshake and TLS Record Protocols

---

## 1. Overview of TLS as a Layered Construction

TLS (Transport Layer Security) is deliberately split into **two logical sub‑protocols**:

1. **TLS Handshake Protocol** – a *stateful* negotiation that runs once (or on renegotiation) to agree on cryptographic parameters, authenticate the peers, and derive the shared traffic secrets.
2. **TLS Record Protocol** – a *stateless* encapsulation layer that encrypts, authenticates, and transports the application data once the handshake has finished.

The separation mirrors the classic *key‑exchange* versus *secure channel* dichotomy: the handshake establishes *how* we will protect data, while the record protocol *actually* protects each piece of data using the agreed‑upon keys and algorithms.

---

## 2. High‑Level Operations of the TLS Handshake Protocol

The handshake consists of a sequence of messages exchanged between the **client** and the **server** (the exact order varies with the chosen cipher suite and optional extensions).  The essential steps are:

1. **ClientHello** – The client initiates the connection, sending:
   * TLS version it supports.
   * A random 32‑byte nonce (`ClientHello.random`).
   * List of supported cipher suites, compression methods, and extensions (e.g., Server Name Indication, supported groups, key‑share for (EC)DHE).
   * Optional session‑ticket or session‑id for resumption.

2. **ServerHello** – The server selects:
   * The TLS version.
   * Its own random 32‑byte nonce (`ServerHello.random`).
   * One cipher suite from the client’s list.
   * The chosen compression method (usually `null`).
   * May include extensions (e.g., renegotiation info, key‑share for (EC)DHE).

3. **Server Authentication & Key Exchange** – Depending on the cipher suite:
   * **Certificate** – Server sends its X.509 certificate chain.
   * **CertificateStatus** (OCSP stapling) – optional freshness proof of the certificate.
   * **ServerKeyExchange** – if using an **ephemeral Diffie‑Hellman** (DHE/ECDHE) or **PSK**, the server sends DH parameters or a PSK identity hint, signed with its private key.
   * **CertificateRequest** – optional request for a client certificate (mutual authentication).
   * **ServerHelloDone** – indicates the server has finished its part.

4. **Client Authentication & Premaster Secret** – The client now:
   * **Certificate** – sends its own certificate if requested.
   * **ClientKeyExchange** – for RSA key‑exchange the client encrypts a random *premaster secret* with the server’s public key; for (EC)DHE it sends its DH public value (or key‑share) and the premaster secret is derived from the DH exchange.
   * **CertificateVerify** – signs a hash of all handshake messages using the client’s private key (if a client certificate was presented).
   * **Finished** – after calculating the master secret (see below) the client sends a `Finished` message which contains a MAC over the entire handshake transcript, protecting it from tampering.

5. **Server Finished** – The server also computes the `Finished` MAC using the master secret and sends it.

6. **Derivation of Traffic Secrets** – Both sides now have the same **pre‑master secret** (RSA‑encrypted or DH‑derived).  They compute the **master secret** via a PRF (TLS 1.2) or HKDF‑Extract/Expand (TLS 1.3).  From the master secret a *handshake secret* and finally *application traffic secrets* are derived for both directions.  These secrets become the symmetric keys that the Record Protocol will use.

7. **Session Resumption (optional)** – If a session ticket or session ID is used, the server may send a `NewSessionTicket` allowing the client to skip the expensive DH exchange on the next connection.

### Security Guarantees Obtained by the Handshake
* **Peer authentication** – the server’s certificate (and optionally the client’s) binds a public key to an identity.
* **Key agreement** – an *ephemeral* DH exchange provides forward secrecy; RSA key‑exchange can be used for compatibility.
* **Integrity of the negotiation** – the `Finished` messages bind the entire transcript, preventing downgrade or man‑in‑the‑middle attacks.
* **Derivation of independent keys** – separate keys for client‑to‑server and server‑to‑client traffic, plus keys for MAC/authentication.

---

## 3. High‑Level Operations of the TLS Record Protocol

Once the handshake has completed, the **record protocol** takes over.  It processes each application‑level message (called a *record*) as follows:

1. **Fragmentation** – The data to be sent is split into fragments of at most `TLSPlaintext.max_fragment_length` (typically 16 KB).
2. **Version & Content Type** – Each fragment is wrapped in a TLS record header containing:
   * Content type (`application_data`, `handshake`, `alert`, `change_cipher_spec`).
   * Protocol version (major/minor).
   * Length of the protected payload.
3. **Additional Authenticated Data (AAD)** – For AEAD ciphers the AAD consists of the record header fields (type, version, length) and the **record sequence number** (a 64‑bit counter that starts at zero for each direction).
4. **Encryption & Authentication** – Using the symmetric keys derived from the handshake:
   * An AEAD cipher (e.g., AES‑GCM, ChaCha20‑Poly1305) encrypts the plaintext fragment and simultaneously produces an authentication tag.
   * The ciphertext, tag, and header together form the TLSCiphertext.
   * In older TLS (≤1.2) a separate MAC (HMAC) is computed and then the plaintext is encrypted (MAC‑then‑encrypt or encrypt‑then‑MAC depending on the suite).
5. **Transmission** – The resulting TLSCiphertext is sent over the underlying transport (typically TCP).  The receiver reverses the process, verifying the MAC/tag, checking the sequence number, and then decrypting to recover the original plaintext.

### Record‑Level Security Guarantees
* **Confidentiality** – the payload is encrypted with a key known only to the two endpoints.
* **Integrity & Authenticity** – the MAC/tag plus the sequence number guarantee that any alteration or re‑ordering is detected.
* **Replay resistance** – the monotonically increasing sequence number is never reused; a replayed record causes a MAC/tag verification failure.
* **Bounded latency** – records are independent; loss or re‑ordering can be handled by the transport layer without breaking the security guarantees.

---

## 4. Relationship Between Handshake and Record Protocols

| Aspect | Handshake Protocol | Record Protocol | Interaction |
|--------|-------------------|----------------|-------------|
| **Purpose** | Negotiate cryptographic parameters, authenticate peers, and derive shared secrets. | Provide confidentiality, integrity, and optional compression for user data. |
| **State** | Stateful – maintains a transcript of all messages; ends when `Finished` messages are exchanged. | Stateless per‑record – each record is processed independently using the keys derived from the handshake. |
| **Key Material** | Generates the *master secret* → *traffic secrets* (client‑write, server‑write). | Uses those traffic secrets as symmetric keys for encryption/MAC of each record. |
| **Timing** | Runs once per connection (or on renegotiation/resumption). | Runs continuously for the lifetime of the connection. |
| **Message Types** | Handshake messages (`ClientHello`, `Certificate`, `Finished`, …). | Record messages (`application_data`, `alert`, `handshake` (for post‑handshake messages), …). |
| **Dependency** | Must complete successfully before any *protected* application data can be sent via the record layer. | Relies on the keys and algorithms agreed upon in the handshake; if the handshake aborts, the record layer never becomes active. |

In practice the handshake itself is **carried inside the record protocol** using the `handshake` content type.  Early in the connection the record protocol operates in a *null* protection mode (no encryption, only a plain record header) because the keys have not yet been derived.  After the handshake finishes the record layer switches to the negotiated cipher suite, and subsequent data—both continuation of the handshake (e.g., post‑handshake client authentication in TLS 1.3) and application traffic—are protected.

---

## 5. Summary

1. **TLS Handshake** – A mutually authenticated key‑exchange that yields the symmetric keys (traffic secrets) and authenticates the entire negotiation via `Finished` MACs.
2. **TLS Record** – A thin envelope that fragments, encrypts, authenticates, and transmits data using the keys established by the handshake.  Each record carries its own sequence number to guarantee freshness and replay resistance.
3. **Relation** – The handshake *creates* the security context (keys, algorithm choice) required by the record protocol; the record protocol *applies* that context to protect every subsequent message.  Without a successful handshake the record protocol cannot provide security, and without the record protocol the handshake messages would be vulnerable to eavesdropping and tampering.

Thus the two protocols work together as a *negotiation layer* followed by a *secure transport layer*, giving TLS its well‑known guarantees of confidentiality, integrity, authentication, forward secrecy, and replay resistance for any application built on top of it.
