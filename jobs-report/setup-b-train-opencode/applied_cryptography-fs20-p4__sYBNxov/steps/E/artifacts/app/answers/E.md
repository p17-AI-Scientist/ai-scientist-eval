# Problem 4, Question E — Why TLS 1.3 Was Needed and Its Main Enhancements

## Answer

## 1. Why the Overhaul Was Needed

TLS 1.3 (published as RFC 8446 in August 2018) was not a minor revision but a fundamental redesign of the TLS protocol. This overhaul was driven by over two decades of cryptographic analysis, deployed-vulnerability discovery, and operational experience with TLS 1.2 and its predecessors (SSL 3.0, TLS 1.0, TLS 1.1). The need for TLS 1.3 can be understood through four categories of problems.

### 1.1 Accumulation of Deployed Vulnerabilities

Every TLS version since SSL 3.0 has been broken in practice. The following attacks targeted TLS 1.2 or earlier:

| Attack | Year | Targeted Vulnerability |
|---|---|---|
| POODLE (SSLv3) | 2014 | CBC padding oracle on SSL 3.0 |
| CRIME | 2012 | TLS compression |
| BEAST | 2011 | CBC IV prediction |
| Lucky 13 | 2013 | CBC timing oracle |
| CRIME (HTTP) / BREACH | 2012–2013 | HTTP compression + CBC |
| SWEET32 | 2016 | 64-bit block cipher (3DES) |
| FREAK | 2015 | Weak EXPORT RSA key exchange |
| Logjam | 2015 | Weak EXPORT Diffie–Hellman |
| ROBOT | 2017 | RSA oracle on padding (PKCS#1 v1.5) |
| DROWN | 2016 | Cross-protocol attack on SSLv2 |

These vulnerabilities arose from the inherent complexity of the TLS 1.2 protocol and its many optional features. Every new vulnerability required either a patch (which was often impossible without breaking compatibility) or deprecating an entire class of cipher suites. The cycle of "vulnerability → deprecation → fragmentation" became unsustainable.

### 1.2 Complex Protocol with a Large Attack Surface

TLS 1.2 has over **100 cipher suites** and numerous optional features:

- Multiple encryption modes: CBC (Encrypt-then-MAC), stream ciphers (RC4), block ciphers (DES/3DES), AEAD (AES-GCM).
- Multiple MAC algorithms: MD5, SHA-1, SHA-256, SHA-384.
- Multiple key-exchange methods: RSA key transport, Diffie–Hellman (static and ephemeral, finite-field and elliptic-curve), Fortezza, PSK.
- Compression: optional compression before encryption.
- Renegotiation: allows initiating a new handshake on an existing connection.
- Certificate compression.
- Session resumption via session IDs and session tickets.

This combinatorial explosion of possible configurations made it nearly impossible to ensure that every combination was secure. Attackers only need to find one vulnerable combination, while implementers must secure all of them.

### 1.3 Handshake Privacy Leaks

In TLS 1.2, all handshake messages are sent in plaintext (not encrypted). This means a passive observer on the network can see:

- The server's full certificate chain (revealing the server's identity and which CAs trust it).
- The `ClientHello` extensions, which reveal the client's browser, operating system, supported TLS versions, and cipher suite preferences.
- The server's certificate signature algorithm (revealing the server's key type).
- Sensitive information in the Server Name Indication (SNI) extension, which reveals the hostname the client is connecting to (a privacy concern, especially in the context of censorship and surveillance).

### 1.4 Slow Handshake and Poor Performance

The TLS 1.2 full handshake requires **two round trips** (2-RTT) between client and server before application data can be sent:

1. Client sends `ClientHello`.
2. Server sends `ServerHello`, `Certificate`, `ServerKeyExchange`, `ServerHelloDone`.
3. Client sends `ClientKeyExchange`, `ChangeCipherSpec`, `Finished`.
4. Server sends `ChangeCipherSpec`, `Finished`.

Each round trip adds latency, which is particularly problematic for mobile networks with high latency. In real-world measurements, the TLS handshake itself can account for over 50% of the total connection time for a page load.

### 1.5 Lack of Forward Secrecy by Default

While TLS 1.2 supports ephemeral Diffie–Hellman (DHE/ECDHE), it also supports **RSA key transport**, where the client encrypts the pre-master secret directly with the server's RSA public key. When RSA key transport is used:

$$
\text{pre-master secret} = E_{\text{pub}}^{\text{RSA}}(K)
$$

