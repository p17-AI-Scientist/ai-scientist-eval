# Question E — TLS 1.3 Overhaul: Motivation and Enhancements (4 points)

## 1. Why the Overhaul Was Needed

TLS 1.3 (RFC 8446, published August 2018) was not merely an incremental update to TLS 1.2 — it was a **fundamental redesign** of the protocol. This drastic approach was necessary because TLS 1.2 had accumulated years of security vulnerabilities, protocol complexity, and cryptographic debt that could not be fixed with minor patches. The specific problems that drove the overhaul are:

### 1.1 Proliferation of Downgrade and Interoperability Attacks

TLS 1.2 was the target of a series of devastating attacks that exploited its backward-compatibility mechanisms:

- **POODLE (2014)**: Exploits SSL 3.0 CBC padding oracles. Mitigated by disabling SSL 3.0, but the underlying pattern repeated.
- **BEAST (2011)**: Exploits CBC chain dependence; worked around in practice via N-1 splitting.
- **Lucky13 (2013)**: Exploits timing variations in MAC-then-encrypt CBC verification.
- **DROWN (2016)**: Forces TLS connections to use SSL 3.0's EXPORT RSA oracles.
- **FREAK (2015)**: Forces TLS connections to use 40-bit EXPORT RSA key exchange.
- **Logjam (2015)**: Forces TLS connections to use 512-bit EXPORT DH primes.
- **CRIME (2012) / BREACH (2013)**: Exploit TLS record compression to leak secrets (cookies, tokens).

These attacks all exploited one or more of the same design weaknesses: **CBC-mode ciphers**, **MAC-then-encrypt ordering**, **optional compression**, **EXPORT cipher suites**, **static RSA key transport**, and **complex downgrade mechanisms**. Each required a different mitigating extension or configuration change.

### 1.2 The "Kitchen Sink" Problem

Over decades, TLS 1.2 accumulated a vast set of cipher suites, extensions, and optional features:

- **40+ cipher suites** in TLS 1.2, many of which were never widely deployed or had known weaknesses.
- Optional features that introduced attack surfaces: SSL session tickets, renegotiation, compression, export-grade suites.
- Multiple key exchange mechanisms (RSA, DHE, ECDHE, PSK, SRP, GOST, etc.) each with subtle implementation pitfalls.

This complexity made **secure deployment** difficult — administrators had to carefully tune their server configurations to exclude weak suites, and browsers had to implement complex downgrade-defense logic.

### 1.3 Inefficiency of the TLS 1.2 Handshake

The TLS 1.2 handshake is slow, requiring **two round-trips (2-RTT)** for a full handshake and one round-trip (1-RTT) for a session-resumption handshake (using session IDs or session tickets). In terms of real-world performance:

- On a mobile network with 150 ms latency, a 2-RTT TLS handshake adds **300 ms** of connection setup time before any application data can be sent.
- This is especially problematic for HTTP, where many connections are short-lived.

### 1.4 Lack of Built-in Forward Secrecy

TLS 1.2 allows **static RSA key transport**, where the pre-master secret is encrypted directly under the server's public RSA key. This **does not provide forward secrecy**: if the server's long-term RSA private key is compromised, all past recorded sessions can be decrypted. In practice, many servers and clients supported RSA key transport, making this a widespread vulnerability.

### 1.5 Privacy of Client Identity During Handshake

In TLS 1.2, the `ClientHello` is sent in **plaintext**, revealing:
- The server names the client intends to connect to (via SNI).
- The client's preferred cipher suites (which can fingerprint the client's browser and operating system).
- The client's supported groups and signature algorithms.

This leaks significant privacy information, even before encryption begins.

---

## 2. Main Enhancements of TLS 1.3

TLS 1.3 addresses all of the above problems through a comprehensive set of changes. The most impactful enhancements can be grouped into four categories: **cryptographic simplification**, **security improvements**, **performance improvements**, and **privacy improvements**.

### 2.1 Cryptographic Simplification

#### Removal of Deprecated and Weak Primitives

TLS 1.3 removes **all** ciphers that have known practical attacks:

| Removed in TLS 1.3 | Reason for Removal |
|---|---|
| RSA key transport | No forward secrecy; static RSA key breakage compromises all past sessions |
| CBC-mode ciphers | Vulnerable to BEAST, Lucky13, padding oracle attacks |
| RC4 | Statistically biased keystream; known practical breaks |
| 3DES | Sweet32 birthday attack |
| SHA-1 | Collision attacks demonstrated |
| MD5 | Collision attacks; used in MAC and PRF |
| Export cipher suites | Intentionally weak (40-bit, 512-bit) |
| Compression | CRIME/BREACH attacks |
| Static DH | No forward secrecy |
| Renegotiation | Vulnerable to injection attacks |
| ChangeCipherSpec | Protocol confusion; attack surface |

Only **five** cipher suites remain:

| Cipher Suite | Key Exchange | AEAD Cipher | Hash |
|---|---|---|---|
| `TLS_AES_256_GCM_SHA384` | (ec)DHE | AES-256-GCM | SHA-384 |
| `TLS_AES_128_GCM_SHA256` | (ec)DHE | AES-128-GCM | SHA-256 |
| `TLS_CHACHA20_POLY1305_SHA256` | (ec)DHE | ChaCha20-Poly1305 | SHA-256 |
| `TLS_AES_128_CCM_SHA256` | (ec)DHE | AES-128-CCM | SHA-256 |
| `TLS_AES_128_CCM_8_SHA256` | (ec)DHE | AES-128-CCM-8 | SHA-256 |

All remaining suites:
- Use **AEAD encryption** (AES-GCM, ChaCha20-Poly1305, or AES-CCM) — no separate MAC, eliminating MAC-then-encrypt vs. encrypt-then-MAC ordering issues.
- Use **(ec)DHE key exchange** — mandatory perfect forward secrecy.
- Use only **SHA-256 or SHA-384** for the PRF.

#### Mandatory Forward Secrecy

Every TLS 1.3 session uses (ec)DHE key exchange. There is **no static RSA key transport**. This guarantees that compromise of the server's long-term private key cannot decrypt past sessions.

### 2.2 Security Improvements

#### Simplified and Harder-to-Attack Handshake

TLS 1.3 reduces the number of handshake messages and eliminates optional features that introduced vulnerabilities:

| Feature | TLS 1.2 | TLS 1.3 |
|---|---|---|
| Key exchange negotiation | Separate `ServerKeyExchange` message | Integrated into `key_share` extension |
| Certificate verification | `CertificateVerify` after `Certificate` | Same, but transcript is bound throughout |
| Key switching signal | Separate `ChangeCipherSpec` message | Removed from application data path |
| Compression | Optional (attack surface) | Removed entirely |
| Renegotiation | Supported (vulnerable) | Removed; replaced with extended key share |
| Export suites | Supported | Not present |
| CBC ciphers | Supported (vulnerable) | Not present |

#### Stronger Key Derivation via HKDF

TLS 1.3 replaces the MD5/SHA-1-based TLS 1.2 PRF with a **HKDF-based key schedule** that is more modular and provably secure:

$$
\text{HKDF}(salt, ikm, info) = \text{PRK} \parallel \text{OKM}
$$

$$
\text{PRK} = \text{HMAC-Hash}(salt, ikm) \quad \text{(Extract)}
$$

$$
\text{OKM} = \text{HMAC-Hash}(\text{PRK}, \text{info} \parallel \text{info\_len}) \quad \text{(Expand)}
$$

The key derivation is structured into phases:

$$
\text{shared\_secret} \xrightarrow{\text{Extract}} \text{HS} \xrightarrow{\text{Expand}} \text{derived\_secret} \xrightarrow{\text{Expand}} \text{traffic\_secrets}
$$

$$
\text{client\_write\_key} = \text{HKDF-Expand}(\text{derived\_secret}, \text{"key"}, 0)
$$

$$
\text{client\_write\_iv} = \text{HKDF-Expand}(\text{derived\_secret}, \text{"iv"}, 0)
$$

The transcript hash is used throughout to bind every handshake message to every derived key, preventing downgrade and key-confusion attacks.

