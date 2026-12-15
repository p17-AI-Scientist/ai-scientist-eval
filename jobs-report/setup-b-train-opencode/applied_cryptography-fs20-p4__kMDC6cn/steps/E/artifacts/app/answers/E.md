# Question E – TLS 1.3: Rationale and Main Enhancements

## 1. Why the Overhaul Was Needed

TLS 1.3 (defined in RFC 8446, published August 2018) represents the first complete redesign of the TLS handshake in the protocol's history. The overhaul was driven by the accumulated security, performance, and complexity problems that had emerged over two decades of TLS deployment (since SSL 2.0 in 1995, TLS 1.0 in 1999, and TLS 1.2 in 2008).

### 1.1. Accumulation of Vulnerabilities

TLS 1.2 and earlier versions had become **additively fragile** — each new vulnerability was mitigated by adding new extensions, workarounds, or protocol features rather than addressing root causes:

- **POODLE** (CVE-2014-3566): SSL 3.0 CBC padding oracle attack.
- **BEAST** (CVE-2011-3389): TLS CBC mode chosen-plaintext attack.
- **Lucky 13** (CVE-2013-0169): CBC timing attack.
- **CRIME** and **BREACH**: Compression-based side-channel attacks (SSL/TLS compression).
- **FREAK** (CVE-2015-0204) and **Logjam** (CVE-2015-4000): Attacks on weak key exchange.
- **Sweet32** (CVE-2016-2183): Birthday attack on 64-bit block ciphers (3DES).

Each fix was a band-aid on a fundamentally fragile design that relied on CBC-mode encryption. The number of attack vectors grew because TLS 1.2 retained features that were historically necessary but later proven insecure, and each extension (e.g., renegotiation, compression, session tickets, export ciphers) introduced new attack surfaces.

### 1.2. Complexity and Interoperability Problems

TLS 1.2 had **dozens of optional extensions** (approximately 60 extensions defined as of TLS 1.3), multiple mutually incompatible ways to achieve the same goal, and many backwards-compatibility features. This complexity led to:

- **Implementation errors**: Every complex code path is a potential bug. Major implementations (OpenSSL, GnuTLS, BoringSSL) consistently shipped with vulnerabilities.
- **Interoperability issues**: Different servers and clients negotiated different cipher suites and extensions, leading to inconsistent security postures.
- **Configuration headaches**: Administrators had to manually disable weak ciphers, export suites, and insecure extensions, and many failed to do so.

### 1.3. Performance: The Round-Trip Cost

TLS 1.2 required **one full round trip** (2-RTT) to complete the handshake before application data could be sent:

```
Client → Server: ClientHello
Server → Client: ServerHello, Certificate, ServerKeyExchange, ServerHelloDone
Client → Server: ClientKeyExchange, ChangeCipherSpec, Finished, [Application Data]
```

Even with session resumption (reducing to 1-RTT), the first connection always incurred 2-RTT latency. For latency-sensitive applications (web page loading, API calls), this round-trip delay is significant — on high-latency networks (mobile, cross-continental), each RTT adds 50–300 ms. TLS 1.3 reduces this to **1-RTT for full handshakes** and **0-RTT for resumption**, a substantial improvement.

### 1.4. Forward Secrecy Was Optional

In TLS 1.2, ephemeral key exchange (DHE, ECDHE) was **optional**. Many servers defaulted to RSA key transport, which does not provide forward secrecy. This meant that if a server's long-term private key was ever compromised, all previously recorded TLS sessions could be decrypted.

---

## 2. Main Enhancements in TLS 1.3

### 2.1. Handshake Simplification and Hardening

#### a. Cipher Suite Reduction

TLS 1.2 supported roughly 70 cipher suites; TLS 1.3 reduces this to **five mandatory cipher suites**:

| Cipher Suite | AEAD Cipher | Hash (PRF) |
|---|---|---|
| `TLS_AES_128_GCM_SHA256` | AES-128-GCM | SHA256 |
| `TLS_AES_256_GCM_SHA384` | AES-256-GCM | SHA384 |
| `TLS_CHACHA20_POLY1305_SHA256` | ChaCha20-Poly1305 | SHA256 |
| `TLS_AES_128_CCM_SHA256` | AES-128-CCM | SHA256 |
| `TLS_AES_128_CCM_8_SHA256` | AES-128-CCM (8-byte tag) | SHA256 |

All TLS 1.3 cipher suites use **AEAD encryption** (Authenticated Encryption with Associated Data). CBC-mode ciphers, RC4, 3DES, DES, MD5, SHA1 (for MAC), and any non-AEAD cipher are completely removed.

#### b. Key Exchange and Authentication Separated from Cipher Suites

In TLS 1.2, the cipher suite name encoded the key exchange algorithm, authentication algorithm, bulk encryption algorithm, and MAC algorithm. In TLS 1.3, the cipher suite only specifies the AEAD cipher and the PRF hash. Key exchange groups and signature algorithms are negotiated via **separate extensions**:

- `supported_groups`: Specifies acceptable DH/ECDH groups (e.g., secp256r1, secp384r1, x25519).
- `signature_algorithms`: Specifies acceptable signature algorithms (e.g., ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256).
- `supported_signature_algorithms_cert`: Specifies acceptable signature algorithms for certificate chains.

This separation allows the key exchange and authentication to evolve independently from the data encryption algorithms.

#### c. Mandatory Forward Secrecy

**All TLS 1.3 handshakes use ephemeral key exchange (ECDHE or DHE).** The `RSA` key transport cipher suites are completely removed. There is no way to establish a TLS 1.3 session without forward secrecy. This is a profound security improvement: server private key compromise can no longer retroactively decrypt recorded sessions.

---

### 2.2. Handshake Performance: 1-RTT Full Handshake and 0-RTT Resumption

#### a. 1-RTT Full Handshake

TLS 1.3 redesigned the handshake so that the client can send its key exchange data and application data in the same flight as the `ClientHello`:

```
Client → Server: ClientHello [with key_share], [Application Data (encrypted)]
Server → Client: ServerHello, EncryptedExtensions, Certificate, ..., Finished
Client → Server: Application Data (encrypted)
```

The client sends its `key_share` extension (containing its ECDHE public key) in the `ClientHello`, and the server responds with its key share in the `ServerHello`. The client can then immediately compute the handshake keys and send encrypted application data in the same message. This reduces the handshake from 2-RTT to **1-RTT for full handshakes**.

#### b. 0-RTT Early Data (Resumption)

For connections resuming a previous session, TLS 1.3 supports **0-RTT resumption**. When the client reconnects, it includes a **pre-shared key (PSK)** derived from the previous session's master secret, along with **early data** (application data sent in the `ClientHello`):

```
Client → Server: ClientHello [with PSK, key_share], Early Data (application data, encrypted with session ticket key)
Server → Client: ServerHello, Finished
Client → Server: [Application Data]
```

The server can process the early data immediately upon receiving the `ClientHello`, without waiting for the handshake to complete. This eliminates the round-trip entirely for resumed connections.

**Security note on 0-RTT:** Early data is **replayable** by an intermediary who records the `ClientHello`. TLS 1.3 mandates that servers must treat 0-RTT data as potentially replayed, and application-layer protections (idempotency tokens, one-time-use nonces) must be employed by the application if it sends sensitive data in early data.

---

### 2.3. Removal of Insecure Features

TLS 1.3 removes a large number of features from TLS 1.2 because they were either broken, unnecessary, or contributed to protocol complexity:

| Removed Feature | Reason |
|---|---|
| **Static RSA key transport** | No forward secrecy; vulnerable to FREAK. |
| **CBC-mode ciphers** | Vulnerable to BEAST, Lucky 13, padding oracle attacks. |
| **Compression** | Vulnerable to CRIME, BREACH. |
| **Export cipher suites** | 40-bit keys trivially breakable (FREAK, Logjam). |
| **Static DH key exchange** | No forward secrecy. |
| **Unencrypted renegotiation** | Vulnerable to client-side injection attacks. |
| **ChangeCipherSpec** | Retained in TLS 1.3 only for compatibility with middleboxes; has no security function. |
| **Session IDs** | Replaced by session tickets and PSKs. |
| **Certificate request types** | Simplified to reduce complexity. |
| **Compress-and-encrypt** | Removed to prevent compression-based attacks. |
| **RC4, DES, 3DES, SEED, IDEA, Camellia, CAST** | All broken or weak. |

This "subtractive design" approach — removing everything except what is provably secure and useful — is one of the most philosophically significant aspects of TLS 1.3.

---

### 2.4. Encrypting More of the Handshake

In TLS 1.2, most handshake messages were sent in the clear (unencrypted). Only the `Finished` message and all subsequent records were encrypted. This meant that the following were visible to an eavesdropper:

- Server's certificate (revealing the server's identity and public key)
- Server's key exchange parameters
- The selected cipher suite
- Server's signature on the handshake

TLS 1.3 encrypts **all handshake messages after the ServerHello**, including:

- `EncryptedExtensions` (previously unencrypted `Extensions`)
- `Certificate` (server's certificate, now encrypted)
- `CertificateVerify` (signature over handshake, now encrypted)
- `Finished`

The only unencrypted handshake messages are `ClientHello` and `ServerHello` (plus the `ChangeCipherSpec` record, which is kept for middlebox compatibility but carries no security meaning).

**Security benefit:** Encrypting the handshake messages protects the server's certificate and the negotiated cryptographic parameters from passive observers. This prevents an eavesdropper from determining which server a client is contacting (a privacy enhancement) and from fingerprinting the server's configuration.

**Privacy benefit:** This is particularly important for users in authoritarian regimes or on untrusted networks who wish to conceal which services they are accessing. It also prevents network observers from classifying encrypted traffic by the TLS parameters.

**Limitation:** The `ClientHello` (including SNI — Server Name Indication) remains unencrypted, so the server being contacted is still visible unless the client uses Encrypted SNI (ESNI, now called ECH — Encrypted Client Hello, defined in RFC 9001, which is an optional extension to TLS 1.3).

---

### 2.5. Key Derivation: HKDF-Based

TLS 1.2 used a custom PRF (Pseudorandom Function) based on MD5 and SHA-1 for key derivation. TLS 1.3 replaces this with a modern, well-studied construction: **HKDF** (HMAC-based Extract-and-Expand Key Derivation Function, defined in RFC 5869), which is based on HMAC and a single hash function (the one specified in the cipher suite).

The key derivation in TLS 1.3 follows this structure:

```
derived_secret = HKDF-Extract(salt, input_keying_material)
secret = HKDF-Expand-Label(derived_secret, "derived", ..., hash_len)
```

The handshake key derivation uses a **hash-based key schedule**:

1. **Derive-Secret**: Extracts and expands keys using HKDF.
2. **HKDF-Expand-Label**: A specialized function that incorporates the handshake context (label, handshake transcript hash) into key derivation.
3. **Handshake transcript**: All handshake messages are hashed and accumulated into a transcript hash, which is used as input to the Finished message verification, ensuring that any modification to the handshake is detectable.

This design is simpler, more modular, and based on well-analyzed cryptographic primitives.

---

### 2.6. Simplified Alert Protocol and Connection Termination

TLS 1.2 had an elaborate alert protocol with numerous alert types (close_notify, unexpected_message, bad_record_mac, decryption_failed, certificate_expired, certificate_revoked, certificate_unknown, etc.). TLS 1.3 simplifies alerts to just a few categories:

- **Warning alerts**: e.g., `unexpected_message` (TLS 1.3 does not use close_notify; the transport layer indicates end-of-connection).
- **Fatal alerts**: e.g., `decode_error`, `bad_certificate`, `illegal_parameter`, `unknown_ca`, `bad_key_share`, `unsupported_extension`, `handshake_failure`.

Additionally, TLS 1.3 eliminates the `close_notify` alert, because the underlying transport (TCP) already provides a reliable indication of connection closure. A TCP FIN/RST is sufficient.

---

### 2.7. Improved Key Update Mechanism

TLS 1.3 introduces a **KeyUpdate** message, allowing either party to request a key update mid-connection without performing a full handshake. This is useful for:

- **Forward secrecy guarantees**: Regularly updating keys limits the amount of data encrypted under a single key, reducing the impact of a future key compromise.
- **Compliance**: Some regulations (e.g., FIPS 140-2) require periodic key rotation.
- **Protocol flexibility**: Enables session resumption from an active session without renegotiation.

---

### 2.8. Reduction of Extension Complexity

TLS 1.2 had extensions that served no clear security purpose and were frequently misconfigured:

- **Renegotiation**: Unencrypted renegotiation allowed clients to inject data before the server's handshake, enabling a class of injection attacks. TLS 1.3 uses an extension-based renegotiation (`use_srtp` and `extended_master_secret` are also removed as they are now mandatory).
- **Session tickets**: The session ticket extension is still present in TLS 1.3 but operates through the PSK mechanism, which is cleaner and more integrated.
- **Heartbeat**: Removed entirely due to the Heartbleed vulnerability (CVE-2014-0160).

---

## 3. Summary of Enhancements

| Enhancement | TLS 1.2 | TLS 1.3 | Benefit |
|---|---|---|---|
| Cipher suites | ~70 (CBC, RSA, export, etc.) | 5 (all AEAD, all ECDHE/DHE) | Eliminates weak algorithms, mandates forward secrecy |
| Handshake RTT | 2 RTT (1 RTT with resumption) | 1 RTT (0 RTT with PSK) | Dramatically lower latency |
| Forward secrecy | Optional (RSA key transport allowed) | Mandatory (all handshakes ephemeral) | Protects past sessions from key compromise |
| Encrypted handshake | Only after Finished | After ServerHello | Hides certificate and cipher selection from observers |
| Key derivation | Custom PRF (MD5+SHA-1) | HKDF (single hash, modern) | Simpler, more analyzable, fewer code paths |
| Compression | Optional (vulnerable to CRIME/BREACH) | Removed entirely | Eliminates compression-based attacks |
| Export ciphers | Present (40-bit keys) | Removed entirely | Eliminates FREAK, Logjam |
| Alert protocol | Proliferated alert types | Simplified (fewer types) | Fewer implementation bugs |
| Key update | No mid-session key update | KeyUpdate message | Limits data per key, complies with regulations |

---

## 4. Conclusion

TLS 1.3 was needed because TLS 1.2 had become a **complex, fragile protocol** with dozens of optional features, each introducing potential vulnerabilities. The two-decade accumulation of patches, extensions, and workarounds had created a protocol that was difficult to implement correctly, difficult to configure securely, and inherently slow due to the 2-RTT handshake.

TLS 1.3's approach — a **subtractive redesign** that removes insecure and unnecessary features while simplifying the remaining protocol — has made the protocol both **more secure** (mandatory forward secrecy, AEAD-only, encrypted handshake, no weak algorithms) and **faster** (1-RTT full handshakes, 0-RTT resumption). This represents a rare and rarefied achievement in protocol design: making the protocol both simpler and stronger than its predecessor.