If the server's long-term RSA private key is compromised (e.g., through theft or future quantum attacks), **all past recorded sessions** can be decrypted. This means that a server that only supports RSA key transport has no forward secrecy, and its entire historical traffic is vulnerable.

In practice, many servers preferred RSA key transport because it was simpler (one fewer round trip) and avoided the computational cost of DH key generation on the server. This meant that **forward secrecy was not the default** in TLS 1.2.

---

## 2. Main Enhancements of TLS 1.3

TLS 1.3 addresses all of the above problems through a comprehensive redesign. Below I describe each enhancement.

### 2.1 Faster Handshake (1-RTT Full, 0-RTT Resumption)

The TLS 1.3 full handshake completes in a **single round trip (1-RTT)**:

1. Client sends `ClientHello` with its key-share parameters (ECDHE public value).
2. Server responds with `ServerHello`, `Certificate`, `ServerKeyExchange` (its ECDHE public value and signature), `CertificateVerify`, and `Finished`.
3. Client sends `Finished`.

The client can start sending application data in the same message as its `Finished` — the first message sent under the handshake traffic keys. This halves the handshake latency compared to TLS 1.2.

For **session resumption**, TLS 1.3 introduces **0-RTT (zero round trip)** data using early data:

- The client stores session parameters (including a PSK derived from the previous handshake) when it disconnects.
- Upon reconnecting, the client sends the PSK in the `ClientHello` along with early application data.
- The server can process this data immediately, without any round trip, using the resumption key.

The 0-RTT data is protected by the PSK but **is vulnerable to replay attacks** (the server may receive the same early data twice). TLS 1.3 requires that 0-RTT data only be sent to idempotent requests (e.g., GET, but not POST), though this is a policy decision left to the application.

### 2.2 Mandatory Forward Secrecy

TLS 1.3 **eliminates all non-ephemeral key exchange methods**. The only key-exchange mechanism is **ephemeral Diffie–Hellman (ECDHE)**. There is no RSA key transport, no static DH, no PSK-only (without DH), and no EXPORT suites.

Because every handshake uses ECDHE, every session has a fresh, short-lived shared secret that is **not derivable from the server's long-term key**. Even if the server's long-term private key is compromised:

$$
\text{shared secret} = \text{ECDH}(\text{ephemeral\_priv}_{\text{client}}, \text{ephemeral\_pub}_{\text{server}})
$$

past sessions cannot be reconstructed, because the ephemeral private keys are discarded after the session. This makes **perfect forward secrecy (PFS) the default and mandatory property** of every TLS 1.3 session.

### 2.3 Simplified Cipher Suite Space

TLS 1.3 reduces the entire cipher suite list to **just three options**, all of which are AEAD-based and ECDHE-only:

| Cipher Suite | AEAD Cipher | Hash |
|---|---|---|
| `TLS_AES_256_GCM_SHA384` | AES-256-GCM | SHA-384 |
| `TLS_AES_128_GCM_SHA256` | AES-128-GCM | SHA-256 |
| `TLS_CHACHA20_POLY1305_SHA256` | ChaCha20-Poly1305 | SHA-256 |

This dramatic simplification eliminates:

- **All CBC-mode ciphers** — vulnerable to padding oracle attacks (BEAST, Lucky 13).
- **All stream ciphers (RC4)** — statistically biased keystream (RFC 7465).
- **All block ciphers with 64-bit blocks** (DES, 3DES) — vulnerable to SWEET32 birthday attacks.
- **All MD5 and SHA-1 based MACs** — broken hash functions.
- **All non-AEAD combinations** — TLS 1.3 only uses authenticated encryption.
- **All static key exchange** — mandatory ECDHE only.
- **All RSA key transport** — no pre-master secret sent under RSA encryption.
- **All export-grade ciphers** — removed entirely.
- **All NULL (unencrypted) suites** — no option for no encryption.
- **Compression** — CRIME/BREACH vulnerabilities.
- **Renegotiation** — removed entirely; TLS 1.3 uses a separate extension for this purpose if needed.

### 2.4 Authenticated Encryption with Associated Data (AEAD) Only

TLS 1.3 exclusively uses **AEAD cipher constructions** (AES-GCM and ChaCha20-Poly1305). In these constructions, encryption and authentication are combined into a single operation:

$$
(C, \text{tag}) = \text{AEAD-Encrypt}(K, \text{nonce}, M, \text{AAD})
$$

