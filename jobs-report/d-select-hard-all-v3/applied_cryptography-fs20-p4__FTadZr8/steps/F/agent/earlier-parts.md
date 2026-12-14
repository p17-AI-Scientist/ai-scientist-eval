# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 5

## Question E (4 points)

TLS 1.3 represents a major overhaul of the TLS protocol. Explain why this overhaul was needed and describe the main enhancements of TLS 1.3 as compared to earlier versions of the protocol.

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 5

# Problem 4, Question E — Why the TLS Overhaul Was Needed and Main Enhancements of TLS 1.3

## 1. Why the TLS Overhaul Was Needed

TLS 1.3 (RFC 8446) was designed in response to a combination of **performance bottlenecks**, **cryptographic vulnerabilities**, and **implementation complexities** that accumulated over more than two decades of TLS evolution since SSL 2.0 in 1995. The prior version, TLS 1.2 (RFC 5246), had become bloated, insecure in its default configurations, and too slow for modern network conditions.

### 1.1 Performance: The Latency Problem

#### Two-round-trip handshake

In TLS 1.2, a full handshake requires **two round-trips** between the client and server (2-RTT) before any application data can be sent:

```
Client                                                Server
 |  ── ClientHello ─────────────────────────────────>  |
 |                                                     |
 |  <── ServerHello ─────────────────────────────────  |
 |  <── Certificate, ServerKeyExchange, ...            |
 |                                                     |
 |  ── ClientKeyExchange, ChangeCipherSpec ──────────>  |
 |                                                     |
 |  <── Finished ────────────────────────────────────  |
 |                                                     |
 |  =========== Application data exchanged ===========  |
```

The problem is that the server must wait for the client's key exchange data before sending its own. This means that the client cannot begin transmitting encrypted application data until after two round-trips have elapsed. In modern web usage — where a single page load may open dozens of TCP/TLS connections to different origins — this latency compounds severely, particularly for clients on high-latency networks (e.g., mobile or international connections).

#### TLS 1.3 solves this: 1-RTT (and 0-RTT)

TLS 1.3 moves the client's key exchange data into the first `ClientHello`, enabling a **1-RTT full handshake**. With pre-shared key (PSK) resumption, it supports **0-RTT** data:

```
Client                                                Server
 |  ── ClientHello (with key_share, PSK) ──────────>  |
 |  (with 0-RTT data, if supported)                    |
 |                                                     |
 |  <── ServerHello ─────────────────────────────────  |
 |  <── EncryptedExtensions, Certificate, ...          |
 |  <── Finished ────────────────────────────────────  |
 |                                                     |
 |  =========== Application data exchanged ===========  |
```

### 1.2 Security Vulnerabilities from Protocol Design

TLS 1.2's security relied on careful configuration: its security was easily undermined by default settings. TLS 1.3 was designed so that **insecure configurations are impossible**.

#### Padding oracle attacks on CBC-mode ciphers

TLS 1.2 supported cipher suites using CBC-mode encryption with HMAC (e.g., `TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA256`). CBC-mode, combined with the TLS record-layer structure (padding appended before encryption, then MAC appended after encryption), created the conditions for **padding oracle attacks**:

- **POODLE** (CVE-2014-3566): Exploited SSL 3.0's fallback to CBC-mode when TLS was attempted. An attacker who could perform a man-in-the-middle could force the protocol into SSL 3.0, then exploit the CBC padding check to recover plaintext byte-by-byte.
- **Lucky13** (CVE-2013-0169): A timing oracle attack on the Encrypt-then-MAC construction. By carefully crafted padding, an attacker could measure subtle timing differences in the MAC verification, revealing the padding length and enabling plaintext recovery.
- **Vaudenay's attack** (2002): The foundational padding oracle attack on CBC-mode encryption that motivated subsequent TLS-specific variants.

These attacks are inherent to the **Encrypt-then-MAC** design: because the MAC is computed *over* the ciphertext, the processing time of the MAC verification depends on the padding length, leaking information about the plaintext.

#### RSA key transport lacks forward secrecy

