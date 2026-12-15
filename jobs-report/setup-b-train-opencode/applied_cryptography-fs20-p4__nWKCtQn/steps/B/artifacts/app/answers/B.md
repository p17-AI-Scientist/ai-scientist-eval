# Problem 4 – Question B

**Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.**

---

## 1. The TLS Record Protocol (data‑plane)

The Record Protocol is the *transport* layer that runs over a reliable byte‑stream (usually TCP).  Its responsibilities are:

1. **Framing** – Application data is split into *records* of up to 2⁴‑¹⁴‑1 bytes.  Each record carries a header:
   - `ContentType` (e.g., `handshake`, `application_data`, `alert`, `change_cipher_spec`).
   - `ProtocolVersion` (major/minor).
   - `Length` (payload length).
2. **Compression (optional)** – The payload may be compressed using the negotiated algorithm (rarely used nowadays).
3. **Encryption & Authentication** – The payload (after optional compression) is encrypted with the symmetric keys derived from the handshake.  Modern suites use an AEAD cipher (e.g., AES‑GCM) which simultaneously provides confidentiality and integrity.  The record header is *not* encrypted, but its fields are covered by the MAC/AEAD to bind the ciphertext to the correct protocol version and length.
4. **Sequence numbering** – Every record sent on a side has a monotonically increasing 64‑bit sequence number that is incorporated into the MAC/AEAD.  This gives replay resistance and ordering guarantees.
5. **Transport of Alerts** – Fatal or warning alerts (e.g., handshake failure, bad certificate) are sent as records of type `alert` and cause the connection to be closed or to continue.

In normal operation after the handshake, the application layer (e.g., HTTP) hands data to the TLS library, which packages it into *application_data* records, encrypts them, and writes the resulting bytes to the underlying TCP socket.  Incoming records are decrypted and passed upward.

## 2. The TLS Handshake Protocol (control‑plane)

The Handshake Protocol is a *sub‑protocol* that runs **inside** the Record Protocol.  Its purpose is to:

- **Negotiate cryptographic parameters** (protocol version, cipher suite, compression).
- **Authenticate the parties** (normally the server, optionally the client).
- **Perform a key‑exchange** to derive shared secret material.
- **Derive the symmetric keys** that the Record Protocol will subsequently use.
- **Signal the transition** from a clear‑text to an encrypted connection.

### High‑level message flow (TLS 1.2 / 1.3 simplified)

1. **ClientHello** (record type = `handshake`)
   - Lists supported TLS versions, cipher suites, compression methods, and a random `client_random`.
   - May include extensions (e.g., Server Name Indication, supported groups, key‑share for TLS 1.3).
2. **ServerHello** (record type = `handshake`)
   - Chooses a version, cipher suite, compression, and sends its own `server_random`.
   - May contain server extensions.
3. **Server Certificate** (optional, only if server authentication is required) – sends the server’s X.509 certificate chain.
4. **ServerKeyExchange** (optional) – contains parameters for Diffie‑Hellman/ECDHE or RSA‑encrypted premaster secret, depending on the key‑exchange method.
5. **CertificateRequest** (optional) – asks the client for a certificate (mutual authentication).
6. **ServerHelloDone** – signals the end of the server’s part.
7. **Client Certificate** (optional) – client sends its certificate chain.
8. **ClientKeyExchange** – client sends the material that allows both sides to compute the *premaster secret* (e.g., RSA‑encrypted secret, or its ECDHE public key).
9. **CertificateVerify** (if client authenticated) – proves possession of the private key for the client certificate.
10. **ChangeCipherSpec** (record type = `change_cipher_spec`)
    - A single‑byte message that tells the peer that subsequent records will be protected with the newly derived keys.
11. **Finished** (record type = `handshake`, encrypted under the new keys)
    - Contains a hash of the entire handshake transcript; verifies that both sides have derived the same keys and that the handshake was not tampered with.
12. **Application Data** – After the Finished exchange, both parties may exchange `application_data` records encrypted with the keys derived from the handshake.

**TLS 1.3** shortens this flow dramatically: after the ServerHello (which now includes the server’s key‑share), the client sends its key‑share and an encrypted Finished in a single flight, eliminating most of the middle messages.  Nevertheless the conceptual steps – negotiate parameters, authenticate, derive keys, switch to encrypted mode – remain identical.

## 3. Relationship Between Handshake and Record Protocols

- **Encapsulation**: Handshake messages are *carried* inside the Record Protocol as records with `ContentType = handshake`.  Thus the Record layer provides the transport (framing, optional compression, and integrity) for the handshake itself.
- **Key Derivation Loop**: During the handshake the Record Protocol initially operates **without encryption** (the first few records are sent in clear).  Once the `ChangeCipherSpec` message is processed, both sides compute the master secret (TLS 1.2) or the handshake secret (TLS 1.3) and derive the symmetric keys.  From that point onward, *all* subsequent Record Protocol messages, including the final `Finished` handshake messages, are encrypted and authenticated using those keys.
- **State Transition**: The handshake can be seen as a *state transition* of the Record Protocol from an “*null*” security state (no keys) to an “*active*” state (keys in use).  The `Finished` messages serve as a mutual check that the transition was performed correctly.
- **Error Reporting**: Any problem detected during the handshake (e.g., certificate validation failure) is reported using `alert` records, which the Record Protocol treats specially – a fatal alert closes the connection immediately.
- **Separation of Concerns**: By splitting responsibilities, TLS cleanly isolates *control* (handshake) from *data* (record).  The Record Protocol does not need to understand the semantics of the handshake, only to serialize/deserialize records and apply the current cryptographic state.  Conversely, the Handshake Protocol does not manage packetization; it simply produces a sequence of messages that the Record layer will transport.

## 4. Summary

- The **TLS Record Protocol** provides a generic, secure transport for any type of data (handshake, application data, alerts) by framing, (optional) compressing, encrypting, and authenticating each record.
- The **TLS Handshake Protocol** runs inside the Record Protocol, using a series of handshake messages to negotiate cryptographic parameters, authenticate the parties, perform a key exchange, and derive the symmetric keys.
- The handshake **bootstraps** the record layer: early records are plaintext, the `ChangeCipherSpec` signals the switch to encrypted records, and the final `Finished` messages verify that both sides have arrived at the same cryptographic state.  After this, the Record Protocol carries only application data, protected by the keys established by the handshake.

Thus, the two sub‑protocols are tightly coupled: the handshake is the *setup* phase that enables the record protocol to provide a *secure channel* for subsequent communication.
