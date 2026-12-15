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

## Earlier part 5

## Question E (4 points)

TLS 1.3 represents a major overhaul of the TLS protocol. Explain why this overhaul was needed and describe the main enhancements of TLS 1.3 as compared to earlier versions of the protocol.

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 5

# Question E – TLS 1.3 Overhaul (4 points)

**Why a major overhaul was needed?**

1. **Performance bottlenecks in TLS 1.2** – a full handshake required two round‑trips (RTTs) before any application data could be sent. For high‑latency networks this added noticeable latency, especially for short‑lived connections such as HTTPS requests for web pages.
2. **Complex and error‑prone state machine** – TLS 1.2 accumulated many extensions, optional cipher suites and legacy fallback mechanisms (e.g., RSA key‑exchange, static Diffie‑Hellman). Implementations often mishandled edge cases, leading to interoperability problems and security vulnerabilities (e.g., the “Lucky 13” padding oracle).
3. **Cryptographic agility** – the protocol still allowed weak primitives (CBC‑mode ciphers, SHA‑1, RSA‑based key‑exchange). Deprecating them required a redesign rather than piecemeal removal.
4. **Simplify security analysis** – the large attack surface made formal verification difficult. A cleaner design enables rigorous proofs of properties such as forward secrecy and post‑handshake authentication.
5. **Support modern usage patterns** – HTTP/2, QUIC, and pervasive mobile traffic demand reduced latency and minimal handshake state.

Collectively, these pressures justified a *clean‑sheet* redesign rather than incremental patches.

---

**Main enhancements of TLS 1.3 compared with TLS 1.2**

| Area | TLS 1.2 (legacy) | TLS 1.3 (new) | Impact |
|------|------------------|--------------|--------|
| **Handshake latency** | 2 RTTs for full handshake; 1 RTT for session resumption (via session tickets). | 1 RTT for full handshake; 0‑RTT data possible with early data (only if server permits). | Reduces connection setup time, improving page load and API latency. |
| **Key‑exchange** | Multiple options: RSA, DH (static), DHE, ECDHE; many lacked forward secrecy. | Mandatory (EC)DHE; RSA key‑exchange removed. All connections provide forward secrecy by default. | Guarantees that compromise of long‑term private keys does not expose past session keys. |
| **Cipher suite structure** | `key‑exchange | authentication | bulk‑cipher | MAC`. Many combos, including weak MACs (HMAC‑MD5) and block‑cipher modes (CBC) with padding. | `AEAD`‑only suites: `TLS_AES_128_GCM_SHA256`, `TLS_AES_256_GCM_SHA384`, `TLS_CHACHA20_POLY1305_SHA256`. No separate MAC, no CBC. | Simplifies implementation and prevents padding‑oracle attacks. |
| **Record layer** | Separate MAC and encryption; explicit IV per record; optional compression. | AEAD encrypt‑then‑MAC; implicit per‑handshake IV; no compression (compression removed to avoid CRIME/BREACH). | Reduces side‑channel leakage and implementation complexity. |
| **Zero‑RTT (early data)** | Not defined. | Optional 0‑RTT data after a resumed session ticket. | Enables faster start‑up for repeat connections, at the cost of replay‑attack considerations (mitigated by application logic). |
| **Post‑handshake authentication** | Client authentication must be performed during the handshake, incurring another RTT. | Server can request client authentication *after* the handshake (POST‑HANDSHAKE AUTH). | Allows opportunistic client auth without extra latency when not needed. |
| **Session resumption** | Session IDs and session tickets, both still use full handshake state. | Stateless tickets only; tickets contain encrypted session parameters, eliminating server‑side state. | Simplifies server scaling and improves privacy. |
| **Version signalling** | Version field in each record; clients had to fallback to older versions (downgrade attacks). | Version field fixed to TLS 1.3 for post‑handshake records; initial handshake includes a *supported‑versions* extension; downgrade signalling added to detect version‑downgrade attempts. | Prevents downgrade attacks (e.g., POODLE, Logjam). |
| **Simplified state machine** | ~30 handshake messages, many optional extensions. | Only 5‑6 core messages (`ClientHello`, `ServerHello`, `EncryptedExtensions`, `Certificate*`, `Finished`). All extensions are optional and clearly defined. | Easier to implement correctly and to formally verify. |
| **Cryptographic hash** | SHA‑1 still permitted for signatures. | SHA‑256 minimum for signatures; SHA‑384 for certain suites. | Removes reliance on broken hash functions. |
| **Encrypted SNI (future)** | SNI plaintext in ClientHello. | Draft extensions allow encrypting SNI; not mandatory in the base spec but the protocol removed unnecessary clear‑text fields. | Improves privacy of the server name.

---

### Summary
TLS 1.3 was introduced because TLS 1.2’s layered, backwards‑compatible design had become a performance liability and a security liability. By **forcing forward‑secret key exchange**, **eliminating insecure cipher suites**, **reducing the handshake to a single RTT (or zero‑RTT when possible)**, and **streamlining the state machine**, TLS 1.3 delivers both faster connections and a smaller, easier‑to‑audit attack surface. The protocol also adds modern conveniences such as post‑handshake client authentication and stateless session tickets, while explicitly defending against downgrade attacks. These enhancements collectively make TLS 1.3 the preferred secure transport for contemporary Internet applications.
