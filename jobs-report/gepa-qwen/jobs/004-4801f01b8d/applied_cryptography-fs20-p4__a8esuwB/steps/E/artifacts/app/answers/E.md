# Problem 4 — Question E: TLS 1.3 — Rationale and Main Enhancements

## 1. Why TLS 1.3 Was Needed

TLS 1.3 (specified in RFC 8446, finalized in August 2018) was not merely an incremental update — it was a **fundamental redesign** of the TLS protocol driven by the realization that TLS 1.2, despite being a significant improvement over TLS 1.1 and earlier versions, had accumulated a substantial set of **design flaws, legacy baggage, and attack surface** that could not be resolved through minor patches. The need for overhaul arose from several converging pressures:

### 1.1 Decades of Accumulated Vulnerabilities

TLS 1.0 (RFC 2246, 1999) and TLS 1.2 (RFC 5246, 2008) had accumulated vulnerabilities over nearly two decades that could not be fixed in place:

| Attack | Year | TLS Version | Description |
|--------|------|-------------|-------------|
| BEAST | 2011 | TLS 1.0–1.2 | CBC padding attack exploiting predictable IVs |
| POODLE | 2014 | TLS 1.0–1.2 (incl. SSL 3.0) | CBC fallback attack (SSLv3) or CBC padding |
| CRIME | 2012 | TLS 1.0–1.2 | Compression-based side-channel (TLS compression) |
| BREACH | 2013 | TLS 1.0–1.2 | HTTP compression-based side-channel |
| FREAK | 2015 | TLS 1.0–1.2 | RSA EXPORT downgrade attack |
| Logjam | 2015 | TLS 1.0–1.2 | DH EXPORT downgrade attack |
| SWEET32 | 2016 | TLS 1.0–1.2 | 64-bit block size birthday attack on 3DES |
| Lucky13 | 2013 | TLS 1.0–1.2 | Timing attack on CBC MAC computation |

The fundamental problem was that TLS 1.2's design — particularly **CBC mode encryption, protocol compression, EXPORT cipher suites, and RSA key transport** — created conditions that invited cryptanalytic attacks. Fixing each individually through extensions was unsustainable: by the time one vulnerability was patched, another was found. The protocol had become a patchwork of mitigations layered on top of an architecture that was fundamentally incompatible with modern security requirements.

### 1.2 The Problem of "Cipher Suite Fragility"

As discussed in Question C, the cipher suite negotiation mechanism in TLS 1.2 allowed servers to inadvertently advertise weak suites (RC4, 3DES, EXPORT), which then became the target of downgrade attacks. This showed that **the protocol design itself encouraged misconfiguration** rather than enforcing security-by-default. Each weak cipher suite added a new attack surface, and the proliferation of cipher suites (over 100 defined in TLS 1.2) made comprehensive security auditing nearly impossible.

### 1.3 Privacy Concerns: Server Identity Exposure

In TLS 1.2, all handshake messages except the final Finished message are sent in **plaintext**, including:
- The server's **certificate** (revealing its identity)
- The server's **public key parameters** (revealing the key exchange type)
- The server's **certificate verification signature**

This meant that an eavesdropper could always determine which server a client was connecting to, even without being able to read the application data. This was a serious concern for privacy (e.g., in Tor exit nodes or on public networks) and for preventing traffic analysis.

### 1.4 Performance: The Two-Round-Trip Cost

TLS 1.2's full handshake requires **two round-trips** (2-RTT) between client and server before application data can be sent:

```
Client → Server: ClientHello
Client ← Server: ServerHello, Certificate, ServerKeyExchange, ServerHelloDone
Client → Server: ClientKeyExchange, ChangeCipherSpec, Finished
Client ← Server: ChangeCipherSpec, Finished
Client → Server: Application Data
```

This 2-RTT latency is significant for web performance (HTTP requests are latency-sensitive), and it was recognized that the protocol should support faster handshakes. TLS 1.1 introduced session resumption (1-RTT) but the full handshake still required 2-RTT.

### 1.5 Protocol Complexity and Implementation Diversity

TLS 1.2 was designed with an **extensible but open-ended** extension mechanism. While extensibility is valuable, the lack of a disciplined approach to extension handling led to:
- Ambiguity about which extensions are compatible
- Inconsistent implementation behavior
- Extensions that weakened security when combined (e.g., renegotiation without extended_master_secret)

The TLS working group recognized that a more **rigorous, opinionated protocol** would be easier to implement correctly and reason about cryptographically.

---

## 2. Main Enhancements of TLS 1.3

