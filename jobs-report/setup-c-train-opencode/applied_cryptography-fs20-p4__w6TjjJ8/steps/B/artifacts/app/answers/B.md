# Problem 4 – Question B

**Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.**

---

## 1. TLS Handshake (Control‑Plane)

The TLS Handshake is a **stateful, request‑response protocol** that runs *once* (or once per session‑resumption) before any protected application data are exchanged.  Its purpose is to establish the security parameters that the Record Protocol will later use.  The high‑level steps are:

1. **ClientHello** – The client announces:
   * TLS version it supports.
   * A random 32‑byte `client_random`.
   * A list of supported cipher‑suites, compression methods, and extensions (e.g., `supported_groups`, `signature_algorithms`, `ALPN`).

2. **ServerHello** – The server selects a single cipher‑suite, a TLS version, and sends its own 32‑byte `server_random`.  It may also include extensions that complement the client’s.

3. **Server Authentication & Key‑Exchange** – Depending on the chosen cipher‑suite, the server sends one of the following:
   * **RSA key‑exchange** – `Certificate` (containing the server’s X.509 public key) and optionally `ServerKeyExchange` if the server’s RSA key is not directly usable.
   * **Diffie‑Hellman / ECDHE** – `Certificate`, `ServerKeyExchange` containing the server’s DH parameters and a signature over the handshake transcript, proving possession of the private key.
   * **PSK / Hybrid** – Additional messages that convey the pre‑shared key material.

4. **(Optional) Client Certificate Request** – For mutual authentication, the server may send a `CertificateRequest`.

5. **ServerHelloDone** – Indicates the server has finished its part of the handshake.

6. **Client Certificate (optional)** – If the server requested a client certificate, the client sends `Certificate` and a `CertificateVerify` (signature over the transcript).

7. **ClientKeyExchange** – The client sends the key‑exchange data needed to compute the *premaster secret*:
   * For RSA, the client encrypts a freshly generated 48‑byte premaster secret with the server’s public RSA key.
   * For (EC)DHE, the client sends its DH public value.

8. **ChangeCipherSpec** – The client signals that subsequent records will be protected using the newly derived keys.

9. **Finished** – The client sends a `Finished` message encrypted with the just‑created keys.  The MAC/tag of this message covers the entire handshake transcript, providing **handshake integrity**.

10. **Server ChangeCipherSpec & Finished** – The server mirrors steps 8‑9, completing the handshake.

### Derivation of Keys

Both parties now have the same *premaster secret*.  Using the two random values (`client_random` and `server_random`) they run the TLS **PRF** (Pseudo‑Random Function) to derive:

* `master_secret`
* `key_block` → client‑write MAC key, server‑write MAC key, client‑write encryption key, server‑write encryption key, and (for AEAD) the appropriate IVs.

At this point the handshake is finished; the subsequent exchange of application data is performed by the **TLS Record Protocol**.

---

## 2. TLS Record Protocol (Data‑Plane)

The Record Protocol is a **streaming, framing layer** that sits on top of the underlying transport (typically TCP).  Its responsibilities are:

1. **Fragmentation** – Application data (or handshake messages, alerts, etc.) are split into records of up to 2¹⁴‑1 bytes.
2. **Compression (optional)** – Historically a compression step could be applied; modern TLS disables it because of the CRIME attack.
3. **Message Authentication / Encryption** – For each record, the sender:
   * Constructs a sequence number (starting at 0 and incremented per direction).
   * Forms the plaintext = `type || version || length || fragment`.
   * Computes an **AEAD** tag (or separate MAC) over the sequence number and plaintext.
   * Encrypts the plaintext (or the combination of plaintext+MAC) using the symmetric keys derived from the handshake.
4. **Transmission** – The resulting ciphertext, together with the record header (`type, version, length`) and the authentication tag, is sent to the peer.
5. **Reception** – The peer reverses the steps, verifies the authentication tag (ensuring integrity and authenticity) and then decrypts to recover the original fragment, which is passed up to the appropriate higher‑level protocol (e.g., HTTP, the TLS Handshake state machine, or an alert handler).

Because each direction uses independent keys, the Record Protocol provides **confidentiality, integrity, and replay protection** (the sequence number guarantees that replayed records will fail authentication).

---

## 3. Relationship Between Handshake and Record Protocols

* **Dependency** – The Record Protocol cannot protect data until the Handshake has supplied the symmetric keys (`client_write_key`, `server_write_key`, MAC/tag keys, IVs).  Conversely, the Handshake itself is *transported* using the Record Protocol, but **unprotected** until the `ChangeCipherSpec` messages.

* **Dual‑use of records** – During the handshake, most messages (ClientHello, ServerHello, etc.) are encapsulated as TLS records with the *null* cipher suite (i.e., no encryption or MAC).  After the `ChangeCipherSpec` – which itself is a special record – all subsequent records, including the final `Finished` messages, are encrypted/authenticated.

* **State transition** – The moment a party sends a `ChangeCipherSpec` it flips a local flag indicating that *future* records must be processed with the newly computed keys.  The peer performs the same transition upon receipt of the peer’s `ChangeCipherSpec`.  This creates a clear boundary between the **handshake phase** (key‑agreement) and the **application data phase** (record protection).

* **Key separation** – The handshake derives *separate* key material for client‑to‑server and server‑to‑client traffic, ensuring that compromise of one direction’s keys does not affect the other.

* **Continuity** – If a session is resumed (via Session Tickets or Session IDs), the handshake can be abbreviated (a “abbreviated handshake”).  The Record Protocol still uses the same framing and protection mechanisms, but the key derivation step re‑uses previously negotiated secrets, demonstrating the tight coupling of the two layers.

---

## 4. High‑Level Summary

1. **TLS Handshake** = *negotiation & key‑material establishment* (authentication, algorithm choice, forward secrecy).
2. **TLS Record Protocol** = *protected transport* (fragmentation, optional compression, authenticated encryption of each record).
3. The Handshake **creates** the secrets that the Record Protocol **uses**, and the Record Protocol **carries** the Handshake messages (initially in the clear, later encrypted).  Together they provide a secure, reliable channel for any application‑layer protocol.

---

*This answer provides a concise yet rigorous description suitable for a university‑level Applied Cryptography exam.*