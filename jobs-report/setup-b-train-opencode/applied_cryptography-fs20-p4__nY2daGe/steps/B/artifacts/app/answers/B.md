# Problem 4 – Question B

**Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.**

---

## 1. Overview of TLS Architecture

TLS is split into two logically independent layers:

1. **Handshake Protocol** – a *control* protocol that runs at the beginning of a connection (and during renegotiation or session‑resumption).  Its purpose is to negotiate all cryptographic parameters, authenticate the peers, and derive the shared *master secret* and subsequent *session keys*.
2. **Record Protocol** – a *data* protocol that transports all application data after the handshake.  It provides confidentiality, integrity, and optional replay protection for each transmitted record using the keys established by the handshake.

The two layers interact only through the key material: the handshake **outputs** the keys, the record protocol **consumes** them.  Once the handshake completes, the record layer takes over and the handshake messages themselves are also carried inside records (except for the initial `ClientHello` which can be sent in clear).

---

## 2. TLS Handshake – High‑Level Steps

The handshake consists of a sequence of *messages* exchanged between the *client* and *server*.  The exact sequence depends on the chosen cipher‑suite (e.g., RSA, DHE, ECDHE, PSK).  Below is a canonical flow for the widely‑used **ECDHE‑RSA** suite (TLS 1.2) and a similar flow for TLS 1.3 which collapses many steps.

### 2.1. Classic (TLS 1.2) ECDHE‑RSA Handshake

| # | Message | Sender | Purpose |
|---|---------|--------|---------|
| 1 | **ClientHello** | Client | Advertises supported TLS version, cipher‑suites, compression methods, a 32‑byte `client_random`, and optional extensions (e.g., SNI, ALPN, supported groups). |
| 2 | **ServerHello** | Server | Chooses protocol version, cipher‑suite, compression method, sends a 32‑byte `server_random`, and may include extensions (e.g., server name echo, key‑share for TLS 1.3). |
| 3 | **Certificate** | Server | Sends its X.509 certificate chain proving possession of the private key corresponding to the public key used for signing. |
| 4 | **ServerKeyExchange** (for DH/ECDHE) | Server | Supplies the server’s DH/ECDH parameters (curve ID, public point) and a signature over these parameters plus the two randoms. |
| 5 | **CertificateRequest** (optional) | Server | Requests a client certificate for mutual authentication. |
| 6 | **ServerHelloDone** | Server | Indicates end of the server’s initial handshake messages. |
| 7 | **Certificate** (optional) | Client | Sends client’s certificate if requested. |
| 8 | **ClientKeyExchange** | Client | Sends the client’s DH/ECDH public value.  For RSA key‑exchange the client would instead send a *pre‑master secret* encrypted with the server’s RSA public key. |
| 9 | **CertificateVerify** (optional) | Client | Proves possession of the private key corresponding to the client certificate by signing a hash of all handshake messages so far. |
|10| **ChangeCipherSpec** | Both | A legacy single‑byte message (`0x01`) indicating that subsequent records will be protected with the newly derived keys. |
|11| **Finished** | Both | The first protected record; it contains a MAC/Hash of the entire handshake transcript (using the newly negotiated MAC key).  Successful verification guarantees that the handshake has not been tampered with. |

After the `Finished` messages are exchanged, the handshake is complete.  Both parties now share:

- **master_secret** = PRF(pre‑master_secret, "master secret", client_random ‖ server_random)
- From the master secret, a set of symmetric keys is derived (client‑write‑MAC, server‑write‑MAC, client‑write‑key, server‑write‑key, IVs) via the TLS key‑expansion function.

### 2.2. TLS 1.3 Handshake (condensed)

TLS 1.3 eliminates many of the above messages and introduces *early data* and *0‑RTT*.  The high‑level flow is:

1. **ClientHello** (contains supported groups, key‑share, and optionally a `pre_shared_key` for resumption).
2. **ServerHello** (selects a key‑share, possibly sends a `pre_shared_key` acceptance).
3. **EncryptedExtensions** – server‑only extensions (e.g., ALPN).
4. **Certificate** + **CertificateVerify** (server only; client certificate optional).
5. **Finished** (both sides).

All traffic after the ServerHello is already encrypted because the shared secret is derived from the Diffie‑Hellman key‑share immediately.

### 2.3. Key Derivation Summary

- **Pre‑master secret** is derived from the key‑exchange method (DH secret, RSA‑encrypted secret, PSK, etc.).
- **Master secret** = `PRF(pre_master_secret, "master secret", client_random || server_random)` (TLS 1.2) or a similar HKDF step in TLS 1.3.
- **Key block** = `PRF(master_secret, "key expansion", server_random || client_random)` → yields MAC keys, encryption keys, and IVs.