TLS 1.3 introduces several major enhancements over TLS 1.2. These can be grouped into five categories: security simplification, privacy improvements, performance improvements, key derivation improvements, and handshake redesign.

### 2.1 Security Simplification: Eliminating Weak Cryptography

TLS 1.3 **removed all known-weak algorithms and features** from the specification. This was a deliberate design choice to make the protocol "secure by default" rather than relying on administrators to correctly configure cipher suites.

**Algorithms removed:**
| Removed | Reason |
|---------|--------|
| **RSA key transport** | No forward secrecy; vulnerable to FREAK-class attacks |
| **CBC mode ciphers** | Vulnerable to BEAST, POODLE, Lucky13, SWEET32 |
| **RC4** | Statistically biased keystream, broken at the algorithm level |
| **3DES** | 64-bit block size vulnerable to Sweet32; slow |
| **DES** | 56-bit key trivially brute-forced |
| **Static DH / static ECDH** | No forward secrecy |
| **Export cipher suites** | Trivially weak keys; downgrade attack vector |
| **Compression** | Vulnerable to CRIME attack |
| **Explicit IVs for CBC** | Predictable IVs led to BEAST |
| **SHA-1 and MD5 as PRF** | Broken hash functions |
| **Renegotiation** | Vulnerable to client-initiated MITM (CVE-2009-3555) |

**Remaining cipher suites (only 3):**
```
TLS_AES_128_GCM_SHA256
TLS_AES_256_GCM_SHA384
TLS_CHACHA20_POLY1305_SHA256
```
(Plus optional: `TLS_AES_128_CCM_SHA256` and `TLS_AES_128_CCM_8_SHA256` for constrained environments.)

**Remaining key exchange (only (EC)DHE):**
All key exchange in TLS 1.3 uses **ephemeral Diffie-Hellman** — either finite-field DHE or elliptic-curve ECDHE. This guarantees **forward secrecy by design**: even if the server's long-term private key is compromised, past sessions cannot be decrypted.

**Remaining MAC/PRF (AEAD only):**
All encryption uses **AEAD** (Authenticated Encryption with Associated Data) ciphersuites. There is no separate MAC step — integrity is provided natively by the AEAD construction (GCM or Poly1305), eliminating entire classes of MAC-then-Encrypt or Encrypt-then-MAC implementation errors.

### 2.2 Privacy: Encrypted Handshake

In TLS 1.3, **the server's certificate and keying material are encrypted**, protecting the server's identity from passive eavesdroppers.

**TLS 1.2 handshake visibility:**
```
Unencrypted: ClientHello, ServerHello, Certificate, ServerKeyExchange, ServerHelloDone, ClientKeyExchange, ChangeCipherSpec, Finished
Encrypted:   (only Application Data)
```

**TLS 1.3 handshake visibility:**
```
Unencrypted: ClientHello (only), ServerHello
Encrypted:   EncryptedExtensions, Certificate, CertificateVerify, Finished
             ClientCertificate, CertificateVerify, Finished
```

The **EncryptedExtensions** message is the first to be encrypted. This is made possible by TLS 1.3's **incremental key schedule** (see Section 2.4): the server can derive handshake keys from the key exchange material in the ClientHello without waiting for the client's Finished message. This is the design enabler that makes encrypted handshakes practical.

**What the ClientHello still reveals:**
- The client's supported cipher suites (encrypted with the selected AEAD algorithm)
- The client's supported groups (elliptic curves)
- The client's supported signature algorithms
- The client's **key share** (its ephemeral DH public key) — this is unencrypted

The key share being visible means that an eavesdropper can infer which elliptic curves the client supports, but cannot see the server's certificate or the client's certificate.

### 2.3 Performance: 0-RTT and Reduced RTT

#### 2.3.1 1-RTT Full Handshake

TLS 1.3's full handshake completes in **one round-trip** (1-RTT), compared to TLS 1.2's 2-RTT:

```
Client → Server: ClientHello (with key_share)
Client ← Server: ServerHello, EncryptedExtensions, Certificate, CertificateVerify, Finished
Client → Server: Finished
Client ← Server: Application Data
Client → Server: Application Data    ← client can send data immediately!
```

The key innovation: the **client includes its key share in the ClientHello** rather than waiting for the server's ServerKeyExchange. This eliminates one round-trip because the server can begin key derivation as soon as it receives the ClientHello.

Additionally, the **client can send Application Data immediately** after receiving the server's Finished message (often called "early" or "1-RTT data"). This data is sent under the handshake keys (not the application data keys), which means it is not encrypted with 0-RTT keys (see below), but it does allow data to flow in the first round-trip.

#### 2.3.2 0-RTT Resumption

