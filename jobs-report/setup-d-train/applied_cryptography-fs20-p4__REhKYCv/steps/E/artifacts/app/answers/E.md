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
