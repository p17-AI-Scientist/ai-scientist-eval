# Question E: TLS 1.3 — Rationale and Main Enhancements

## 1. Why the Overhaul Was Needed

TLS 1.3 (RFC 8446) was the first major revision of TLS since TLS 1.2 (RFC 5246) in 2008. The overhaul was driven by the accumulated security failures, structural weaknesses, and inefficiencies that had plagued TLS 1.0, 1.1, and 1.2 over two decades of deployment.

### 1.1 Accumulation of Known Vulnerabilities in TLS 1.2 and Earlier

TLS 1.0 and 1.2 were designed with **multiple cipher suites**, many of which contained individually vulnerable algorithms. As cryptanalysis advanced, new attacks emerged that exploited these weaknesses, often by forcing protocol downgrades to the weakest supported cipher suite.

| Attack | Year | Protocol | Technique |
|--------|------|----------|-----------|
| BEAST | 2011 | TLS 1.0 | CBC padding oracle via chosen plaintext in previous block |
| CRIME | 2012 | TLS 1.0 | HTTP/2 compression leak (TLS record compression) |
| BREACH | 2013 | TLS 1.0+ | Application-layer compression leak (HTTP compression) |
| Lucky 13 | 2013 | TLS 1.0/1.2 | Timing oracle on CBC-MAC verification |
| POODLE | 2014 | SSLv3/TLS 1.0 | Padding oracle on CBC ciphers in SSLv3 fallback mode |
| FREAK | 2015 | TLS 1.0/1.2 | Force RSA-EXPORT (512-bit) key exchange and factor |
| Logjam | 2015 | TLS 1.0/1.2 | Force DHE-EXPORT (512-bit) and compute discrete logs |
| DROWN | 2016 | SSLv2/TLS | Exploit SSLv2 on servers with shared RSA key |
| SLOTH | 2016 | TLS 1.0/1.2 | Exploit weak hash functions (MD5, SHA-1) in signatures |

These attacks demonstrated that the **flexibility** of TLS 1.2 — allowing implementations to negotiate among dozens of cipher suites — was a liability. Attackers exploited the **lowest common denominator** by coercing downgrades, and the complexity of the protocol made it difficult to verify correctness.

### 1.2 Structural and Design Issues

Beyond individual algorithm weaknesses, TLS 1.2 had several structural problems:

- **Complex handshake:** The TLS 1.2 handshake involved multiple round trips (two round trips minimum, more with client certificates), resulting in **high latency** (the "three-way handshake" problem). This was particularly problematic for web applications where every HTTP request benefits from fast connection setup.
- **Unencrypted handshake extensions:** Extensions (such as SNI, ALPN, and the server name itself) were sent in the clear, leaking metadata about the connection.
- **Redundant and conflicting message types:** TLS 1.2 used `ChangeCipherSpec` as an ad-hoc signal, separate from the actual key derivation and handshake verification. This decoupling was a frequent source of implementation bugs (e.g., the POODLE downgrade attack exploited this by abusing the `ChangeCipherSpec` message in an unexpected context).
- **Multiple encryption constructions:** TLS 1.2 supported MAC-then-Encrypt, Encrypt-then-MAC, and MAC-then-Encrypt with different behaviors per ciphersuite. This fragmentation made correct implementation nearly impossible and led to the many CBC-related vulnerabilities.
- **Static key exchange allowed:** TLS 1.2 allowed RSA key transport and static ECDH, which provide no forward secrecy. While implementations *could* use ECDHE, the protocol did not *require* it.
- **Legacy algorithms in the spec:** MD5 and SHA-1 (both cryptographically broken) were still defined as valid PRF algorithms in TLS 1.2, and RSA key transport was still an option.

### 1.3 The Goal of TLS 1.3

The designers of TLS 1.3 had a clear mandate:

> **"Remove all options that are not needed, and all algorithms that are known to be weak."**

This philosophy led to a protocol that is **simpler, more secure, and faster** than its predecessors.

---

## 2. Main Enhancements of TLS 1.3

### 2.1 Drastic Simplification of the Cipher Suite Space

TLS 1.3 defines only **three** allowed cipher suites:

| Suite | Key Exchange | Authentication | Encryption | Hash |
|-------|-------------|----------------|------------|------|
| `TLS_AES_128_GCM_SHA256` | ECDHE | RSA/ECDSA/EdDSA | AES-128-GCM | SHA-256 |
| `TLS_AES_256_GCM_SHA384` | ECDHE | RSA/ECDSA/EdDSA | AES-256-GCM | SHA-384 |
| `TLS_CHACHA20_POLY1305_SHA256` | ECDHE | RSA/ECDSA/EdDSA | ChaCha20-Poly1305 | SHA-256 |

**Why this matters:**
- Only **AEAD** (Authenticated Encryption with Associated Data) ciphers are permitted. This eliminates all CBC-based ciphers and the MAC-then-Encrypt/Encrypt-then-MAC ambiguity.
- Only **ephemeral key exchange** (ECDHE, DHE) is permitted. Static RSA key transport and static ECDH are removed.
- Only **strong hash functions** (SHA-256, SHA-384) are permitted. MD5 and SHA-1 are excluded.

This simplification drastically reduces the attack surface: there are far fewer ways to misconfigure a TLS 1.3 connection, and downgrade attacks to weak ciphers are impossible by design.

### 2.2 Mandatory Forward Secrecy

In TLS 1.2, forward secrecy (PFS) was an **optional** property achieved by choosing ECDHE or DHE key exchange. An attacker who compromised a server's long-term private key could decrypt past sessions that used RSA key transport.

**In TLS 1.3, forward secrecy is mandatory.** The protocol does not offer any key exchange method other than ephemeral Diffie-Hellman (ECDHE or DHE). This means:

- Compromise of the server's long-term private key **cannot** reveal past session keys.
- Past-tape decryption attacks are infeasible (assuming the DH ephemeral keys were generated correctly and are not recovered).

This was a direct response to the FREAK and Logjam attacks, where weak export-grade key exchange rendered past sessions vulnerable even without server key compromise.

### 2.3 Faster Handshake: 0-RTT and 1-RTT

TLS 1.3 reduced the minimum number of round trips from **2 RTT** (TLS 1.2) to **1 RTT**, and introduced an optional **0-RTT** mode:

| Mode | Round Trips | Use Case | Security Note |
|------|------------|----------|---------------|
| **Full Handshake (1-RTT)** | 1 | New connections | All key exchange and authentication in a single client→server exchange |
| **0-RTT (Early Data)** | 0 | Reconnections to known servers | Sends application data immediately in the first ClientHello; vulnerable to replay |
| **PSK Resumption (1-RTT)** | 1 | Reconnections | Uses a previously derived PSK; no new key exchange |

#### 1-RTT Handshake

In TLS 1.2, the minimum handshake required:

```
ClientHello ──►  (RTT 1)
        ◄── ServerHello + Certificate + ServerKeyExchange + ChangeCipherSpec + Finished
ClientHello + ClientKeyExchange + ChangeCipherSpec + Finished ──►  (RTT 2)
```

In TLS 1.3, the client sends its key exchange parameter in the **first message** (ClientHello), and the server responds in the **first reply** (ServerHello + Certificate + Finished). The client's Finished and the server's application data are exchanged simultaneously:

```
ClientHello (with KeyShare) ──►  (RTT 1)
        ◄── ServerHello + Certificate + Finished + Application Data
ClientHello + Finished ──►
```