For connections that **resume** a previously established session, TLS 1.3 supports **0-RTT (zero round-trip time)** data:

```
Client → Server: ClientHello (with resumption_ticket + key_share), Early Data
Client ← Server: ServerHello, ...
```

The client sends its Application Data **along with the ClientHello**, without waiting for any response. This data is encrypted with a separate **early data key** derived from the session ticket.

**Security trade-off of 0-RTT:** 0-RTT data is vulnerable to **replay attacks** — an attacker who intercepts the early data can retransmit it to the server. TLS 1.3 mitigates this by:
- Not including the PSK identity in the Finished message (so the server cannot distinguish 0-RTT data from normal data)
- Requiring applications to make 0-RTT data idempotent (safe to replay)
- Limiting the time window during which a ticket is valid for 0-RTT (typically 5 minutes, configurable)

0-RTT is explicitly intended for **safe, idempotent** requests (e.g., GET requests, health checks) and must not be used for operations with side effects (e.g., payment processing, state changes).

### 2.4 Key Derivation: HKDF-Based Key Schedule

TLS 1.3 replaces TLS 1.2's custom PRF-based key derivation with a **structured, modular key schedule** based on **HKDF (HMAC-based Key Derivation Function)** defined in RFC 5869.

**TLS 1.2 key derivation (custom PRF):**
```
pre_master_secret = function of key exchange
master_secret = PRF(pre_master_secret, "master secret", random...)
key_block = PRF(master_secret, "key expansion", random...)
```

**TLS 1.3 key derivation (HKDF-based):**
```
0 = Hash(empty_string)
derived = HKDF-Expand(0, "derived", 16, HashLen)
server_handshake_traffic_secret = HKDF-Extract(derived, (ec)dh_secret)
server_traffic_secret_0 = HKDF-Expand(server_handshake_traffic_secret,
                                      "server traffic", Hash(Handshake Context), HashLen)
early_secret = HKDF-Extract(derived, early_secret_input)
deriving_key = HKDF-Expand(early_secret, "derived", 16, HashLen)
```

The key improvements:
1. **Separate secrets for each phase**: early_secret, handshake_secret, and application_traffic_secret are derived separately, each with its own key stream. This prevents key mixing between handshake and application phases.
2. **Per-direction keys**: Separate keys for client-to-server and server-to-client in each phase (handshake and application traffic), replacing the dual key/IV structure of TLS 1.2.
3. **Post-handshake key update**: The KeyUpdate message (new in TLS 1.3) allows either party to trigger a key change without renegotiation, maintaining cryptographic freshness.
4. **Explicit key derivation transparency**: The HKDF structure makes the key derivation process clear and auditable, reducing the chance of implementation errors.

### 2.5 Handshake Redesign: Clean Separation of Concerns

TLS 1.3 restructured the handshake protocol to eliminate ambiguities and simplify both implementation and security analysis.

#### 2.5.1 Simplified Message Set

TLS 1.2 had **15+ handshake message types** with complex interdependencies. TLS 1.3 reduces this to a cleaner set:

| TLS 1.2 Message | TLS 1.3 Status | Notes |
|-----------------|----------------|-------|
| ClientHello | ✓ (same) | Now includes key_share |
| ServerHello | ✓ (same) | Simplified (no cipher suite negotiation in the traditional sense) |
| HelloRetryRequest | New | Replaces ServerKeyExchange in certain cases |
| EncryptedExtensions | New | Non-cryptographic extensions, first encrypted message |
| CertificateRequest | Modified | Now in EncryptedExtensions context |
| Certificate | ✓ (modified) | Now encrypted (after EncryptedExtensions) |
| CertificateVerify | ✓ (modified) | Now encrypted |
| ServerKeyExchange | Removed | Function absorbed by EncryptedExtensions and key_share |
| ClientKeyExchange | Removed | Key share was in ClientHello |
| ServerHelloDone | Removed | Redundant; server continues with EncryptedExtensions |
| ChangeCipherSpec | Removed | Replaced by protocol-level key schedule |
| Finished | ✓ (modified) | Now encrypted |
| NewSessionTicket | Modified | Part of normal handshake flow |

#### 2.5.2 Removal of ChangeCipherSpec

In TLS 1.2, **ChangeCipherSpec** was a separate, single-byte message that signaled "the next record will be encrypted." It was originally introduced in TLS 1.1 as a "security fix" for a renegotiation vulnerability, but it was never a real protocol — just a signal with no cryptographic meaning.

TLS 1.3 **eliminates ChangeCipherSpec entirely**. The key schedule handles transitions between encrypted and unencrypted records transparently. This is possible because TLS 1.3's incremental key derivation allows the server to derive encryption keys from the ClientHello's key share, before receiving the client's Finished message.

