# Problem 4E — Why TLS 1.3 Was Needed and Its Main Enhancements

## 1. Why the Overhaul Was Needed

TLS 1.3 was designed to address the accumulating security, performance, and complexity problems of TLS 1.0 (1999), TLS 1.1 (2006), and TLS 1.2 (2008). The need for a major overhaul arose from three categories of pressure:

### 1.1 Accumulation of Vulnerabilities in TLS 1.2

TLS 1.2 itself is cryptographically sound in principle, but its flexibility — which was a strength when it was designed — became a liability as new attacks were discovered:

- **BEAST (2011)**: Exploits predictable IVs in CBC-mode ciphers in TLS 1.0.
- **POODLE (2014)**: Exploits CBC-mode padding in SSL 3.0 / TLS 1.0.
- **Lucky13 (2013)**: Timing side-channel on CBC + MAC.
- **RC4 biases**: RC4 stream cipher output has known statistical biases exploitable in TLS.
- **Export attacks (FREAK, Logjam, 2015)**: Exploit weak EXPORT cipher suites and small DHE groups.
- **Padding oracle attacks**: Repeatedly discovered in CBC-based constructions.

Each of these required **incremental fixes** — deprecating CBC, deprecating RC4, adding Encrypt-then-MAC, removing EXPORT suites — but these were band-aids on a protocol with an underpinning architecture that allowed them in the first place.

### 1.2 Performance Bottlenecks

TLS 1.2 requires **one round trip** (RTT) before encrypted application data can be sent:

1. `ClientHello` (client → server)
2. `ServerHello` + `Certificate` + `ServerKeyExchange` + `ServerHelloDone` (server → client)
3. `ClientKeyExchange` + `ChangeCipherSpec` + `Finished` (client → server)
4. **Now** encrypted application data can be sent.

For latency-sensitive applications (web browsing, mobile apps), each extra RTT is noticeable. The one-round-trip handshake was already considered suboptimal, and there was no efficient way to achieve zero round-trips without the security trade-offs of early data.

### 1.3 Protocol Complexity and Implementation Burden

TLS 1.2 had:
- **~60 cipher suite definitions**, including many weak combinations (CBC + HMAC, stream ciphers, etc.).
- **Multiple handshake message formats** that changed between TLS 1.0 and TLS 1.2.
- **Separate negotiation of key exchange, authentication, encryption, and MAC**, with complex cross-dependencies (the server had to ensure the client supported the selected signature algorithm and group).
- **Two different modes of the ChangeCipherSpec message** (TLS 1.0/1.1 vs. TLS 1.2), leading to parsing ambiguity.
- **Renegotiation** that was vulnerable to prefix-injection attacks, requiring a separate renegotiation extension.

This complexity led to widespread implementation bugs and made formal verification of TLS implementations extremely difficult.

### 1.4 Privacy Concerns

TLS 1.2 leaks sensitive information in plaintext during the handshake:
- The server certificate is sent in the clear.
- The client's supported cipher suites reveal software fingerprints.
- No mechanism existed for encrypted extensions during the handshake.

## 2. Main Enhancements of TLS 1.3

### 2.1 Simplified Cipher Suite Architecture

TLS 1.3 reduces the cipher suite list to **exactly three options**:

| Cipher Suite | Encryption | Hash |
|---|---|---|
| TLS_AES_128_GCM_SHA256 | AES-128-GCM | SHA-256 |
| TLS_AES_256_GCM_SHA384 | AES-256-GCM | SHA-384 |
| TLS_CHACHA20_POLY1305_SHA256 | ChaCha20-Poly1305 | SHA-256 |

All TLS 1.3 cipher suites use:
- **ECDHE key exchange** (mandatory, no RSA key transport).
- **AEAD encryption** (no CBC, no stream ciphers, no separate MAC).

Key exchange groups and signature algorithms are negotiated via **separate extensions** (`supported_groups`, `signature_algorithms`), rather than being bundled into cipher suite identifiers. This eliminates entire categories of vulnerable combinations.

### 2.1 Mandatory Forward Secrecy

