# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

## Question B (4 points)

Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# TLS Handshake and TLS Record Protocols

## 1. High‑level view of the **TLS Handshake**

The TLS handshake is a **negotiation protocol** that runs over the TLS Record layer. Its purpose is to:

1. **Authenticate the server (and optionally the client).**
2. **Agree on a set of cryptographic parameters** (cipher suite, version, compression, etc.).
3. **Derive shared secret keys** that will protect subsequent traffic.

A typical full‑handshake (TLS 1.2/1.3 style) proceeds as follows (the exact message list varies with the protocol version, but the logical phases are the same):

| Phase | Main Messages (client → server) | Main Messages (server → client) |
|------|----------------------------------|----------------------------------|
| **Hello** | `ClientHello` – lists supported versions, cipher suites, compression methods, random nonce, and optional extensions (e.g., SNI, ALPN). | `ServerHello` – selects version, cipher suite, compression, sends its own random nonce and extensions. |
| **Key‑exchange / Authentication** | *(optional)* `ClientKeyExchange` (or `KeyShare` in TLS 1.3) – sends client’s contribution to the key‑exchange. | `ServerCertificate` – server’s X.509 certificate chain. <br> `ServerKeyExchange` – (if required) parameters for Diffie‑Hellman/ECDHE. <br> `CertificateRequest` – (optional) asks for a client certificate. |
| **Certificate verification** | `Certificate` – client certificate (if requested).<br>`CertificateVerify` – proof of possession of the private key. | `ServerHelloDone` – indicates the server has finished its part of the handshake. |
| **Finished** | `ChangeCipherSpec` – tells the server to switch to the newly negotiated keys. <br> `Finished` – MAC of the entire handshake transcript using the new keys (protects against tampering). | `ChangeCipherSpec` – client‑side analogue. <br> `Finished` – server’s MAC of the transcript. |

After the two `Finished` messages are verified, both parties use the **derived symmetric keys** (encryption, MAC, and IV) for all further communication.

### Key‑Derivation Sketch (TLS 1.2 example)
```
master_secret = PRF(pre_master_secret, "master secret", ClientHello.random || ServerHello.random)
key_block    = PRF(master_secret, "key expansion", ServerHello.random || ClientHello.random)
```
The `key_block` is split into MAC keys, encryption keys, and IVs for each direction.

## 2. High‑level view of the **TLS Record Protocol**

The Record layer is the **transport encapsulation** used for **all** TLS traffic – handshake, alerts, change‑cipher‑spec, and application data. Its responsibilities are:

1. **Fragmentation** – split a higher‑level message into 2⁴–byte (max) records.
2. **Optional compression** – (rarely used today) applies a lossless compressor to the fragment.
3. **Message authentication** – compute a MAC (or AEAD tag) over the fragment, sequence number, type, and length.
4. **Encryption** – encrypt the MAC‑appended data with the negotiated symmetric cipher.
5. **Sequencing** – prepend a 5‑byte header containing:
   - Content type (`handshake`, `alert`, `application_data`, `change_cipher_spec`).
   - Protocol version.
   - Length of the encrypted fragment.

A record therefore looks like:
```
+-----------------+------------------+-------------------+
| Content Type (1) | Version (2) | Length (2) |
+-----------------+------------------+-------------------+
| Encrypted fragment (0‑2^14‑1 bytes) |
+---------------------------------------+
```
The encrypted fragment is `[plaintext || MAC]` for CBC/HMAC suites or a single AEAD ciphertext for modern suites (e.g., AES‑GCM, ChaCha20‑Poly1305).

## 3. Relationship between Handshake and Record Protocols

* The **handshake messages themselves are carried as TLS records** of type `handshake`.  Early in the exchange the record layer uses *null* (no encryption, no MAC) because keys have not yet been derived.
* Once both sides have sent a `ChangeCipherSpec` and the first `Finished` message is processed, the record layer **switches to the newly negotiated cipher suite**.  From that point on, **all records** (including further handshake messages if a renegotiation occurs) are protected with the fresh keys.
* The **record layer provides reliability and confidentiality** for the handshake, ensuring that an attacker cannot tamper with the negotiation without detection (the MAC/tag on each record would fail).  Conversely, the **handshake supplies the cryptographic material** (keys, algorithms) that the record layer needs to perform its protection.
* In TLS 1.3 the handshake is **integrated into the record layer** more tightly: most handshake messages are encrypted with keys derived from an early handshake secret; the whole exchange after the first `ServerHello` is already protected, eliminating the clear‑text `ChangeCipherSpec` step.

### Summary
* **Handshake** = *“agree on security parameters and produce keys”.*
* **Record protocol** = *“wrap any TLS payload (including handshake payload) with those parameters”.*
* The two layers are interdependent: the handshake creates the keys that the record layer needs, while the record layer securely transports the handshake itself.

---
*Prepared for the exam question B (4 points).*