#### 2.5.3 HelloRetryRequest

TLS 1.3 introduces the **HelloRetryRequest** to handle the case where the server does not support any of the key shares offered by the client. Instead of sending a ServerHello with an empty cipher_suite (as in TLS 1.2, which confused some implementations), the server sends a HelloRetryRequest that explicitly specifies which group it prefers:

```
ClientHello (key_share: secp256r1, X25519)
→ HelloRetryRequest (selected_group: X25519)
ClientHello (key_share: X25519)
→ ServerHello...
```

This avoids the need for a second round-trip that TLS 1.2 required for key share mismatches.

#### 2.5.4 Explicit Transcript Binding

Every handshake message in TLS 1.3 is **implicitly bound to the handshake transcript** through the `Finished` message. In TLS 1.2, the Finished message contained a MAC over the handshake transcript, but the transcript definition was implementation-dependent (different implementations included different subsets of handshake messages). TLS 1.3 explicitly defines the transcript for each phase, making it unambiguous and eliminating a class of implementation vulnerabilities.

### 2.6 Renegotiation Removed, Handshake Integrity Strengthened

#### 2.6.1 In-Band Renegotiation Eliminated

TLS 1.2's in-band renegotiation (the ability to start a new handshake mid-connection) was vulnerable to a **plaintext injection attack** (CVE-2009-3555): an attacker could inject plaintext before a renegotiated handshake, making it appear as if the application data originated from the client. The "fix" was the Extended Master Secret extension, which bound the master secret to the handshake transcript.

TLS 1.3 **completely eliminates renegotiation**. If a key update is needed, the KeyUpdate message is used. If a new connection is needed, the client opens a new TCP connection (or uses HTTP/2 multiplexing). This eliminates the plaintext injection attack class entirely.

#### 2.6.2 KeyUpdate for Key Freshness

TLS 1.3 introduces the **KeyUpdate** message, which allows either party to request a change of keys without performing a new handshake:

```
Client → Server: KeyUpdate (update_requested = TRUE)
Client ← Server: KeyUpdate (update_requested = FALSE)
```

This maintains cryptographic freshness for long-lived connections while avoiding the full handshake overhead.

---

## 3. Summary Comparison Table

| Feature | TLS 1.2 | TLS 1.3 | Rationale |
|---------|---------|---------|-----------|
| **Handshake RTT** | 2-RTT | 1-RTT full, 0-RTT resumed | Performance |
| **Cipher suites** | 100+ defined | 3 (or 5) defined | Eliminate weak options; secure by default |
| **Key exchange** | RSA, DHE, ECDHE, PSK, etc. | (EC)DHE only | Forward secrecy by design |
| **Encryption** | CBC, GCM, CCM, ChaCha20 (AEAD + CBC) | AEAD only (GCM, Poly1305, CCM) | Eliminate CBC vulnerabilities |
| **Handshake encryption** | Only after Finished | After ServerHello (EncryptedExtensions) | Server identity privacy |
| **Key derivation** | Custom PRF | HKDF-based | Modular, auditable, separate phases |
| **ChangeCipherSpec** | Yes (cryptographic no-op) | Removed | Simplify protocol; key schedule handles transitions |
| **Renegotiation** | In-band (vulnerable) | Removed; KeyUpdate replaces | Eliminate plaintext injection |
| **Compression** | Optional (CRIME) | Removed | Eliminate compression-based side channels |
| **EXPORT ciphers** | Supported | Eliminated | Eliminate downgrade attacks |
| **Alert messages** | Separate protocol | Embedded in records | Simplify |
| **Supported groups** | Not explicit; in cipher suite | Separate extension | Cleaner negotiation |
| **Signature algorithms** | Not explicit; in cipher suite | Separate extension | Cleaner negotiation |

---

## 4. Conclusion

TLS 1.3 was needed because TLS 1.2 had become a **patchwork of mitigations** for vulnerabilities that were inherent in the original design. The incremental approach of adding extensions (Extended Master Secret, Encrypted Client Hello, etc.) could not address the fundamental incompatibilities: CBC mode encryption, RSA key transport, protocol compression, and weak cipher suite negotiation.

TLS 1.3's approach was **bold simplification**: rather than trying to fix every edge case, the working group removed all problematic features and designed a protocol that is **secure by default** — every valid handshake provides confidentiality, integrity, authentication, forward secrecy, and privacy without requiring any configuration. The protocol is **smaller, faster, and easier to implement correctly** than TLS 1.2, which is the ultimate measure of a successful cryptographic protocol design.