#### Downgrade Protection

TLS 1.3 introduces the **`supported_versions` extension with a downgrade sentinel**. When a TLS 1.3 client offers TLS 1.3 support but a server responds with TLS 1.2, the handshake transcript implicitly includes a marker called `TLS_1_2_DOWNGRADE_SENTINEL`. This marker is included in the transcript hash that produces the `Finished` messages. If an attacker forces a TLS 1.3 session to fall back to TLS 1.2, the transcript hash will not include the sentinel, and the `Finished` messages will not verify — the session fails.

#### 0-RTT Early Data (with caution)

TLS 1.3 introduces **resumption with 0-RTT** (zero round-trip time) by allowing the client to send application data (called "early data") in its first `ClientHello`, along with a derived early data encryption key. This eliminates the handshake latency entirely for resumed connections.

However, early data is **not replay-protected** by the TLS protocol itself (because the server does not know whether the early data has been replayed). Applications using 0-RTT must ensure that early requests are **idempotent** (safe to repeat), or implement application-level replay protection.

#### Improved Certificate Validation

- **OCSP stapling** is encouraged as a first-class mechanism.
- **Signature algorithm negotiation** is more explicit through the `signature_algorithms` and `signature_algorithms_cert` extensions, reducing ambiguity.

### 2.3 Performance Improvements

#### 1-RTT Full Handshake

The most significant performance improvement is the reduction of the full handshake from **2-RTT to 1-RTT**. In TLS 1.2, the server must wait to receive the client's `ClientHello` before sending its `ServerHello` (because it must select the cipher suite). In TLS 1.3, the client **pre-sends its key exchange parameters** in the `key_share` extension of `ClientHello`, so the server can begin computing the shared secret immediately upon receiving `ClientHello`:

```
TLS 1.2 Handshake (2-RTT):
  Client                          Server
   |--- ClientHello ------------->|
   |<-- ServerHello + Certificate |
   |<-- ServerKeyExchange + ...   |
   |<-- ServerHelloDone ----------|
   |--- ClientKeyExchange + ... -->|
   |--- ChangeCipherSpec -------->|
   |--- Finished ---------------->|
   |<-- ChangeCipherSpec ---------|
   |<-- Finished -----------------|

TLS 1.3 Handshake (1-RTT):
  Client                          Server
   |--- ClientHello + key_share ->|
   |<-- ServerHello + key_share --|
   |<-- EncryptedExtensions ------|
   |<-- Certificate + Verify ----|
   |<-- Finished -----------------|
   |--- EncryptedExtensions ------|
   |--- Certificate + Verify ----|
   |--- Finished ---------------->|
   |<-- Application data ---------|
```

The client can send the first application data record in its `Finished` message (which is the first 1-RTT encrypted message from the client).

#### Enhanced 0-RTT

For **resumed connections**, TLS 1.3 supports 0-RTT: the client includes early data in the initial `ClientHello`, and the server can process it immediately upon receipt. This means **zero round-trips** for resumed connections.

This is achieved by using the PSK (pre-shared key) mode of the TLS 1.3 key schedule, where the session ticket from a previous 1-RTT or 2-RTT handshake serves as a pre-shared key for deriving early data encryption keys.

#### Reduced Code Complexity

By eliminating CBC ciphers, compression, renegotiation, export suites, and multiple key exchange mechanisms, TLS 13 significantly reduces the code base that developers must implement and maintain, reducing the chance of implementation bugs.

### 2.4 Privacy Improvements

#### Encrypted ServerHello Extensions

In TLS 1.2, the server's extensions (`ServerHello`, `ServerKeyExchange`, `CertificateRequest`, `ServerHelloDone`) are sent in plaintext, revealing the server's selected parameters, cipher suite, and any client authentication requests.

In TLS 1.3, **all handshake messages after `ServerHello` are encrypted**, including:
- `EncryptedExtensions` (extensions like ALPN, server name)
- `Certificate`
- `CertificateVerify`
- `Finished`

This means that an eavesdropper observing the handshake can see only `ClientHello` and `ServerHello`, but cannot see which cipher suite the server selected (beyond inferring from the `key_share`), what ALPN protocol was agreed upon, or whether client authentication was required.