where:
- $K$ is the AEAD key,
- $\text{nonce}$ is the per-record nonce (derived from the handshake traffic secret and a per-record counter),
- $M$ is the plaintext,
- $\text{AAD}$ is additional authenticated data (typically the record header: content type, version, and sequence number).

This eliminates the "mac-then-encrypt" and "encrypt-then-mac" modes of TLS 1.2, which were sources of subtle implementation errors and vulnerability classes (e.g., padding oracle attacks on CBC + MAC). AEAD guarantees both **confidentiality** (IND-CPA) and **integrity** (INT-CTXT) simultaneously, and its security proof is simpler.

### 2.5 Encrypted Handshake (Handshake Transparency)

One of the most significant architectural changes in TLS 1.3 is that **most handshake messages are encrypted**, unlike TLS 1.2 where all handshake messages are sent in plaintext.

In TLS 1.3, after the `ServerHello` is received, both client and server derive handshake traffic keys. From that point on, the following messages are encrypted:

- Server's `Certificate` (the server's identity certificate chain is hidden from passive observers).
- Server's `CertificateVerify` (the server's signature is encrypted).
- Server's `Finished` (encrypted).
- Client's `Certificate` (if present, encrypted).
- Client's `CertificateVerify` (encrypted).
- Client's `Finished` (encrypted).

Only the `ClientHello` and `ServerHello` remain unencrypted, because they are needed to negotiate the cipher suite and establish the keys for encrypting the subsequent messages.

This provides several benefits:

1. **Privacy of server identity**: A passive observer cannot see which server the client is connecting to (the certificate chain is encrypted).
2. **Resistance to fingerprinting**: Previously, TLS fingerprinting (JA3/JA4) could identify a client's browser and operating system from the plaintext `ClientHello`. TLS 1.3 still leaves the `ClientHello` unencrypted (including extensions), so some fingerprinting remains possible, but the handshake transcript from the server's perspective is now opaque.
3. **Censorship resistance**: In countries where HTTPS connections to specific hosts are blocked, encrypting the handshake makes it harder for censors to identify and block targeted servers.

### 2.6 Removal of ChangeCipherSpec

In TLS 1.2, the `ChangeCipherSpec` protocol was a separate, single-byte message that served as a signaling mechanism to indicate that subsequent records would be encrypted. It was an **out-of-band signal** that could be ignored or confused, leading to implementation errors.

TLS 1.3 **eliminates `ChangeCipherSpec` entirely**. The transition from handshake keys to application data keys is handled implicitly by the TLS 1.3 key schedule and the handshake message flow. The `ChangeCipherSpec` record is still present in the protocol wire format for compatibility (it is ignored if received in TLS 1.3), but it carries no semantic meaning.

### 2.7 Explicit and Transparent Key Derivation

TLS 1.3 replaces the complex key derivation of TLS 1.2 (which mixed the pre-master secret, client random, and server random through MD5 and SHA-1 in a "PRF" function) with a clean, well-understood **HKDF-based key derivation**:

$$
\text{derived\_secret} = \text{HKDF-Extract}(\text{salt}, \text{input\_keying\_material})
$$

$$
\text{traffic\_secret} = \text{HKDF-Expand}(\text{derived\_secret}, \text{info}, \text{length})
$$

$$
(\text{key}, \text{nonce}) = \text{expand\_with\_label}(\text{traffic\_secret}, \text{"key"}, \text{"nonce"}, \text{AEAD\_KEY\_SIZE})
$$

The HKDF (RFC 5869) is built from HMAC-SHA256 or HMAC-SHA384 (depending on the cipher suite), which are well-analyzed and provably secure. This provides a clean, modular, and auditable key derivation process.

### 2.8 Forward Secret ECDHE with Client Key Share in ClientHello

In TLS 1.2, the client waited for the server to send its key-exchange parameters before sending its own, requiring two round trips. In TLS 1.3, the client **sends its ECDHE public value in the `ClientHello`**:

$$
\text{ClientHello.key\_share} = (g^a \bmod p, \text{group})
$$

The server responds with its own ECDHE public value:

$$
\text{ServerHello.key\_share} = (g^b \bmod p, \text{group})
$$

Both sides then compute the shared secret:

$$
\text{shared secret} = (g^b)^a \bmod p = (g^a)^b \bmod p = g^{ab} \bmod p
$$

This "simultaneous" key exchange enables the 1-RTT handshake. Additionally, the client can send **multiple key shares** (for different curves) in the `ClientHello`, and the server selects one. This provides **algorithm agility**: the client can signal support for multiple curves, and the server picks the preferred one, without a round trip for negotiation.

