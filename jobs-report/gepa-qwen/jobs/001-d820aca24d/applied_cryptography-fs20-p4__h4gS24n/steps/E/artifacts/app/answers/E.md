# Problem 4E — Why TLS 1.3 Was Needed and Its Main Enhancements

## 1. Why the Overhaul Was Needed

TLS 1.2 and earlier versions of the protocol had accumulated decades of features, workarounds, and legacy compromises that collectively undermined security, performance, and simplicity. The design of TLS 1.3 was motivated by the following systemic problems:

### 1.1 Accumulation of Insecure and Weak Features

Over twenty years of protocol evolution, TLS 1.2 became a repository of deprecated and insecure mechanisms:

- **EXPORT cipher suites** (40-bit keys) enabled trivial brute-force attacks (FREAK, Logjam).
- **Static RSA key transport** provides no forward secrecy; compromise of the server's long-term key breaks all past sessions.
- **RC4** (a fundamentally flawed stream cipher), **CBC-mode ciphers** (vulnerable to padding oracle attacks such as BEAST, Lucky13, POODLE), **NULL encryption**, **DES/3DES** (Sweet32 birthday attacks on 64-bit blocks), and **MD5/HMAC-MD5** (collision-vulnerable).
- **Compression** (CRIME attack), **SSLv2** (insecure handshake, known plaintext attacks), and **export-grade Diffie-Hellman** parameters (Logjam).

This meant that any TLS implementation had to support dozens of cipher suites, many of which were broken, making it extremely difficult for deployers to correctly configure secure suites. Every implementation effectively carried the attack surface of the weakest supported suite.

### 1.2 Vulnerable Handshake Design

The TLS 1.2 handshake had several structural weaknesses:

- **Unencrypted handshake messages**: All handshake messages (ClientHello, ServerHello, Certificate, ServerKeyExchange, ClientKeyExchange) were sent in the clear, enabling passive eavesdropping on connection parameters and active modification via downgrade attacks.
- **Fragmentable handshake messages**: The handshake protocol allowed arbitrary splitting of messages across multiple TLS records, complicating implementations and creating ambiguity in message boundaries.
- **Complex key derivation**: The PRF-based key derivation in TLS 1.2 was complex, used redundant hash functions (SHA-1 + MD5), and was difficult to implement correctly.
- **Renegotiation insecurity**: TLS 1.2 allowed mid-session renegotiation, which was vulnerable to prefix-injection attacks (CVE-2009-3555) where an attacker could inject plaintext into the beginning of a client's request.
- **No explicit handshake binding for the client**: In TLS 1.2, the client's Finished message did not bind the client's certificate verify to the handshake transcript in a uniform way.

### 1.3 Poor Performance (Round-Trip Latency)

TLS 1.2 requires **two round trips (2-RTT)** to complete the full handshake (with ECDHE/DHE key exchange) before any application data can be sent. This adds significant latency to every connection, especially for mobile and high-latency networks. The one-RTT variant (with static RSA key transport) sacrificed forward secrecy for performance. TLS 1.2 also offered session resumption via session IDs or session tickets, but both had privacy and scalability trade-offs.

### 1.4 Excessive Design Complexity

TLS 1.2 had over 100 parameters, 20+ cipher suites, optional features with ambiguous interaction, and an opaque record layer. This complexity led to:

- **Implementation bugs** that introduced vulnerabilities (e.g., Heartbleed, which exploited an OOB read in the TLS 1.2 heartbeat extension).
- **Deployment difficulties**: Configuring a secure TLS deployment required expert knowledge of which suites to enable/disable.
- **Interoperability issues**: Different implementations interpreted the spec differently, leading to handshake failures.

The principle was that **TLS was trying to do too much**, and the result was a protocol that was **secure in theory but fragile in practice**.

### 1.5 Lack of Forward Secrecy by Default

In TLS 1.2, forward secrecy was optional and required selecting ECDHE or DHE cipher suites. Many deployments still used static RSA key transport, meaning that a single compromised server key could decrypt all recorded sessions.

---

## 2. Main Enhancements of TLS 1.3

TLS 1.3 (RFC 8446) was designed from the ground up with a "minimalist security" philosophy: remove everything that is not essential, enforce the strong defaults, and make the insecure defaults impossible to select. The key enhancements are:

### 2.1 Mandatory Forward Secrecy

**Change**: All key exchange in TLS 1.3 is ephemeral. The only supported key exchange mechanisms are:
- **ECDHE** (Elliptic Curve Diffie-Hellman Ephemeral)
- **PSK** (Pre-Shared Key, which can be combined with ECDHE for forward secrecy)

Static RSA key transport has been removed entirely. Every handshake provides forward secrecy by construction, because the session keys depend on ephemeral private keys that are discarded after the handshake.

**Security rationale**: This ensures that compromise of the server's long-term certificate private key (or a client's key) never compromises past session keys. This eliminates the "recording and later break" threat model that rendered TLS 1.2's static RSA suites dangerous.

