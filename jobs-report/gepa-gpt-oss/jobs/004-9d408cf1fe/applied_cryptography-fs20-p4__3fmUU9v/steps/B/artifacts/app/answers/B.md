# Problem 4 – Question B

**Question:** *Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.*

---

## 1. TLS Handshake (Key‑Exchange Layer)

The TLS Handshake is the *setup* phase that runs **once per connection** (or when a session is resumed).  Its purpose is to establish the cryptographic parameters that will be used by the subsequent Record Layer.  The high‑level steps are:

1. **ClientHello** – The client proposes:
   * TLS version it supports (e.g., 1.2 or 1.3).
   * A list of supported cipher suites (key‑exchange, bulk‑cipher, MAC/AEAD).
   * Compression methods (usually none).
   * Random nonce (ClientRandom) and optional extensions (e.g., Server Name Indication, supported groups, signature algorithms).

2. **ServerHello** – The server selects a TLS version, a cipher suite, a compression method, and sends its own random nonce (ServerRandom).  It may also include extensions.

3. **Server Authentication & Key‑Exchange Data**
   * **Certificate** – The server sends its X.509 certificate chain, proving its identity.
   * **CertificateVerify** (TLS 1.3) – The server signs the handshake transcript to prove possession of the private key.
   * **Key‑Exchange Parameters** – Depending on the cipher suite, the server provides:
     * Diffie‑Hellman parameters (e.g., `ServerKeyExchange` with DH or ECDH values) for **ephemeral** key exchange, or
     * The server’s RSA public‑key encrypted premaster secret (TLS 1.2 RSA‑based suites).

4. **(Optional) Client Authentication** – If the server requests a client certificate, the client sends its own `Certificate`, `CertificateVerify`, and key‑exchange data.

5. **Key Derivation**
   * Both parties compute a **pre‑master secret** from the key‑exchange data.
   * Using the pre‑master secret together with the two random nonces, they run the TLS PRF (Pseudo‑Random Function) to derive:
     * The **master secret**.
     * A set of symmetric keys: client‑write‑MAC, server‑write‑MAC, client‑write‑key, server‑write‑key, and IVs (or nonce prefixes for AEAD).

6. **Finished Messages**
   * Each side sends a `Finished` message, which is an HMAC (or AEAD tag) over the entire handshake transcript using the newly derived keys.  This authenticates the handshake and signals that the handshake is complete.

After a successful `Finished` exchange, the handshake ends.  The connection is now ready to protect application data.

---

## 2. TLS Record Protocol (Data‑Protection Layer)

The Record Protocol is the *transport* layer that runs for the **lifetime of the connection**.  It provides confidentiality, integrity, and optional compression for each chunk of application data.

For each record the sender performs the following steps:

1. **Fragmentation** – The application data is split into TLS records (max 16 KB each).  The record header contains:
   * Content type (handshake, application‑data, alert, change‑cipher‑spec, etc.).
   * Protocol version.
   * Length of the encrypted fragment.

2. **Compression** (optional, rarely used) – The fragment may be compressed.

3. **Encryption & Authentication** – Using the symmetric keys derived during the handshake:
   * For TLS 1.2 the record is encrypted with the bulk cipher (e.g., AES‑CBC) and then a MAC (HMAC‑SHA256) is appended.
   * For TLS 1.3 (and modern TLS 1.2 cipher suites) an **AEAD** construction (e.g., AES‑GCM, ChaCha20‑Poly1305) encrypts and authenticates in a single step, producing ciphertext and an authentication tag.

4. **Transmission** – The complete TLS record (header + encrypted payload + tag) is sent over the underlying transport (TCP).

On receipt, the peer reverses the process: verify the MAC/tag, decrypt, decompress if needed, and re‑assemble the original application data.

---

## 3. Relationship Between Handshake and Record Protocols

* The **Handshake** and **Record** protocols are layered:
  * The Handshake *uses* the Record protocol to transport its own messages (`Handshake` content‑type).  Early in the handshake, records are sent in clear or under a provisional key (e.g., after the `ChangeCipherSpec` in TLS 1.2).
  * Once the handshake finishes, both sides switch the Record protocol to the **newly negotiated keys** for all subsequent traffic, including any further handshake messages (TLS 1.3).  Thus the Record protocol protects the confidentiality and integrity of the handshake itself after the `Finished` messages.

* The handshake **produces** the cryptographic material (master secret → symmetric keys) that the Record layer **consumes**.  Without a successful handshake, the Record layer cannot encrypt or authenticate data.

* In TLS 1.3 the distinction is even tighter: the handshake happens entirely within the Record layer using AEAD encryption from the first flight (the client’s `ClientHello` is in clear, but subsequent messages are encrypted with keys derived from a *zero‑RTT* or *early data* secret).  The handshake finishes with a `Finished` record, after which application data records are sent over the same encrypted channel.

---

## 4. Summary

*The TLS Handshake* establishes the security parameters (protocol version, cipher suite, authentication, and symmetric keys) through a series of exchanged messages secured by public‑key cryptography and digital signatures.

*The TLS Record Protocol* takes those parameters and provides per‑record confidentiality, integrity, and optional compression for all data transmitted during the session.

The two protocols are tightly coupled: the handshake **creates** the keys that the record layer **uses**, and the record layer **carries** the handshake messages themselves.  Once the handshake is complete, the record layer continues to protect all subsequent application traffic until the connection is closed.