### 2.9 HelloRetryRequest

If the server cannot accept any of the client's key shares (e.g., it does not support any of the client's curves), it sends a **`HelloRetryRequest`** message (which replaces the old `ServerKeyExchange` in the flow) to request a new `ClientHello` with a compatible key share. This mechanism preserves 1-RTT for the common case while handling edge cases correctly:

1. Client sends `ClientHello` with key shares for P-256, X25519.
2. Server sends `HelloRetryRequest` (choosing X25519).
3. Client sends `ClientHello` with X25519 key share.
4. Server sends `ServerHello`, `Certificate`, etc.

This is a 2-RTT worst case but only 1-RTT for the common case where the server supports at least one of the client's preferred curves.

### 2.10 Improved Session Resumption

TLS 1.3 replaces the session ID mechanism of TLS 1.2 with **PSK-based resumption** using two modes:

1. **PSK-only resumption** (similar to TLS 1.2 session tickets): The server gives the client a ticket containing the session state. On resumption, the client presents the ticket (as a PSK identity) and the session resumption key is derived from it.

2. **PSK + ECDHE resumption** (the default): In addition to the PSK, the client and server perform a fresh ECDHE exchange during the resumption handshake. This provides **forward secrecy for resumed sessions**, which is a significant improvement over TLS 1.2 session resumption where the session resumption key was derived solely from the previous session's master secret.

The key derivation for PSK + ECDHE combines the PSK with the ECDHE shared secret:

$$
\text{shared\_secret}_{\text{final}} = \text{HKDF-Expand}(\text{ECDHE\_secret} \parallel \text{PSK}, \text{info}, \text{length})
$$

This ensures that even if the PSK is later compromised, past ECDHE-generated sessions remain secure, and even if the ECDHE ephemeral keys are compromised, the PSK provides an additional layer of security.

### 2.11 Explicit Renegotiation via Extended RSA-Signing

Renegotiation was a source of vulnerabilities in TLS 1.2 (the renegotiation attack, CVE-2009-3555). TLS 1.3 eliminates the old renegotiation mechanism entirely. Instead, it introduces a new mechanism:

- The first handshake carries a **`key_share` extension** and the server responds.
- To start a new cryptographic context on the same connection, the client and server perform a **new handshake** using the `psk_key_exchange_modes` extension and a new set of keys, rather than renegotiating within the same handshake.

This "connect-then-reconnect" model (or using Application-Layer Protocol Negotiation, ALPN, with a new connection) is cleaner and avoids the known vulnerabilities of TLS 1.2 renegotiation.

---

## 3. Summary of Enhancements

| Issue in TLS 1.2 | TLS 1.3 Solution |
|---|---|
| Slow 2-RTT handshake | 1-RTT full handshake; 0-RTT resumption |
| Vulnerable to BEAST, Lucky 13, POODLE | No CBC ciphers; only AEAD ciphers |
| Vulnerable to CRIME, BREACH | No compression |
| Vulnerable to FREAK, Logjam | No EXPORT suites; mandatory ECDHE |
| Vulnerable to ROBOT | No RSA key transport; no PKCS#1 v1.5 padding |
| Vulnerable to SWEET32 | No 64-bit block ciphers |
| Vulnerable to DROWN | No SSLv2 or weak RSA keys |
| RC4 and MD5 still possible | Only AES-GCM and ChaCha20-Poly1305 |
| No forward secrecy by default | Mandatory ECDHE (forward secrecy always) |
| Handshake in plaintext | Most handshake encrypted |
| Large cipher suite space (100+ suites) | Only 3 cipher suites |
| ChangeCipherSpec signaling | Removed; implicit key transitions |
| Weak PRF (MD5+SHA-1 mix) | HKDF-SHA256/SHA384 |
| Session resumption lacks PFS | PSK + ECDHE provides PFS for resumed sessions |

---

## 4. Conclusion

TLS 1.3 was needed because TLS 1.2's decades-old design could no longer absorb new vulnerabilities through deprecation. Each new attack required removing cipher suites, deprecating extensions, or adding complex mitigations, creating a fragmented and confusing protocol. TLS 1.3's approach was to **strip the protocol down to only what is necessary and provably secure**, eliminating legacy complexity entirely rather than patching it. The result is a protocol that is faster, simpler, more secure by default, and provably forward-secret — a necessary evolution for a protocol that secures the vast majority of Internet traffic.