### 2.2 Encrypted Handshake (Private Handshake)

**Change**: In TLS 1.3, all handshake messages after the ServerHello are encrypted. This includes:
- EncryptedExtensions
- Certificate (server, and optionally client)
- CertificateVerify
- Finished

This is achieved by deriving a `handshake_traffic_secret` and corresponding encryption keys early in the handshake — after the shared secret is established from the ephemeral key exchange.

**Security rationale**:
- Prevents passive eavesdropping on connection parameters, which can leak metadata (e.g., the server certificate reveals the domain name).
- Protects against fingerprinting and surveillance by third parties who can observe but not decrypt the connection.
- Makes downgrade attacks more difficult, since the attacker cannot simply strip or modify encrypted handshake messages without detection.

**Caveat**: The ClientHello (including the client's cipher suite list, SNI extension, and key shares) is still sent in the clear, as it is needed by the server to select parameters. However, TLS 1.3 supports **Encrypted SNI (ESNI, standardized as OESNI in RFC 9001)**, which encrypts the SNI as well, providing full connection privacy.

### 2.3 Simplified and Faster Handshake (1-RTT Full, 0-RTT Resumption)

**Change**: The TLS 1.3 full handshake completes in just **one round trip (1-RTT)** from the client's perspective:

```
Client                              Server
  |---- ClientHello + key_share ---->|
  |<--- ServerHello + key_share -----|
  |<--- EncryptedExtensions ---------|
  |<--- Certificate -----------------|
  |<--- CertificateVerify -----------|
  |<--- Finished --------------------|
  |---- Certificate (optional) ------>|
  |---- CertificateVerify (optional)-->|
  |---- Finished -------------------->|
  |<--- [Application Data] ----------|
  |---- [Application Data] --------->|
```

The client can send its Finished message and application data in the **same flight** as the ServerHello response (piggybacking on the 1-RTT response). This eliminates one round trip compared to TLS 1.2.

Additionally, TLS 1.3 introduces **0-RTT (zero round-trip time) resumption** using PSK (pre-shared key) mechanisms:

- During resumption, the client includes a PSK in the ClientHello along with **early data** (application data sent before the handshake completes).
- The server can process this early data before the handshake finishes, enabling truly zero-latency resumed connections.

**Security rationale**: 1-RTT full handshake dramatically reduces connection establishment latency, improving user experience (faster page loads, reduced TCP + TLS overhead). 0-RTT provides even lower latency for returning clients, at the cost of replays (mitigated by server-side deduplication).

### 2.4 Reduced Attack Surface: Removal of Insecure Features

**Change**: TLS 1.3 removed the following features entirely:

| Removed Feature | Reason |
|---|---|
| Static RSA, DH key transport | No forward secrecy; RSA key transport is broken by FREAK |
| EXPORT cipher suites | Deliberately weakened cryptography; enabled FREAK, Logjam |
| RC4, DES, 3DES | Inherently broken ciphers |
| CBC-mode ciphers | Vulnerable to padding oracle attacks (BEAST, Lucky13, POODLE) |
| RSA key exchange (static) | No forward secrecy |
| Compression (CRIME/BREACH) | Side-channel for plaintext recovery |
| Renegotiation | Prefix-injection attacks (CVE-2009-3555) |
| ChangeCipherSpec | Leftover from SSLv2/v3; no function in TLS 1.3 |
| Export-grade parameters | Enabled downgrade attacks |
| MD5, SHA-1 for PRF | Broken or deprecated hash functions |
| Static DH key exchange | No forward secrecy |

**Result**: TLS 1.3 supports only a handful of secure cipher suites, all of which provide:
- AEAD encryption (AES-GCM or ChaCha20-Poly1305)
- ECDHE key exchange
- SHA-256 or SHA-384 for the PRF

This eliminates the need for deployers to make complex configuration choices — **all valid TLS 1.3 configurations are secure**.

### 2.5 AEAD-Only Cipher Suites

**Change**: All symmetric encryption in TLS 1.3 uses **authenticated encryption with associated data (AEAD)** modes — specifically AES-GCM and ChaCha20-Poly1305. The MAC-then-Encrypt (CBC) pattern from TLS 1.2 has been eliminated.

**Security rationale**: AEAD provides both confidentiality and integrity in a single primitive, eliminating the complexity and error-proneness of separate encryption and MAC operations. It prevents padding oracle attacks, prevents ciphertext manipulation, and simplifies the record layer design.

### 2.6 Revised Key Derivation with HKDF

**Change**: TLS 1.3 replaced the complex PRF-based key derivation of TLS 1.2 with **HKDF** (HMAC-based Key Derivation Function, RFC 5869), using a "extract-then-expand" construction:

$$
\text{shared\_secret} = \text{HKDF-Extract}(\text{hash}, \text{DH}(\text{client\_key}, \text{server\_key}))
$$

$$
\text{PSK} = \text{HKDF-Expand}(\text{derived\_PSK}, \dots)
$$

$$
\text{secret} = \text{HKDF-Expand}(\text{shared\_secret}, \text{info}, \text{hash\_length})
$$

The key derivation now follows a clear hierarchy:

$$
\text{derived\_PSK} = \text{HKDF-Expand}(\text{master\_secret}, \text{"derived"}, \dots)
$$

$$
\text{shared\_secret} = \text{HKDF-Extract}(\text{PSK}, \text{ECDH})
$$

$$
\text{secret} = \text{HKDF-Expand}(\text{shared\_secret}, \text{info}, \text{length})
$$

**Security rationale**: HKDF is simpler, better-understood, and composable. The extract-then-expand separation allows the handshake to cleanly combine a PSK (from resumption) with ephemeral ECDH material, and provides independent keys for the handshake and application traffic from the same base secret.

### 2.7 Separation of Key Phases

**Change**: TLS 1.3 explicitly defines separate key phases with distinct keys:

- **Early data key** — used for 0-RTT early data (before the handshake is authenticated)
- **Handshake traffic key** — used for encrypted handshake messages
- **Application data key** (client and server write) — used for application data

Each phase uses keys derived from the base secret via HKDF-Expand with different context labels, ensuring key separation and domain separation.

**Security rationale**: This provides a clean, provable key hierarchy and prevents key confusion attacks where a key intended for one purpose is used for another.

### 2.8 Simplified and Unfragmentable Handshake

**Change**: Handshake messages in TLS 1.3 can no longer be fragmented across records — each handshake message is a single, contiguous TLS record (with the exception of the Certificate message, which can contain a chain of certificates, each as a separate inner message).

**Security rationale**: Eliminates ambiguity in message boundaries, simplifies implementations, and removes a source of potential bugs.

### 2.9 Explicit Cryptographic Algorithm Negotiation via Extensions

**Change**: In TLS 1.3, many negotiation parameters have been moved to extensions:

- **KeyShare**: Negotiates ECDHE curves and public keys.
- **Supported Versions**: Negotiates the TLS version.
- **SignatureAlgorithms**: Negotiates signature algorithms for certificate verification.
- **SignatureAlgorithmsCert**: Negotiates signature algorithms for certificate signatures.
- **Supported Groups**: Negotiates elliptic curves.
- **PSKKeyExchangeModes**: Negotiates PSK vs. PSK+ECDHE modes.

**Security rationale**: Extensions are more flexible and future-proof than hardcoding negotiation into the cipher suite definition. The `supported_versions` extension also prevents downgrade attacks, as the server can verify that the client intended to use TLS 1.3 rather than being forced down by an attacker.

### 2.10 Explicit Alert System Improvements

**Change**: TLS 1.3 introduces new alert types and improves the alert system for better diagnostics, such as `decompression_failure`, `bad_certificate`, `certificate_unobtainable`, and others.

**Security rationale**: Better alerts help both implementations and end-users understand why a connection failed, improving security posture and troubleshooting.

---

## 3. Summary Comparison

| Feature | TLS 1.2 | TLS 1.3 |
|---|---|---|
| **Handshake RTTs** | 2-RTT (full), 1-RTT (no FD) | 1-RTT (full), 0-RTT (resumed) |
| **Forward secrecy** | Optional (ECDHE/DHE) | Mandatory (ECDHE) |
| **Handshake encryption** | None (all in clear) | All after ServerHello |
| **Cipher suites** | 200+ options, many broken | 4 AEAD suites (AES-GCM, ChaCha20) |
| **Authentication** | RSA, DHE, ECDHE, ECDSA, PSK | ECDHE, PSK (+ ECDHE) |
| **Key derivation** | Complex PRF (SHA-1 + MD5) | HKDF (extract-then-expand) |
| **Renegotiation** | Supported (insecure) | Not supported (use new connections) |
| **Compression** | Supported (CRIME) | Removed |
| **Fragmentable handshake** | Yes | No |
| **ChangeCipherSpec** | Used | Deprecated (kept only for compatibility) |

---

## 4. Conclusion

TLS 1.3 was needed because TLS 1.2 had become **insecure by default** — the sheer number of supported features made it nearly impossible for deployers to select only the secure options, and the handshake was vulnerable to multiple classes of attacks (downgrade, passive, active). The overhaul achieved three fundamental goals:

1. **Security by default**: All valid configurations are secure; no insecure options exist.
2. **Simplicity by removal**: Over 100 cipher suites reduced to 4 AEAD suites; weak algorithms eliminated.
3. **Performance by design**: 1-RTT full handshake and 0-RTT resumption reduce latency without sacrificing security.

TLS 1.3 represents a maturation of the protocol from a "try everything" design to a **minimal, correct-by-construction** security protocol.