#### Privacy of Client Identity (ECH)

Although not part of the core TLS 1.3 specification (ECH is an extension, RFC 8446), the protocol was designed to **support Encrypted ClientHello** as a future enhancement. ECH encrypts the `ClientHello` to prevent network observers from learning:
- The SNI (Server Name Indication) — i.e., which website the client is visiting.
- The client's cipher suite preferences — i.e., the client's software fingerprint.
- The client's supported groups and signature algorithms.

ECH is especially valuable in hostile network environments (e.g., untrusted Wi-Fi, government surveillance) where SNI is used for censorship and tracking.

#### Reduced SNI Exposure

Because all handshake data after `ServerHello` is encrypted, even the server's certificate and its contained SANs (Subject Alternative Names) are hidden from passive observers. This prevents network-level fingerprinting of the server's identity and certificate type.

---

## 3. Comparison Summary

| Property | TLS 1.2 | TLS 1.3 | Improvement |
|---|---|---|---|
| **Full handshake RTTs** | 2 | **1** | 50% reduction in handshake latency |
| **Resumption RTTs** | 1 (with tickets) | **0** (0-RTT, with caveats) | Zero latency for resumed connections |
| **Cipher suites** | 40+ (many broken) | **5** (all strong) | Simplified deployment, eliminated weak suites |
| **Key exchange** | RSA, DHE, ECDHE, PSK, ... | **(ec)DHE only** | Mandatory forward secrecy |
| **Encryption** | CBC, GCM, CCM, ChaCha20 | **AEAD only** | Eliminates MAC-then-encrypt / encrypt-then-MAC debate |
| **Compression** | Optional | **Removed** | Eliminates CRIME/BREACH |
| **Export suites** | Supported | **Not present** | Eliminates downgrade attacks |
| **ChangeCipherSpec** | Separate message | **Removed from app path** | Eliminates protocol confusion |
| **Renegotiation** | Supported | **Removed** | Eliminates injection attacks |
| **Encrypted handshakes** | Only resumption | **All after ServerHello** | Privacy of client/server identity |
| **Key derivation** | MD5+SHA-1 PRF | **HKDF (SHA-256/384)** | Simpler, provably secure |
| **Downgrade protection** | Weak | **Downgrade sentinel in transcript** | Active downgrade detectable |

---

## 4. Design Philosophy of TLS 1.3

The TLS 1.3 designers adopted a **"conservative and minimal"** philosophy:

1. **Remove, don't patch**: Rather than trying to secure CBC-mode ciphers (as with encrypt-then-MAC), remove them entirely.
2. **Minimize the set of options**: Fewer cipher suites, fewer extensions, fewer message types. This reduces both attack surface and implementation complexity.
3. **Encrypt the handshake**: Protect client privacy by encrypting everything except the very first two messages.
4. **Prioritize performance**: 1-RTT full handshake and 0-RTT resumption reflect the modern Internet's sensitivity to latency.
5. **Mandatory forward secrecy**: No static key transport — every session derives its own ephemeral keys.

---

## 5. Limitations and Trade-offs

It is worth noting that TLS 1.3 also introduced some trade-offs:

- **0-RTT replay vulnerability**: Early data can be replayed by a network attacker. Applications must handle this (idempotency or application-level replay protection).
- **Reduced configurability**: Only five cipher suites means less flexibility for organizations with specific requirements (e.g., custom CCM usage, PSK-only deployments). However, PSK mode is still supported via the `psk_key_exchange_modes` extension.
- **Interoperability challenges**: Servers that wish to support both TLS 1.3 and TLS 1.2 clients must implement both, and the mixed-mode negotiation can introduce subtle bugs.
- **Encrypted ServerHello limits server control**: The server cannot signal its certificate requirements or ALPN choice in plaintext, which may complicate diagnostic tooling (e.g., `s_client` must decrypt to see these fields).

Despite these trade-offs, the security, privacy, and performance benefits of TLS 1.3 far outweigh its limitations, and the protocol is rapidly becoming the dominant choice across the Internet.