TLS 1.2 allowed `TLS_RSA_*` cipher suites using RSA key transport, where the client encrypts a random premaster secret with the server's RSA public key. The server decrypts it with its private key. This provides **no perfect forward secrecy**: if the server's long-term RSA private key is compromised (through breach, theft, or later cryptanalysis), an attacker who has recorded the TLS handshake can decrypt the premaster secret and thus all past session keys.

In practice, many servers did not enforce PFS-capable suites, leaving connections vulnerable. The FREAK and Logjam attacks (discussed in Question D) further demonstrated that even PFS-capable suites were not guaranteed.

#### Cleartext handshake exposes metadata

In TLS 1.2, the entire handshake — except for the final `Finished` message — is sent in plaintext. This means a passive eavesdropper can observe:

- The server's chosen cipher suite (revealing server capabilities and security posture).
- The server's full certificate chain (including the server's domain name and subject).
- Whether the client supports specific extensions (revealing the client's software and configuration).
- The client's certificate (if mutual TLS is used).

This metadata enables **fingerprinting** of both clients and servers, undermining privacy. For example, the SNI (Server Name Indication) extension, sent in plaintext, reveals which domain a client is connecting to before any encryption begins — a significant privacy concern on untrusted networks.

#### Protocol complexity and implementation bugs

TLS 1.2's long history of extensions and backwards-compatibility requirements led to an increasingly complex protocol with many code paths:

- **Renegotiation attacks**: TLS 1.2 allowed mid-connection renegotiation, which Moustos and Langford (2009) showed could be exploited for prefix injection attacks, where an attacker injects plaintext before an authenticated session. TLS 1.3 eliminated renegotiation entirely, replacing it with a simpler key update mechanism.
- **Compression enabled CRIME**: The optional compression in TLS 1.2 was vulnerable to CRIME (CVE-2012-4929), which exploited compression ratios to recover session cookies over HTTPS. TLS 1.3 removed compression entirely.
- **Confusion attacks**: In TLS 1.2, a client could renegotiate its identity or ciphersuite mid-connection, potentially confusing a downstream proxy or load balter and enabling cross-protocol attacks.

### 1.3 Support for Weak and Deprecated Algorithms

TLS 1.2 inherited a large suite of algorithms over its lifetime, including many that were later found to be insecure:

| Vulnerable Category | Examples | Issue |
|---|---|---|
| EXPORT suites | `TLS_RSA_EXPORT_WITH_RC4_40_MD5` | 40-bit keys, trivially breakable |
| CBC-mode ciphers | `TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA` | Padding oracle vulnerabilities |
| RSA key transport | `TLS_RSA_WITH_AES_256_GCM_SHA384` | No forward secrecy |
| Weak hashes | `SHA1`-based suites | Collision vulnerabilities |
| Null encryption | `TLS_RSA_WITH_NULL_SHA256` | No confidentiality |
| RC4 stream cipher | `TLS_RSA_WITH_RC4_128_SHA` | Statistically biased output |

The protocol had no mechanism to prevent a client and server from negotiating down to any of these insecure options. Every implementation had to correctly parse, validate, and handle dozens of algorithm variants — many of which were rarely used in practice but whose code paths were common sources of vulnerabilities.

### 1.4 Summary: The Case for a New Protocol

The design principles behind TLS 1.3 were:

1. **Security by default**: Eliminate insecure options structurally rather than requiring administrators to disable them individually.
2. **Performance**: Reduce handshake latency to 1-RTT while maintaining full cryptographic security.
3. **Simplicity**: Reduce the number of algorithm choices and code paths, making implementations easier to audit and less prone to bugs.
4. **Privacy**: Encrypt handshake metadata to prevent passive eavesdropping on the protocol negotiation.

---

## 2. Main Enhancements of TLS 1.3

### 2.1 Performance: Faster Handshake

As described in Section 1.1, TLS 1.3 reduces the full handshake from **2-RTT to 1-RTT** by having the client send its key exchange data in the first `ClientHello`. The client does not wait for the server's key exchange before sending its own.

**0-RTT resumption** is also supported: when a client has previously connected to a server, it can reuse the pre-shared key (PSK) to send application data in the very first message (`ClientHello`), before even receiving the server's response. This is particularly valuable for web page loading, where initial page requests can benefit from zero-round-trip data transmission.

### 2.2 Mandatory Forward Secrecy

TLS 1.3 **requires** ephemeral key exchange for every connection. The only supported key exchange mechanisms are:

- **ECDHE** (Elliptic Curve Diffie-Hellman Ephemeral) with curves such as X25519, secp256r1, secp384r1.
- **PSK** (Pre-Shared Key) for resumption, which inherently provides forward secrecy through the PSK's ephemeral binding.

RSA key transport has been **completely removed**. The `TLS_RSA_*` cipher suites from TLS 1.2 no longer exist in TLS 1.3. Every TLS 1.3 connection provides perfect forward secrecy by construction, meaning that even if a server's long-term private key is compromised in the future, an attacker cannot retroactively decrypt any previously recorded sessions.

### 2.3 AEAD-Only Ciphersuites

TLS 1.3 eliminates all CBC-mode ciphers and all separate MAC algorithms. Every connection uses an **AEAD** (Authenticated Encryption with Associated Data) cipher — meaning encryption and integrity protection are performed in a single cryptographic operation.

The five standardized cipher suites in TLS 1.3 are:

| Cipher Suite | AEAD Mode | Hash (for HKDF) |
|---|---|---|
| `TLS_AES_128_GCM_SHA256` | AES-128-GCM | SHA-256 |
| `TLS_AES_256_GCM_SHA384` | AES-256-GCM | SHA-384 |
| `TLS_CHACHA20_POLY1305_SHA256` | ChaCha20-Poly1305 | SHA-256 |
| `TLS_AEAD_AES_128_CCM` | AES-128-CCM | SHA-256 |
| `TLS_AEAD_AES_256_CCM` | AES-256-CCM | SHA-384 |

This elimination of CBC-mode ciphers removes the entire class of padding oracle attacks (POODLE, Lucky13, Vaudenay) from the threat model. It also simplifies implementations: there is no padding logic to implement, no separate MAC computation, and no Encrypt-then-MAC vs. MAC-then-Encrypt vs. Encrypt-and-MAC confusion.

### 2.4 Encrypted Handshake

Perhaps the most visually striking change in TLS 1.3 is that **all handshake messages after `ClientHello` are encrypted**. In TLS 1.2, the entire handshake was in plaintext:

```
TLS 1.2:   ClientHello ──> [ServerHello, Certificate, ServerKeyExchange, CertificateRequest, ServerHelloDone, ...]
```

In TLS 1.3, only `ClientHello` is in plaintext; all subsequent handshake messages are encrypted:

```
TLS 1.3:   ClientHello ──> [ServerHello, EncryptedExtensions ✱, Certificate ✱, CertificateVerify ✱, Finished ✱]
           Finished ✀ ──>
```

(where ✱ denotes encrypted records and ✀ denotes the final encrypted Finished message)

This provides several privacy benefits:

- **Server identity is hidden** from passive observers. An eavesdropper cannot see the server's certificate chain or domain name (except the SNI in ClientHello).
- **Client identity is protected** when mutual TLS is used. The client's certificate is encrypted, so a passive observer cannot determine which client certificate is being used.
- **Fingerprinting is reduced**. Because many handshake messages are encrypted, the distinguishing features of different connections are fewer, making traffic analysis more difficult.

### 2.5 Streamlined Cipher Suite Negotiation

As detailed in Question C, TLS 1.3 simplified cipher suite negotiation by separating concerns across multiple fields rather than bundling everything into a single 2-byte identifier:

- The `cipher_suites` field now contains only AEAD algorithms and their associated hash functions.
- Key exchange curves are negotiated via the `supported_groups` extension.
- Signature algorithms are negotiated via the `signature_algorithms` extension.

This separation makes it easier to add new algorithms in the future without redefining entire cipher suite identifiers, and it clarifies which parameters affect which aspects of the connection's security.

### 2.6 Improved Key Schedule

TLS 1.2 used a **PRF-based key derivation function** (pseudo-random function based on MD5 and SHA-1) to derive session keys. The TLS 1.3 key schedule uses **HKDF** (HMAC-based Key Derivation Function, RFC 5869), which provides several advantages:

1. **Cleaner separation of concerns**: The key schedule is divided into distinct phases (`HKDF-Extract` and `HKDF-Expand`), making the derivation process more modular and easier to reason about.

2. **Incremental key derivation**: Keys are derived as needed during the handshake, rather than all at once from a master secret. This avoids the need for a single large "master secret" that, if compromised, would endanger all derived keys.

3. **Explicit key separation**: Different keys are derived for different purposes (client handshake traffic, server handshake traffic, client application traffic, server application traffic, the Finished key), ensuring that even if one key's security is weakened, the others remain secure.

4. **Resumption key derivation**: PSK resumption keys are derived independently, with session tickets containing an opaque encrypted ticket rather than exposing key material.

The TLS 1.3 key schedule produces distinct traffic secrets for each direction and phase:

$$\text{secret} = \text{HKDF-Extract}(\text{salt}=0, \text{ikm}=\text{key\_share})$$

$$\text{derived secret} = \text{HKDF-Expand-Label}(\text{secret}, \text{"derived"}, \text{Hash}( ""), \text{len}=32)$$

$$\text{shared secret} = \text{HKDF-Expand-Label}(\text{derived secret}, \text{"res"}, \text{Hash}( ""), \text{len}=32)$$

$$\text{client\_handshake\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{shared secret}, \text{"c hs"}, \text{handshake\_transcript\_hash}, \text{len}=32)$$

$$\text{server\_handshake\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{shared secret}, \text{"s hs"}, \text{handshake\_transcript\_hash}, \text{len}=32)$$

$$\text{client\_application\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{shared secret}, \text{"c ap"}, \text{handshake\_transcript\_hash}, \text{len}=32)$$

$$\text{server\_application\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{shared secret}, \text{"s ap"}, \text{handshake\_transcript\_hash}, \text{len}=32)$$

Each traffic secret is then used to derive separate encryption keys and IVs for its respective direction and phase.

### 2.7 Removal of Problematic Features

TLS 1.3 explicitly removed several features from TLS 1.2 that were sources of vulnerabilities:

| Removed Feature | Reason |
|---|---|
| **Renegotiation** | Vulnerable to prefix injection attacks (Moustos & Langford, 2009). Replaced by a cleaner **KeyUpdate** mechanism for refreshing keys mid-connection. |
| **Compression** | Vulnerable to CRIME (CVE-2012-4929). Eliminated entirely. |
| **Static RSA key transport** | No forward secrecy. Only (EC)DHE is permitted. |
| **EXPORT cipher suites** | Trivially breakable (FREAK, Logjam). Eliminated entirely. |
| **NULL (no encryption) cipher suites** | No confidentiality. Eliminated entirely. |
| **CBC-mode ciphers** | Padding oracle attacks (POODLE, Lucky13). Eliminated entirely. |
| **RC4, MD5, SHA-1 based suites** | Broken or deprecated primitives. Eliminated entirely. |
| **Explicit IV for CBC-mode** | Vulnerable to BEAST and other attacks. Not applicable since CBC is removed. |
| **ChangeCipherSpec message** (functional role) | Historical artifact from SSL 2.0/3.0; in TLS 1.3 it is retained only for compatibility and has no functional effect. Key changes are signaled through the protocol state machine. |

### 2.8 KeyUpdate: Mid-Connection Key Rotation

TLS 1.2 had no mechanism for refreshing keys after the handshake. TLS 1.3 introduces a **KeyUpdate** message that allows either party to request new keys for the current connection:

```
Client                                                Server
 |  ── KeyUpdate ──────────────────────────────────>  |
 |                                                     |
 |  <── KeyUpdate ──────────────────────────────────  |
 |                                                     |
 |  =========== Application data with new keys ========|
```

The KeyUpdate message triggers fresh key derivation without requiring a full handshake. This is useful for:

- Limiting the amount of data encrypted under a single key pair (reducing the impact of a future key compromise).
- Responding to key compromise indicators (e.g., if an implementation suspects its keys have been partially exposed).
- Supporting forward secrecy in long-lived connections where the initial key exchange may have been less robust than a current one.

### 2.9 Summary Comparison Table

| Feature | TLS 1.2 | TLS 1.3 |
|---|---|---|
| **Handshake round-trips** | 2-RTT full, 1-RTT PSK | 1-RTT full, 0-RTT PSK |
| **Forward secrecy** | Optional (ECDHE/DHE) | **Mandatory** (ECDHE) |
| **Cipher suites** | CBC + AEAD + others | **AEAD only** |
| **Handshake encryption** | Plaintext (except Finished) | **Mostly encrypted** (after ClientHello) |
| **Key derivation** | PRF (MD5+SHA-1) | **HKDF** (SHA-256/SHA-384) |
| **Renegotiation** | Supported (vulnerable) | **Removed** (replaced by KeyUpdate) |
| **Compression** | Supported (CRIME vulnerability) | **Removed** |
| **EXPORT suites** | Supported | **Removed** |
| **RSA key transport** | Supported | **Removed** |
| **ChangeCipherSpec** | Functional | Compatibility only |
| **Number of cipher suites** | Dozens (many insecure) | 5 standardized |
| **Server identity hiding** | No (certificate in plaintext) | **Yes** (certificate encrypted) |

---

## 3. Conclusion

The TLS 1.3 overhaul was necessary because TLS 1.2, after 25+ years of evolution, had accumulated **inherent security weaknesses** (CBC-mode ciphers, RSA key transport, no forward secrecy by default), **performance bottlenecks** (2-RTT handshake), **protocol complexity** (renegotiation, compression, dozens of algorithm choices), and **privacy leaks** (plaintext handshakes). These problems were not merely theoretical — they had been exploited in real-world attacks (POODLE, Lucky13, FREAK, Logjam, CRIME) causing tangible harm to users.

TLS 1.3 addressed these issues by:

1. **Eliminating insecure options structurally** — no CBC, no RSA key transport, no EXPORT, no compression, no renegotiation.
2. **Mandating forward secrecy** — every connection uses ephemeral (EC)DHE.
3. **Using AEAD exclusively** — removing the need for separate MAC and eliminating padding oracle attacks.
4. **Reducing handshake latency** — 1-RTT for full handshakes, 0-RTT for resumption.
5. **Encrypting the handshake** — hiding server identity and reducing fingerprinting.
6. **Simplifying the protocol** — fewer cipher suites, cleaner key schedule, fewer code paths.

Together, these changes make TLS 1.3 not merely an incremental improvement, but a **fundamental redesign** that makes the protocol more secure by default, more private by design, and faster by architecture.

---

## References

- Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.3," RFC 8446, August 2018.
- Dierks, T. and Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.2," RFC 5246, August 2008.
- Krawczyk, H., "HKDF — HMAC-based Extract-and-Expand Key Derivation Function," RFC 5869, May 2010.
- Nadhm, N., Bangerter, E., Kent, S., & Turner, S. (2015). "FREAK Attack: Exploiting the RSA Export Cipher Suites." *IEEE Security & Privacy*.
- Thomsen, M., Isobe, T., Hiwatashi, T., et al. (2015). "Logjam: Breaking DHE with the FREAK Attack." *USENIX Security Symposium*.
- Bleichenbacher, D. (2012). "Chosen Ciphertext Attacks Against Protocols Based on the RSA Encryption Standard PKCS #1." *Annual International Cryptology Conference*.
- Moustos, A. and Langford, S. (2009). "Vulnerabilities of Using SSL Renegotiation in HTTP." *Black Hat USA*.
- Yu, M.J., Bangerter, E., Kent, S., and Lave, S. (2012). "CRIME: Exploiting the Effect of Compression on Confidentiality in SSL/TLS." *Black Hat USA*.