The client derives the handshake keys as soon as it receives the ServerHello (because it already has its own key pair and the server's in the first message), so it can send `Finished` immediately. The server, similarly, derives keys upon receiving the ClientHello and includes `Finished` in its first reply.

#### 0-RTT Early Data

For connections that have been established before, the client may use a **Pre-Shared Key (PSK)** derived from the previous session. In 0-RTT mode:

1. The client sends a `ClientHello` with a PSK identity and an encrypted `early_data` extension containing the application data (e.g., an HTTP GET request).
2. The server, if it accepts the early data, processes it as if it were normal application data.
3. If the server rejects the early data, it sends an `early_data` rejection alert.

**Security caveat:** 0-RTT data is **replayable**. An attacker who intercepts the 0-RTT `ClientHello` can re-transmit it, and the server (which has the PSK) will accept the early data. Therefore, 0-RTT is only safe for **idempotent** requests (e.g., GET requests) and must never be used for sensitive operations like logins or money transfers.

#### Comparison: Round-Trip Time (RTT)

| Operation | TLS 1.2 | TLS 1.3 |
|-----------|---------|---------|
| New connection (with certificate) | 2 RTT (full) | 1 RTT |
| Resumed connection | 1 RTT | 1 RTT (PSK) / 0 RTT |

The 1-RTT improvement for new connections is a major performance gain, reducing web page load times by roughly 25–50% compared to TLS 1.2.

### 2.4 Encrypted Handshake

In TLS 1.2, most handshake messages (all after `ServerHello`) were encrypted, but the following were **sent in the clear**:

- ClientHello (all fields),
- ServerHello (all fields),
- Server's Certificate message,
- Server's Finished message (in some configurations).

This meant that:
- The **Server Name Indication (SNI)** — which identifies the hostname the client is connecting to — was visible to any network observer, leaking browsing patterns.
- The **selected ciphersuite**, **key exchange parameters**, and **server certificate** were unencrypted, allowing passive observers to fingerprint the connection.

**In TLS 1.3:**

- All handshake messages after the `ClientHello` are encrypted with **handshake encryption keys**.
- The client's `ClientHello` is still sent in the clear (to enable routing, SNI, and compatible fallback behavior), but the server's entire response (including certificate and key exchange parameters) is encrypted from the ServerHello onward.
- A new extension, **Encrypted SNI (ESNI)**, and its successor, **Encrypted Client Hello (ECH)**, have been standardized (RFC 9001, RFC 9824) to encrypt the SNI and other clientHello fields.

This greatly improves **privacy**, especially for users behind restrictive firewalls or in environments where SNI censorship is practiced.

### 2.5 Streamlined Key Derivation: HKDF-Based KDF

TLS 1.2 used a custom, complex **Pseudo-Random Function (PRF)** based on MD5 and SHA-1 concatenated:

```
PRF(secret, label, seed) = P_MD5(S1, label + seed) XOR P_SHA-1(S2, label + seed)
```

This was designed at a time when the relative strengths of MD5 and SHA-1 were not fully understood. The use of two hash functions with different output sizes, and the need to ensure both contributed, was error-prone.

**TLS 1.3 uses HKDF** (HMAC-based Key Derivation Function, RFC 5869) with a single, modern hash function (SHA-256 or SHA-384):

```
PSK = HKDF-Extract(Salt, IKM)        // Extract phase
K = HKDF-Expand-Label(PSK, label, hash, length)  // Expand phase
```

The TLS 1.3 key schedule uses a hierarchical derivation:

```
Derive-Secret(key, label, messages) = HKDF-Expand-Label(key, label, Hash(messages), KeyLen)
```

**Why this matters:**
- **Simplicity:** HKDF is a standard, well-analyzed construction. There is no need to reason about the combination of two hash functions.
- **Separation of concerns:** The extract phase (salt + input key material) and expand phase (label + context) are clearly separated, making it easier to reason about security properties.
- **Single hash:** Only one hash function is used per connection, avoiding the dual-hash complexity of TLS 1.2.
- **Modularity:** HKDF is widely used in other protocols (e.g., DTLS 1.3, OHTTP, QUIC), promoting interoperability.

### 2.6 Removal of Insecure Functions and Features

TLS 1.3 removed several features that were sources of vulnerabilities:

| Removed Feature | Reason |
|----------------|--------|
| **Static RSA key transport** | No forward secrecy; exploited by FREAK |
| **Static ECDH** | No forward secrecy |
| **RC4, DES, 3DES, IDEA, SEED, Camellia, CAMELLIA** | Weak or broken ciphers; unnecessary complexity |
| **CBC-mode ciphers** | Vulnerable to padding oracle attacks (BEAST, Lucky 13, POODLE) |
| **Export cipher suites** | Cracked by FREAK, Logjam, DROWN |
| **Compression** | Vulnerable to CRIME/BREACH compression side-channel attacks |
| **SSLv2 and SSLv3 fallback** | Exploited by DROWN, POODLE |
| **Duplicate Certificate requests** | Could be exploited for key-confusion attacks |
| **Uncompressed ECC points** | Allowed for certain curve-point validation attacks |
| **Explicit IVs** | Removed to prevent CBC-related vulnerabilities |
| **Export-grade cryptography** | Eliminated entirely |

Additionally, TLS 1.3 **simplified the alert protocol**: there are now fewer alert types, and the handling is more uniform. The protocol also **eliminates the `ChangeCipherSpec` record** from the application-layer protocol flow (it is now used only for legacy compatibility with middleboxes, not for actual key state transitions).

### 2.7 Improved Certificate Verification and Authentication

TLS 1.3 introduced several improvements to certificate handling:

- **Signature algorithms are negotiated via extensions** (`signature_algorithms` and `signature_algorithms_cert`), allowing the client to indicate which signature algorithms it supports for both the server's end-entity certificate and intermediate CA certificates. This is separate from the cipher suite, enabling finer control.
- **Certificates are compressed** (using zlib-like compression) in the certificate message, reducing bandwidth for connections with large certificate chains.
- The **CertificateVerify** message now uses a more flexible format that includes the algorithm identifier and a hash of the entire handshake transcript, supporting both traditional signature schemes (RSA-PSS, ECDSA, EdDSA) and providing stronger binding to the handshake context.
- TLS 1.3 **removes support for certificate types other than X.509** (such as OpenPGP), simplifying implementation.

### 2.8 Enhanced Key Update Mechanism

TLS 1.3 introduces a formal **key update** mechanism (RFC 8446, Section 4.6), allowing either party to request a rekeying of the traffic keys without renegotiating the entire connection. This:

- Provides **ongoing key rotation**, limiting the amount of data encrypted under a single key.
- Helps mitigate certain types of cryptanalytic attacks that accumulate with large volumes of data under a single key.
- Is more efficient than connection renegotiation, which was often disabled due to its complexity and vulnerability to denial-of-service attacks (the "no-renegotiation" problem in TLS 1.2).

### 2.9 Summary Comparison Table

| Feature | TLS 1.0/1.1/1.2 | TLS 1.3 |
|---------|----------------|---------|
| Minimum RTT for new connection | 2 RTT | 1 RTT |
| 0-RTT mode | Not supported | Supported (with replay caveat) |
| Forward secrecy | Optional (ECDHE/DHE) | **Mandatory** |
| AEAD ciphers only | No (CBC supported) | **Yes, only AEAD** |
| EXPORT cipher suites | Supported | **Removed** |
| Compression | Supported | **Removed** (CRIME/BREACH) |
| Handshake encryption | Partial (after ServerHello) | **Full** (after ClientHello) |
| Key derivation | Custom PRF (MD5+SHA-1) | **HKDF** (SHA-256/384) |
| Static RSA key exchange | Supported | **Removed** |
| Static ECDH | Supported | **Removed** |
| Cipher suites | 30+ options | **3 options** |
| ChangeCipherSpec role | Active key state signal | Legacy compatibility only |

---

## 3. Conclusion

TLS 1.3 was needed because TLS 1.2 had accumulated decades of cryptographic weaknesses, protocol-level vulnerabilities, and implementation complexity that could not be patched incrementally. The **FREAK**, **Logjam**, **POODLE**, **DROWN**, and other attacks demonstrated that allowing "weak" cipher suites as a fallback for interoperability was a fatal design flaw — a single weak link can undermine an entire connection.

TLS 1.3's main enhancements — **mandatory forward secrecy, AEAD-only encryption, 1-RTT handshakes, encrypted handshakes, simplified key derivation, and the removal of all known-broken algorithms** — collectively produce a protocol that is:

- **More secure** by construction (fewer attack surfaces, no downgrade options),
- **Faster** (fewer round trips, less latency for web applications),
- **Simpler** (fewer cipher suites, standardized key derivation, no compression or CBC),
- **More private** (encrypted handshake extensions, optional ECH for SNI).

TLS 1.3 embodies the principle that **protocol design should constrain choices to only the secure and necessary ones**, rather than allowing maximal flexibility that inevitably leads to misconfiguration and exploitation.
