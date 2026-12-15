# Problem 4 – Question B

**Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.**

---

## 1. TLS Handshake – High‑level Overview

The TLS Handshake is the *setup* phase that runs **once per connection** (or per renegotiation) to achieve the following objectives:

1. **Negotiate protocol version and cipher suite** – The client sends a `ClientHello` containing a list of supported TLS versions and cipher suites.  The server replies with a `ServerHello` picking a version and a single suite that both support.
2. **Authenticate the server (and optionally the client)** – The server presents an X.509 certificate chain signed by a trusted CA.  The client validates the chain and, if client authentication is requested, the client also sends its own certificate.
3. **Establish shared secret material** – Using the chosen key‑exchange method (e.g., RSA, Diffie‑Hellman, ECDHE, PSK), the two parties derive a *pre‑master secret*.
4. **Derive the master secret and traffic keys** – Both sides run a PRF (Pseudo‑Random Function) over the pre‑master secret together with the nonces exchanged in the `Hello` messages (`client_random`, `server_random`).  The output is the *master secret*, from which a set of symmetric keys for encryption, MAC, and IVs are generated for each direction (client‑to‑server, server‑to‑client).
5. **Exchange Finished messages** – Each side sends a `Finished` record containing a MAC over the entire handshake transcript, keyed with the newly derived keys.  Successful verification proves that both parties now share the same secret and that the handshake messages have not been tampered with.

The handshake culminates in a **transition to the Record Protocol**: once the `Finished` messages are validated, all subsequent traffic is protected by the keys that were just derived.

### Minimal Handshake Flow (TLS 1.3 style – analogous to TLS 1.2 with RSA/ECDHE)
```
Client → Server : ClientHello (version, cipher suites, extensions, client_random)
Server → Client : ServerHello (chosen version, suite, server_random)
Server → Client : Certificate (server’s X.509 chain)
Server → Client : ServerKeyExchange (e.g., ECDHE parameters)   // optional
Server → Client : CertificateVerify (proof of private key)   // optional for RSA
Server → Client : Finished
Client → Server : [Certificate, CertificateVerify] (if client auth)
Client → Server : Finished
```
After the two `Finished` messages, the handshake is complete.

## 2. TLS Record Protocol – High‑level Overview

The Record Protocol is the *data‑transmission* layer that protects **all application data** after the handshake.  Its responsibilities are:

1. **Fragmentation** – Application data (or handshake messages, if they are sent after the handshake) is split into records of at most 2⁴ – 1 KB (TLS 1.2) or up to 2¹⁴ KB (TLS 1.3) for ease of processing.
2. **Compression (optional, deprecated)** – Historically, a lightweight compression step could be applied; modern TLS disables it to avoid CRIME‑type attacks.
3. **MAC / Authenticated Encryption** – For each direction a symmetric *MAC* (or an AEAD tag) is computed over the plaintext (or ciphertext) together with a monotonically increasing sequence number.  This guarantees integrity and prevents replay.
4. **Encryption** – The resulting data is encrypted with the symmetric *record‑layer* key derived from the handshake.  TLS 1.3 mandates AEAD ciphers (e.g., AES‑GCM, ChaCha20‑Poly1305).  Older versions may employ a MAC‑then‑Encrypt or Encrypt‑then‑MAC construction.
5. **Packaging** – The final record consists of a header (`ContentType`, `Version`, `Length`) followed by the encrypted payload.

The Record Protocol is **stateless** apart from the sequence numbers and the cryptographic keys; each record can be processed independently.

## 3. Relationship Between Handshake and Record Protocols

| Aspect | Handshake | Record Protocol |
|--------|-----------|-----------------|
| **Purpose** | Establish shared secret keys, negotiate algorithms, and authenticate peers. | Protect all subsequent data using the keys derived in the handshake. |
| **Message Layer** | Handshake messages are themselves carried *inside* the Record Protocol (as `ContentType = handshake`).  Early in the exchange the record protection uses a *null* or *pre‑shared* cipher (e.g., a provisional key derived from the `Hello` messages) because the final secrets are not yet available. | After the handshake, the Record Protocol encrypts *application data* (`ContentType = application_data`) and any post‑handshake messages (e.g., key updates). |
| **State Transition** | Begins with a *plaintext* (or only pseudo‑encrypted) record layer; ends when both peers have exchanged and verified `Finished` messages. | Starts in an *unprotected* (or minimally protected) mode, upgrades to fully protected mode after the handshake completes. |
| **Key Material** | Generates `master_secret` → traffic keys (client_write_key, server_write_key, MAC keys, IVs). | Consumes those traffic keys for encryption/MAC of each record. |
| **Sequence Numbers** | Handshake sequence numbers are separate from record sequence numbers; they are only used for MAC computation inside the handshake. | Record sequence numbers continue monotonically for each direction, independent of the handshake flow. |

In essence, **the Handshake feeds the Record Protocol**: the handshake’s output (cryptographic keys and algorithm choices) becomes the input that the record layer uses to secure all later communication.  Conversely, the record protocol provides the *transport* for the handshake messages themselves, ensuring that even the handshake can be protected (after the `Finished` stage) and that the integrity of the handshake transcript can be verified.

---

### Summary
* The **TLS Handshake** is a one‑time negotiation that authenticates the peers, selects cryptographic parameters, and derives symmetric keys.
* The **TLS Record Protocol** is a continual, per‑record processing pipeline that fragments, optionally compresses, MACs, encrypts, and packages data for transport.
* The two layers are tightly coupled: handshake messages travel over the (initially unprotected) record layer, and the keys produced by the handshake become the protection material for the record layer, which then secures all application data thereafter.
