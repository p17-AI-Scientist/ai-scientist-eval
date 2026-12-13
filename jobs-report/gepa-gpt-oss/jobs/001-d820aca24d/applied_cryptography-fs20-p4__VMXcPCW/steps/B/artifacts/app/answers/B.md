# Problem 4 – TLS Handshake and Record Protocols

**Question B (4 points)** – *Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.*

---

## 1. TLS Handshake – High‑Level Overview

The TLS handshake is a **stateful, interactive protocol** whose purpose is to:
1. **Authenticate** the server (and optionally the client) using X.509 certificates.
2. **Negotiate** cryptographic parameters – version, cipher suite, compression (rare), and supported extensions.
3. **Establish** shared secret material (the *master secret*) that will be used to derive the symmetric keys for protection of application data.

A typical handshake (TLS 1.2 or TLS 1.3) proceeds as follows (simplified, omitting optional steps such as session resumption):

| Step | Message (Client → Server) | Message (Server → Client) | Purpose |
|------|---------------------------|---------------------------|---------|
| 1 | **ClientHello** – lists supported TLS version, cipher suites, compression methods, extensions (e.g., `supported_groups`, `key_share`, `signature_algorithms`). | | Advertises client capabilities.
| 2 | | **ServerHello** – selects TLS version, one cipher suite, and a random nonce. May include a `key_share` value for (EC)DHE. | Chooses parameters the server can also support.
| 3 | | **Certificate** – server’s X.509 certificate chain (unless using PSK).
| 4 | | **ServerKeyExchange** – sends DH parameters or an ECDHE public value when the chosen cipher suite requires it. |
| 5 | | **CertificateRequest** (optional) – asks the client to authenticate.
| 6 | | **ServerHelloDone** – signals end of server’s hello messages.
| 7 | **Certificate** (optional) – client’s certificate if requested. |
| 8 | **ClientKeyExchange** – client sends its DH/ECDHE public value (or pre‑master secret encrypted with the server’s RSA key for RSA key‑exchange). |
| 9 | **CertificateVerify** (optional) – client proves possession of the private key corresponding to its certificate.
|10| **[ChangeCipherSpec]** – legacy signal that subsequent records are protected with the newly derived keys. |
|11| **Finished** – MAC over the entire handshake transcript, encrypted with the newly derived keys. |
|12| | **[ChangeCipherSpec]** (server) |
|13| | **Finished** (server) |

When the two *Finished* messages are verified, both parties have:
- Agreed on a common **master secret** (derived from the pre‑master secret and the two random nonces).
- Derived a full **key block**: client‑write MAC, server‑write MAC, client‑write encryption key, server‑write encryption key, and IVs (if needed).

From this point onward, all traffic is protected by the **TLS Record Protocol**.

### TLS 1.3 Differences (high‑level)
- The handshake is merged with the first application data records: the client sends a `ClientHello` that already contains a `key_share` (ECDHE) value; the server replies with `ServerHello` and its own `key_share` and *immediately* sends an encrypted `Finished`.
- No separate `ChangeCipherSpec` messages; key derivation happens after the `ServerHello` and associated extensions.
- Early data (0‑RTT) can be sent after the client’s `ClientHello` if a previous session ticket is presented.

## 2. TLS Record Protocol – High‑Level Overview

The Record protocol is the **transport layer** that provides confidentiality, integrity, and replay protection for the application data that flows after the handshake.  Its responsibilities are:
1. **Fragmentation** – split arbitrary‑length application data into records of at most 2^14 bytes (plus optional 1 K padding).
2. **Compression** – optionally compress fragments (rarely used today, disabled by default).
3. **Message Authentication and Encryption** – apply an AEAD construction (e.g., AES‑GCM, ChaCha20‑Poly1305) or, in older cipher suites, a MAC‑then‑encrypt scheme.  The algorithm and keys are those derived from the handshake.
4. **Sequencing & Nonces** – each record carries an explicit 16‑bit length field and an implicit sequence number that is incorporated into the AEAD nonce or MAC computation.  This guarantees replay protection and out‑of‑order detection.
5. **Version and Content Type** – every record starts with a 5‑byte header: `<ContentType><Version><Length>`.  Content types include `handshake`, `alert`, `application_data`, and `change_cipher_spec` (legacy).

A typical record flow after the handshake looks like:
```
Application → TLS Record → TCP → Network
TCP → TLS Record → Application
```
Inside the TLS Record layer, the plaintext fragment is processed as:
```
plaintext → (optional compression) → MAC/AEAD encrypt → TLS record header → ciphertext
```
The receiver reverses the steps, verifies the MAC/AEAD tag, checks the sequence number, optionally decompresses, and hands the plaintext to the application.

## 3. Relationship Between Handshake and Record Protocols

- **Dependency:** The Record protocol **depends** on the handshake for the cryptographic material (keys, algorithm identifiers, IVs) it uses to protect records.  Without a completed handshake, the Record layer cannot encrypt or authenticate data.
- **Layering:** The handshake itself is **transported** as a series of TLS *record* messages of type `handshake`.  Early in the exchange, these records are **unprotected** because no keys have been derived yet.  After the `ChangeCipherSpec` (TLS 1.2) or after the handshake key schedule (TLS 1.3), subsequent handshake messages (including `Finished`) are sent as encrypted records, demonstrating the interleaving of the two layers.
- **State Transition:** The handshake culminates in the transition of the Record protocol from the *initial* (plaintext) state to the *secure* state.  The `Finished` messages act as a *synchronization point*: both sides verify that the handshake transcript has not been tampered with, and then they *activate* the newly derived keys for all subsequent records.
- **Error Handling:** Alerts (a separate content type in the Record protocol) are used by both layers to indicate failures.  For example, a handshake failure results in an `alert` record, which is still sent using the current protection context (plaintext before keys are established, encrypted afterwards).

### Summary of Interaction
1. **Before the handshake finishes:** Handshake messages travel as plaintext records.
2. **During the handshake (TLS 1.2):** After `ChangeCipherSpec`, both handshake and application records are encrypted with the freshly derived keys.
3. **After the handshake:** All traffic—including subsequent application data—uses only the Record protocol, now fully protected by the keys negotiated in the handshake.

Thus, the handshake **creates** the security context (keys, algorithms, authentication), while the Record protocol **applies** that context to all subsequent data, guaranteeing confidentiality, integrity, and ordering for the duration of the TLS session.

---

*The answer is written in Markdown with LaTeX‑compatible symbols where appropriate, suitable for a university‐level applied cryptography exam.*