---

## 3. TLS Record Protocol – High‑Level Operations

The Record Protocol is the *carrier* for all TLS messages (handshake, alert, change‑cipher‑spec) and for application data.

### 3.1. Record Structure

Each TLS record consists of:

```
struct {
    ContentType   uint8   // 0x14 alert, 0x15 handshake, 0x16 application_data, 0x17 change_cipher_spec, 0x18 heartbeat
    Version       uint16  // negotiated TLS version
    Length        uint16  // length of the encrypted fragment (0‑16 383 bytes)
    Fragment      opaque  // encrypted + MAC/AEAD tag (if any)
} TLSPlaintext;
```

When a record is *protected* (after the `ChangeCipherSpec`), the fragment is processed as follows (TLS 1.2 example):

1. **Fragmentation** – Application data is split into blocks ≤ 16 KB.
2. **MAC** – Compute HMAC over `seq_num || ContentType || Version || Length || fragment`.  The MAC is appended.
3. **Encryption** – Encrypt the concatenated plaintext+MAC with the negotiated symmetric cipher (CBC, GCM, etc.).
4. **Explicit IV / Nonce** – For CBC a random IV is prefixed; for AEAD the nonce incorporates the sequence number.
5. **Sequence Number** – A 64‑bit counter, unique per direction, is incremented after each record and is *not* transmitted; it is included in MAC/AEAD computation to provide replay protection.

In TLS 1.3 the MAC and encryption are fused into an **AEAD** operation (e.g., AES‑GCM).  The record header is still transmitted in clear, but the ciphertext includes the authentication tag.

### 3.2. Record Processing Flow

- **Sender side:**
  1. Take the plaintext (handshake message, alert, or application data).
  2. Apply the cryptographic transformation using the *write* keys for the sending direction.
  3. Emit the resulting `TLSCiphertext` record on the underlying transport (TCP).

- **Receiver side:**
  1. Read the record header, verify the length.
  2. Decrypt the ciphertext with the *read* keys for that direction.
  3. Verify the MAC/tag; if it fails, raise a *decrypt_error* alert and abort.
  4. Deliver the recovered plaintext to the higher‑level TLS state machine (e.g., handshake parser or application layer).

---

## 4. Relationship Between Handshake and Record Protocols

1. **Bootstrapping:** The handshake is itself *carried* inside the Record Protocol.  Early in the exchange the records are *unencrypted* (the `client_random`, `client_hello`, etc.) because no keys have yet been derived.  Once the `ChangeCipherSpec` (TLS 1.2) or the first `ServerHello` (TLS 1.3) is processed, subsequent handshake messages are encrypted using the keys derived from the handshake.

2. **Key Derivation Dependency:** The handshake *outputs* the master secret and the expanded key material.  The record layer *consumes* this material to create the symmetric keys (`client_write_key`, `server_write_key`, `client_write_MAC`, `server_write_MAC`) that protect all future records.

3. **State Transition:** After the final `Finished` record is validated, both peers transition from the *handshake state* to the *application data state*.  At this point the record protocol is used exclusively for `application_data` records; any further handshake messages (e.g., renegotiation, post‑handshake authentication) cause a temporary transition back to handshake mode, again using the already‑established keys.

4. **Error Handling:** Alerts (a distinct content type) are also sent via the Record Protocol.  If an alert is generated during the handshake (e.g., `bad_certificate`), it is wrapped in a record and sent immediately, halting the handshake.

5. **Sequence Numbers & Freshness:** Both layers share the same per‑direction sequence counter, guaranteeing that replayed records – whether they are handshake or application – are detected.

---

## 5. Summary

- The **TLS Handshake** is a negotiation and key‑exchange protocol that authenticates the participants, selects cryptographic algorithms, and derives the symmetric keys (master secret → key block).
- The **TLS Record Protocol** is a generic, chunk‑oriented transport that provides confidentiality, integrity, and replay protection for any payload (handshake, alert, or application data) using the keys supplied by the handshake.
- The two protocols are tightly coupled: the handshake runs *inside* the record layer and *produces* the keys that the record layer subsequently uses.  After the handshake finishes, the record protocol alone carries the protected application traffic.

Understanding this layering clarifies why TLS can transparently protect arbitrary application protocols (HTTP, SMTP, etc.) while still offering strong, renegotiable security guarantees.
