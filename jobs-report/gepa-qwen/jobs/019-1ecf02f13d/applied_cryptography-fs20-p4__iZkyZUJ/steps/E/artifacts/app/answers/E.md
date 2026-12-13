# Problem 4E — Why TLS 1.3 Was Needed and Its Main Enhancements

## 1. Why the Overhaul Was Needed

TLS 1.2 and its predecessors (SSL 3.0, TLS 1.0, TLS 1.1) accumulated decades of incremental changes that left the protocol with significant problems. The TLS 1.3 overhaul, standardized in RFC 8446 (2018), was driven by the following motivations.

### (a) Proliferation of known attacks on TLS 1.2

By the 2010s, TLS 1.2 had become vulnerable to numerous attacks, many of which were exploitable in practice:

| Attack | Vulnerability | Impact |
|--------|--------------|--------|
| **POODLE** (2014) | CBC-mode padding in SSL 3.0 / TLS 1.0 | Chosen-plaintext attack on 1 byte per 256 requests |
| **BEAST** (2011) | CBC-mode with predictable IVs | Plaintext recovery |
| **Lucky 13** (2013) | CBC MAC verification timing side-channel | Timing-based plaintext recovery |
| **RC4 biases** (2013) | RC4 keystream statistical biases | Plaintext recovery without key |
| **CRIME / BREACH** (2012–2013) | TLS-level compression | Side-channel compression ratio reveals secrets |
| **FREAK** (2015) | EXPORT-grade RSA key exchange | Factoring 512-bit keys |
| **Logjam** (2015) | 512-bit DHE key exchange | Precomputed discrete logs |
| **SWEET32** (2016) | 64-bit block ciphers (3DES) | Birthday-based collision attacks |

Every mitigation in TLS 1.2 involved disabling specific features (CBC modes, compression, EXPORT suites), but the protocol's design inherently left these features enabled by default and required manual configuration. The fundamental problem was that **TLS 1.2 was too complex to configure securely**.

### (b) Poor default security

Because TLS 1.2 supported so many cipher suites (often hundreds) and features (compression, CBC modes, various key-exchange methods), the default configuration on many servers included broken or weak algorithms. Even when servers configured "strong" cipher suites, the need for fallback to weaker suites for compatibility introduced downgrade attack vectors. Administrators frequently misconfigured TLS, leading to widespread deployability problems.

### (c) Latency

TLS 1.2 requires a minimum of **two round trips** (2-RTT) for a full handshake:
1. ClientHello → ServerHello + Certificate + ServerKeyExchange + ServerHelloDone (1-RTT)
2. ClientKeyExchange + ChangeCipherSpec + Finished → Finished (2-RTT)

Only after the handshake can application data begin flowing. For latency-sensitive applications (web browsing, mobile apps), this adds hundreds of milliseconds of delay — a significant fraction of total load time.

### (d) Forward secrecy not guaranteed

In TLS 1.2, forward secrecy requires the explicit use of an ephemeral key-exchange algorithm (DHE or ECDHE). RSA key transport cipher suites — which provide **no forward secrecy** — were widely used and supported by default on many servers. If the server's long-term RSA private key is compromised, all past sessions encrypted with that key can be retroactively decrypted.

### (e) Inflexibility

The TLS 1.2 architecture tightly coupled key-exchange, authentication, bulk encryption, and MAC algorithms into monolithic cipher suite strings. This made it impossible to, for example, negotiate an AEAD cipher suite independently of the key-exchange method. The monolithic design also forced the server to send its full certificate chain before receiving the client's `ClientKeyExchange`, preventing **0-RTT** early data and forcing a rigid message exchange order.

---

## 2. Main Enhancements of TLS 1.3

### 2.1 Simplified Cipher Suite Negotiation

In TLS 1.3, the cipher suite string contains **only an AEAD cipher and a hash function**, with no separate MAC or bulk encryption component. The full set of negotiated parameters is distributed across cipher suite strings, key-share extensions, and signature-algorithm extensions:

```
TLS_AES_256_GCM_SHA384       → AEAD: AES-256-GCM, PRF: SHA-384
TLS_CHACHA20_POLY1305_SHA256 → AEAD: ChaCha20-Poly1305, PRF: SHA-256
```

Key-exchange groups (e.g., x25519, secp256r1) and signature algorithms (e.g., ecdsa_secp256r1_sha256) are negotiated via extensions, not cipher suite names. The TLS 1.3 cipher suite list contains only **five** defined suites, down from hundreds in TLS 1.2.

### 2.2 Mandatory Forward Secrecy

TLS 1.3 **requires** an ephemeral key-exchange mechanism. The only key-establishment methods allowed are:

- **ECDHE** (Elliptic Curve Diffie-Hellman Ephemeral) — the primary method
- **DHE** (Finite Field Diffie-Hellman Ephemeral) — rarely used due to performance
- **PSK with (EC)DHE** — for session resumption, the PSK is combined with an ECDHE exchange

RSA key transport and static Diffie-Hellman are **completely removed**. Every TLS 1.3 session provably provides forward secrecy: if a server's long-term private key is later compromised, past session keys cannot be reconstructed because they depend on ephemeral secrets that are destroyed after the session.

### 2.3 1-RTT Full Handshake and 0-RTT Early Data

TLS 1.3 restructures the handshake to eliminate a full round trip:

**1-RTT full handshake (new):**
```
Client                                         Server
  |    ClientHello (+ key_share, encrypted_extensions)  >
  |    ServerHello + (encrypted_extensions,               <
  |    Certificate, CertificateVerify, Finished)
  |    Finished                                        >
  |    [Application Data]                               >
  |    [Application Data]                               <
```

The client sends its **key_share** extension (its ECDHE public value) in the first message (`ClientHello`). The server responds in a single flight with all handshake material, and the client sends its `Finished` message in the same flight as its first application data. This reduces the handshake latency from 2-RTT to **1-RTT**.

**0-RTT early data (new, optional):**
If the client has previously established a session and holds a PSK (pre-shared key) from that session, it can send application data in the very first `ClientHello` — before the server has even replied. This data is called **0-RTT early data** and arrives in the same round trip as the `ClientHello`. The server may accept or reject it. This is useful for retrying HTTP requests or restoring a previously cached application state.

> **Security caveat for 0-RTT:** Early data is **not replay-protected**. An attacker who observes and records the 0-RTT data can retransmit it, and the server will accept it as valid. Therefore, 0-RTT data must not carry sensitive operations (e.g., financial transactions, credential submission). This is called a **replay attack** and is a fundamental trade-off of the 0-RTT feature.

### 2.1 Removed Weak Cryptographic Features

TLS 1.3 eliminates entire classes of vulnerability by removing features entirely:

| Removed Feature | Reason for Removal |
|----------------|-------------------|
| **CBC-mode ciphers** | Vulnerable to BEAST, Lucky 13, POODLE |
| **Static RSA key transport** | No forward secrecy |
| **Static DH key exchange** | No forward secrecy |
| **RC4** | Statistical biases in keystream |
| **DES / 3DES** | Short block size (SWEET32), weak keys |
| **Export cipher suites** | 40-bit keys trivially broken |
| **Compression** | CRIME / BREACH attacks |
| **Renegotiation** | Vulnerable to client-side injection (CVE-2009-3555) |
| **Non-AEAD MAC-then-Encrypt** | MAC-then-Encrypt composition is insecure; TLS 1.2 used it |
| **Explicit (non-0-length) IVs for CBC** | Predictable IVs enabled BEAST |
| **Heartbeat extension** | Heartbleed vulnerability (CVE-2014-0160) |
| **Unauthenticated renegotiation** | Renegotiation without cryptographic binding |

### 2.2 Simplified Handshake Message Set

The TLS 1.3 handshake uses only **five** message types, compared to nine in TLS 1.2:

| TLS 1.3 Message | TLS 1.2 Equivalent(s) | Purpose |
|----------------|----------------------|---------|
| **ClientHello** | ClientHello | Client proposal + key share |
| **ServerHello** | ServerHello | Server selection |
| **EncryptedExtensions** | (new) | Server extensions (e.g., ALPN) sent before Certificate |
| **Certificate** | Certificate | Server identity |
| **CertificateVerify** | (augmented) | Server proves private key possession |
| **Finished** | Finished | Key confirmation (both directions) |

The `ServerKeyExchange`, `CertificateRequest`, `ClientKeyExchange`, `ServerHelloDone`, and `ChangeCipherSpec` messages are all gone. The `ChangeCipherSpec` message is retained in the wire format **only for compatibility with middleboxes** (firewalls, proxies, IDS) that expect it; its semantic meaning is discarded by the TLS 1.3 endpoint.

### 2.3 Improved Key Derivation with HKDF

TLS 1.3 replaces the TLS 1.2 PRF (based on MD5 and SHA-1) with **HKDF** (HMAC-based Key Derivation Function, RFC 5869) built on a single hash (e.g., SHA-256 or SHA-384). The key derivation process is:

1. **Extract:** `HKDF-Extract(salt, IKM)` → `PRK` (pseudorandom key)
2. **Expand:** `HKDF-Expand(PRK, info, L)` → output of length L

The handshake uses the following key derivation steps:

```
0-RTT keys = derive_secret(derived_key, "res psk kem", "")
derived_key = HKDF-Extract(0, shared_secret)
early_secret = HKDF-Extract(derived_key, 0)
secret = HKDF-Extract(derived_key, ecdhe_shared_secret)
handshake_secret = HKDF-Extract(secret, 0)
master_secret = HKDF-Extract(handshake_secret, 0)
```

This design has several advantages over the TLS 1.2 PRF:
- **Modularity:** The Extract-Expand structure cleanly separates the computation of a pseudorandom key from its expansion into multiple application keys.
- **Single hash:** TLS 1.2 relied on a PRF based on both MD5 and SHA-1 (for "defense in depth" — the theory was that breaking both simultaneously is unlikely). In practice, this meant the PRF was as weak as its weakest component; TLS 1.3 avoids this by using a single, well-analyzed hash.
- **Session resumption integration:** The PSK derivation is cleanly separated, and the same HKDF framework handles both full handshakes and resumption.

### 2.4 Early Encryption of Certificate Verification

In TLS 1.2, the server's `CertificateVerify` message (proof of private key possession) was sent in the clear, allowing an active attacker to observe it and attempt to correlate or analyze it. In TLS 1.3, the `CertificateVerify` message is encrypted by virtue of being sent after the server has derived its handshake traffic secrets — specifically, the server sends it as part of the same flight as the `Finished` message, using keys derived from the ECDHE shared secret.

### 2.5 Explicit Cryptographic Algorithm Flexibility

TLS 1.3 decouples negotiation of different cryptographic components, allowing independent selection:

- **AEAD cipher** (AES-128-GCM, AES-256-GCM, ChaCha20-Poly1305) via `cipher_suites`
- **Key-exchange group** (x25519, secp256r1, secp384r1, etc.) via `key_share` extension
- **Signature algorithm** (ECDSA, Ed25519, Ed448, RSA-PSS) via `signature_algorithms` extension
- **Certificate format** (X.509, RFC 9360 raw public key, RFC 9360 certificate compression) via extensions

This flexibility allows the protocol to adopt new algorithms (e.g., Ed25519 for signatures, added in RFC 8410) without adding new cipher suite strings.

### 2.6 Improved Middlebox Compatibility

TLS 1.3 includes the `supported_versions` extension, which signals the protocol versions supported by the client. This avoids the old problem of using `ClientHello` with a version field set to the highest supported version (e.g., TLS 1.2) while intending to negotiate a different version. The server reads the extension to determine the desired protocol version.

The legacy `ChangeCipherSpec` message is retained but ignored, preventing middleboxes that inject or expect it from breaking the connection.

---

## 3. Summary Comparison

| Feature                     | TLS 1.2                              | TLS 1.3                                          |
|-----------------------------|--------------------------------------|--------------------------------------------------|
| **Handshake RTT**           | 2-RTT full, 1-RTT resumption         | **1-RTT** full, **0-RTT** early data             |
| **Forward secrecy**         | Optional (ECDHE/DHE)                 | **Mandatory**                                    |
| **AEAD requirement**        | Optional (CBC widely used)           | **Mandatory** — only AEAD ciphers permitted      |
| **Cipher suite list**       | Hundreds of suites                   | **5 suites**, each with AEAD + hash              |
| **Key derivation**          | PRF (MD5 + SHA-1)                    | **HKDF** (single hash)                           |
| **ServerHello content**     | Separate Certificate, KeyExchange    | **Combined** with encrypted_extensions            |
| **Renegotiation**           | Supported (vulnerable)               | **Removed**; replaced by Connection IDs / resumption |
| **Compression**             | Supported (CRIME/BREACH)             | **Removed**                                      |
| **Cipher suites**           | CBC, RC4, 3DES, EXPORT, AEAD         | **AEAD only**                                    |
| **Key exchange**            | RSA, DHE, ECDHE, PSK                 | **ECDHE/DHE only** (RSA removed)                 |
| **Certificate transparency**| Not built-in                         | **Not required by protocol** (enforced above TLS)|
| **0-RTT early data**        | Not supported                        | **Supported** (with replay warning)               |

## 4. Conclusion

TLS 1.3 was needed because the TLS 1.2 protocol had become too complex to configure securely, was vulnerable to numerous practical attacks, imposed unacceptable latency, and failed to guarantee forward secrecy. The TLS 1.3 overhaul addressed these problems by dramatically simplifying the protocol — removing nearly all legacy features, mandating strong defaults (AEAD, ECDHE), reducing handshake latency to 1-RTT, introducing optional 0-RTT early data, and restructuring the handshake to be more efficient and secure. The result is a protocol that is provably more secure by design and significantly easier to deploy correctly.