TLS 1.3 **requires** ephemeral key exchange (ECDHE). The old RSA key transport cipher suites (e.g., `TLS_RSA_WITH_AES_128_CBC_SHA`) are **completely removed**. This means:

- Every TLS 1.3 session has **forward secrecy by default**.
- Compromising the server's long-term private key does not allow decryption of any past session.
- No possibility of "non-forward-secret" misconfiguration.

### 2.3 1-RTT Handshake (Reduced Round-Trip Time)

TLS 1.3 supports **zero round-trip** resumed connections and **one round-trip** full handshakes:

**Full 1-RTT handshake:**

```
Client                               Server
  │                                   │
  │─── ClientHello (with key share) ──▶│
  │                                   │
  │◀── ServerHello ───────────────────│
  │◀── EncryptedExtensions ───────────│
  │◀── Certificate ───────────────────│
  │◀── CertificateVerify ─────────────│
  │◀── Finished ──────────────────────│
  │                                   │
  │─── Finished ──────────────────────▶│
  │─── Application Data ──────────────▶│  ← client sends encrypted data in same RTT
```

The client can send the first encrypted application data message (`Finished` + data) **in the same round-trip** as it sends `ClientHello`. This halves the latency for a full handshake compared to TLS 1.2's two-round-trip (client → server → client → server data) pattern.

**Note**: The TLS 1.3 handshake described above uses a **1-RTT** full handshake. A 0-RTT mode is also available for resumed connections (see below), but at the cost of replay risk.

### 2.4 0-RTT Early Data

For resumed connections, TLS 1.3 supports sending application data **without waiting for the handshake to complete** — this is the **0-RTT mode**:

- The client includes a **pre-shared key (PSK)** derived from the previous session's resumption ticket.
- The client can send `early_data` (application data) along with the `ClientHello`.
- The server may choose to accept or reject the early data.

**Trade-off**: 0-RTT data is replayable — an attacker who intercepts the early data can resend it to the server. Applications must ensure that early data is idempotent (e.g., GET requests) or implement application-layer replay protection.

### 2.5 Encrypted Handshake

In TLS 1.2, nearly all handshake messages are in plaintext, exposing:
- Server identity (certificate).
- Key exchange parameters.
- Client identity (if client certificates are used).

TLS 1.3 moves the handshake into **two phases**:

1. **Unencrypted phase** (`ClientHello`, `ServerHello`): Allows middleboxes (proxies, firewalls) to inspect connection parameters (SNI, ALPN) for compatibility.
2. **Encrypted phase** (`EncryptedExtensions`, `Certificate`, `CertificateVerify`, `Finished`): All remaining handshake messages are encrypted with keys derived from the ECDHE shared secret.

This means that passive eavesdroppers cannot learn the server's certificate, the key exchange parameters, or the client's certificate — a significant privacy improvement.

### 2.6 Removal of Problematic Cryptographic Features

TLS 1.3 removes every feature that had been shown to cause problems:

| Removed Feature | Reason |
|---|---|
| RSA key transport | No forward secrecy; factoring vulnerable in EXPORT case |
| Static Diffie-Hellman | No forward secrecy |
| CBC-mode ciphers | Padding oracle attacks (POODLE, Lucky13) |
| RC4 stream cipher | Statistical biases in keystream |
| Export-grade cryptography | Trivially breakable; downgrade attacks |
| Renegotiation | Prefix-injection attacks |
| Compression (CRIME) | Memory-leak side channel |
| ChangeCipherSpec (as a protocol) | Parsing ambiguity; unnecessary |
| MD5 and SHA-1 in handshake | Cryptographically weak hash functions |
| Unencrypted extensions | Privacy concerns; SNI already encrypted in TLS 1.3's encrypted phase |
| Explicit IVs for CBC | BEAST attack |

This simplification dramatically reduces the attack surface and implementation complexity.

### 2.7 Explicit Key Confirmation (Finished Message Redesign)

In TLS 1.2, the `Finished` message is sent in plaintext (before traffic keys are derived), limiting its value. In TLS 1.3:

- **Both** client and server send `Finished` **encrypted** with the derived keys.
- The `verify_data` field of `Finished` is computed as `HKDF-Expand-Label(hash, key, "finished", "")`, derived from the full handshake transcript.
- This ensures **bidirectional key confirmation**: each party proves it derived the same keys as the other party, and that no tampering occurred during the handshake.

### 2.8 Improved Key Schedule (HKDF-Based)

TLS 1.3 replaces the old PRF (pseudo-random function) based on MD5+SHA-1 with **HKDF (HMAC-based Key Derivation Function)**:

```
derived_secret = HKDF-Expand-Label(hash, secret, "derived", "")

shared_secret = ECDHE(client_key, server_key)

pre_master_secret = HKDF-Extract(0, shared_secret)

master_secret = HKDF-Expand-Label(hash, pre_master_secret,
                                  "derived", "")

traffic_secret = HKDF-Expand-Label(hash, master_secret,
                                   "traffic upd", "")

derived_key = HKDF-Expand-Label(hash, traffic_secret,
                                "key", "")

iv = HKDF-Expand-Label(hash, traffic_secret,
                       "iv", "")
```

The HKDF construction provides:
- **Modularity**: Key derivation is a clear, separate step.
- **Separation of extract and expand phases**: The extract phase absorbs entropy from the ECDHE shared secret.
- **Forward secrecy integration**: The ECDHE shared secret is used as the input to HKDF, so if the long-term key is compromised, previous sessions are still safe.
- **Clear key separation**: Separate keys for client and server, for encryption and for the next-epoch update.

### 2.9 Key Update Mechanism

TLS 1.3 introduces a **key update** mechanism that allows either party to request new traffic keys for an active session, without renegotiating the entire handshake:

- Either party sends a `KeyUpdate` message.
- This triggers a key derivation refresh: new traffic keys are derived from the existing keys.
- This is useful for long-lived connections to achieve **post-compromise security** (also called "future secrecy").

### 2.10 Clean Closure (ChangeCipherSpec Removed)

The `ChangeCipherSpec` message is eliminated from TLS 1.3 as a standalone protocol. Instead:
- The transition from handshake to application data is **implicit** when the first encrypted `Finished` message is sent and verified.
- Connection closure uses an `alert` record with `close_notify`, which is encrypted and authenticated, providing a clean, secure shutdown.

## 3. Summary Comparison

| Feature | TLS 1.0 / 1.1 / 1.2 | TLS 1.3 |
|---|---|---|
| Cipher suites | ~60, including weak combos | 3, all AEAD + ECDHE |
| Mandatory forward secrecy | No (RSA key transport allowed) | Yes (ECDHE required) |
| Handshake RTTs | 1 RTT for full, 0 RTT for resumption (complex) | 1 RTT for full, 0 RTT for resumed |
| Early data | Not supported | 0-RTT with replay risk |
| Handshake encryption | Plaintext (except for PSK-ESTABLISHED resumption) | Encrypted after ServerHello |
| Key exchange | RSA, DHE, ECDHE, Static DH | ECDHE only |
| Encryption | CBC, AEAD, stream ciphers | AEAD only |
| Hash | MD5, SHA-1, SHA-256, SHA-384 | SHA-256, SHA-384 |
| Renegotiation | Separate extension (buggy) | Eliminated; use key update |
| ChangeCipherSpec | Standalone protocol | Eliminated |
| Export suites | Supported | Eliminated |
| Compression | Supported (CRIME attack) | Eliminated |
| Key confirmation | Unencrypted `Finished` | Encrypted `Finished` from both sides |

## 4. Conclusion

The TLS 1.3 overhaul was necessary because the accumulated incremental fixes to TLS 1.2 were insufficient — vulnerabilities kept appearing in the complex feature set of TLS 1.0–1.2. TLS 1.3 takes a **radical simplification approach**: remove features entirely rather than fixing them incrementally. The result is a protocol that is provably more secure by construction (mandatory forward secrecy, AEAD-only, encrypted handshake), faster (1-RTT full handshake, 0-RTT resumed), and significantly easier to implement correctly (only 3 cipher suites, no renegotiation, no CBC).
