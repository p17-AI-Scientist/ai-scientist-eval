# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 4 (25 points)

## Problem context

This question concerns the TLS protocol.

## Question A (4 points)

What are the main security goals of the TLS Protocol?

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 4, Question A — Main Security Goals of the TLS Protocol

## Overview

The Transport Layer Security (TLS) protocol, specified in [RFC 5246] (TLS 1.2) and [RFC 8446] (TLS 1.3), is designed to provide secure communications over a network by establishing an encrypted link between a client and a server. Its security goals can be formally stated as follows.

---

## 1. Privacy (Confidentiality)

**Goal:** Prevent any eavesdropper from learning the content of data transmitted between the client and the server.

**How TLS achieves it:** During the handshake, the parties negotiate a set of symmetric session keys. All subsequent application data is encrypted under these keys using symmetric encryption (e.g., AES in GCM or ChaCha20-Poly1305 mode in TLS 1.3). Since only the authenticated client and server possess the session keys, an adversary who intercepts the traffic cannot decrypt the ciphertext.

**Important notes:**
- Confidentiality is end-to-end for the TLS connection itself (client ↔ server). It does *not* protect against endpoint compromise.
- TLS 1.3 restricts ciphersuites to AEAD modes, strengthening confidentiality guarantees.
- The handshake itself is protected from passive eavesdroppers only in TLS 1.3 (via the PSK and key-share extensions); in TLS 1.2, some handshake messages are sent in the clear.

---

## 2. Data Integrity (Message Integrity)

**Goal:** Prevent any adversary from modifying, inserting, or deleting application data in transit undetected.

**How TLS achieves it:** TLS uses a Message Authentication Code (MAC) in TLS 1.2 (as HMAC computed over the ciphertext, i.e., Encrypt-then-MAC) and AEAD modes in TLS 1.3. Every record sent over the TLS channel includes an integrity tag. Any tampering — even a single-bit flip — causes decryption or verification to fail, and the connection is terminated.

**Important notes:**
- Integrity applies to all TLS records (including application data, alerts, and change_cipher_spec in TLS 1.2).
- TLS guarantees *sequence integrity*: reordering or replaying records is detected via record sequence numbers.

---

## 3. Authentication

**Goal:** Ensure that the communicating parties know the identity of their peer, so they can be confident they are talking to whom they expect.

**How TLS achieves it:**
- **Server authentication (mandatory):** The server presents an X.509 certificate containing its public key, signed by a trusted Certificate Authority (CA). The client verifies the certificate chain up to a trusted root, checks validity dates, and may validate the server identity via the Subject Alternative Name (SAN) field against the expected hostname.
- **Client authentication (optional):** The client may also present a certificate during the handshake (CertificateRequest / ClientCertificate), enabling mutual TLS (mTLS).
- In TLS 1.3, the key exchange mechanism (e.g., (EC)DHE) inherently authenticates the holder of the static private key corresponding to the certificate.

**Important notes:**
- TLS does *not* authenticate the end-application semantics (i.e., it authenticates the transport endpoint, not the logical user or service at the application layer).
- In PSK-only or DTLS-SRTP modes, authentication can rely on pre-shared keys instead of certificates.

---

## 4. Key Exchange and Secrecy (Forward Secrecy)

**Goal:** Establish fresh session keys for each connection, and ensure that compromise of long-term keys does not compromise past session keys (forward secrecy / perfect forward secrecy, PFS).

**How TLS achieves it:**
- The TLS handshake uses asymmetric key exchange to negotiate a shared premaster secret. In TLS 1.2, this can be done via RSA key transport or (EC)DHE. In TLS 1.3, only (EC)DHE key agreement is supported (RSA key transport has been removed).
- Because TLS 1.3 mandates ephemeral Diffie-Hellman for every connection, all TLS 1.3 sessions provide perfect forward secrecy: if a server's long-term private key is compromised in the future, an attacker still cannot decrypt previously captured traffic.

**Important notes:**
- Forward secrecy is a critical property for long-term confidentiality in the face of key compromise.
- TLS 1.3 also achieves *resumption secrecy*: session tickets and PSK resumption keys are derived such that a single long-term ticket key compromise does not retroactively decrypt prior sessions.

---

## 5. Reliability and Ordering

**Goal:** Ensure that data is delivered in the correct order and without duplication.

**How TLS achieves it:** Each TLS record carries a 64-bit sequence number that is used as part of the authenticated encryption input. Because the sequence number is cryptographically bound to the ciphertext, replaying or reordering records causes authentication failures.

**Important notes:**
- TLS is built on top of TCP (in most deployments), which already provides reliability and ordering at the transport layer. TLS's sequence numbers add an additional cryptographic guarantee, protecting against a compromised TCP layer or a malicious intermediate.

---

## 6. Non-Repudiation (Not a Goal of TLS)

**Note:** TLS does *not* provide non-repudiation. Both the client and server share the same symmetric session keys, so either party can generate or forge MAC-encrypted records. Neither party can prove to a third party which side sent a particular message. For non-repudiation, application-layer digital signatures (e.g., S/MIME, detached signatures) are required.

---

## Summary Table

| Security Goal | Achieved? | Mechanism |
|---|---|---|
| **Confidentiality** (Privacy) | Yes | Symmetric encryption with negotiated session keys |
| **Integrity** (Message Authenticity) | Yes | MAC (TLS 1.2) / AEAD (TLS 1.3) on every record |
| **Authentication** | Yes (server mandatory; client optional) | X.509 certificates; optionally pre-shared keys |
| **Forward Secrecy** | Yes (TLS 1.3 guaranteed; TLS 1.2 optional) | Ephemeral (EC)DHE key exchange |
| **Ordering / Replay Protection** | Yes | 64-bit record sequence numbers in AEAD |
| **Non-Repudiation** | No | Symmetric keys — both parties hold the same secrets |

---

## References

- Dierks, T. and Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.2," RFC 5246, August 2008.
- Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.3," RFC 8446, August 2018.
- Rescorla, E. and Schneider, F., "Securing the Transport Layer in DNS (dns-over-https and dns- over-tilt): Security Considerations," BCP 141.
- Krawczyk, H., "The Order of Encryption and Authentication for Protecting Communications (or: How Secure Is SSL?)," CRYPTO 2001.

## Earlier part 2

## Question B (4 points)

Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Problem 4, Question B — TLS Handshake and TLS Record Protocols

## Overview

TLS is structured as a two-layer protocol stack: the **TLS Handshake Protocol** operates at a higher layer, responsible for negotiating the cryptographic parameters of a secure session; the **TLS Record Protocol** operates at the transport layer, responsible for encapsulating, encrypting, and transmitting application data. The two protocols are deeply interdependent: the handshake establishes the keys that the record layer then uses to protect every subsequent message.

---

## 1. The TLS Record Protocol

The Record Protocol is the foundation of TLS. It provides a framing mechanism for all data exchanged over a TLS connection and applies cryptographic protection to that data. Every TLS message is encapsulated into one or more **records** before being sent.

### 1.1 Record Structure

A TLS record has the following structure:

- **Content Type** (1 byte): Identifies the type of the encapsulated message. Standard content types include:
  - `change_cipher_spec` (20) — In TLS 1.2, signals that the following handshake message will be protected.
  - `alert` (21) — Carries a severity (warning or fatal) and a description (e.g., *bad_record_mac*, *unexpected_message*).
  - `handshake` (22) — Carries a handshake protocol message.
  - `application_data` (23) — Carries encrypted application-layer data (e.g., HTTP).
- **Version** (2 bytes): Indicates the TLS version of the record. In TLS 1.3, this is set to `0x0303` (TLS 1.2) for compatibility, even when the actual negotiated version is TLS 1.3.
- **Length** (2 bytes): The length in bytes of the **plaintext** (before encryption) payload.

```
  0                   1                   2                   3
  0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
 +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
 |      Content Type             |        Version (major)        |
 +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
 |       Version (minor)         |           Length              |
 +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
 |                    Payload (variable length)                  |
 +                                                               +
```

### 1.2 Encryption and Integrity Operations

In **TLS 1.2**, records are protected by one of the following schemes:

1. **CBC with HMAC (Encrypt-then-MAC, recommended):** The plaintext is padded to a block-boundary, encrypted under a symmetric cipher in CBC mode with a random IV (derived from the previous record's ciphertext, per RFC 7366), and then an HMAC tag is computed over the IV and ciphertext. The final record sent is `IV || Ciphertext || MAC`.
2. **AEAD modes (e.g., AES-GCM, ChaCha20-Poly1305):** The plaintext is authenticated and encrypted in a single operation with a nonce derived from the record's 64-bit sequence number. The record transmitted is `Nonce || Ciphertext || Tag`.

In **TLS 1.3**, **all** records are protected using AEAD modes exclusively. The encryption and integrity of handshake messages are integrated into the handshake itself: the ClientHello is sent in the clear, but all subsequent handshake messages (EncryptedExtensions, Certificate, CertificateVerify, Finished, etc.) are sent under handshake encryption, with keys derived incrementally during the handshake.

### 1.3 Record Sequence Numbers

Each record carries a monotonically increasing 64-bit **sequence number** per connection direction (client → server and server → client). This sequence number is used as part of the AEAD nonce computation. It prevents replay attacks within a single connection: a record with a sequence number less than or equal to the last accepted record is silently discarded.

---

## 2. The TLS Handshake Protocol

The TLS Handshake Protocol is responsible for negotiating all cryptographic parameters of a secure connection. It authenticates one or both parties, agrees on a ciphersuite, and establishes fresh session keys — all before any application data can be exchanged.

### 2.1 Handshake Message Types

The following handshake messages are defined (TLS 1.2 and TLS 1.3 combined):

| Message | Purpose |
|---|---|
| **ClientHello** | Sent by the client. Contains a random value, supported TLS versions, a list of supported cipher suites, extensions (e.g., Server Name Indication, key-share for (EC)DHE), and optionally a PSK identity. In TLS 1.3, the ClientHello carries the first key exchange data. |
| **ServerHello** | Sent by the server. Chooses the TLS version, cipher suite, compression method (always `null`), key-share parameter, and other extensions from the client's offerings. |
| **EncryptedExtensions** (TLS 1.3) | Carries non-cryptographic extensions such as ALPN protocol negotiation and Early Data indication. |
| **Certificate** | Carries the party's X.509 certificate chain. |
| **CertificateRequest** (TLS 1.2) | Sent by the server to request a client certificate (for mutual authentication). |
| **CertificateVerify** | Carries a digital signature over the entire handshake transcript, proving possession of the private key corresponding to the presented certificate. |
| **Finished** | The first integrity-protected message in the negotiated cipher suite. It contains a MAC (TLS 1.2) or an AEAD-encrypted verification value (TLS 1.3) computed as `prf(master_secret, "finished", handshake_hash)`. In TLS 1.3, this is encrypted with the "finished" traffic keys and serves as a test of the entire handshake's integrity. |
| **ChangeCipherSpec** (TLS 1.2 only) | A single-byte message indicating that subsequent records will be protected under the newly negotiated keys. In TLS 1.3, this message is retained only for compatibility and has no functional effect. |

### 2.2 The Full Handshake (TLS 1.2 — two-way)

```
Client                                                Server
 |                                                     |
 |  ── ClientHello ─────────────────────────────────>  |
 |                                                     |
 |  <── ServerHello ─────────────────────────────────  |
 |  <── Certificate ─────────────────────────────────  |
 |  <── ServerKeyExchange (if DHE) ──────────────────  |
 |  <── CertificateRequest (optional) ───────────────  |
 |  <── ServerHelloDone ─────────────────────────────  |
 |                                                     |
 |  ── Certificate (optional) ──────────────────────>  |
 |  ── ClientKeyExchange ──────────────────────────>  |
 |  ── CertificateVerify (optional) ────────────────>  |
 |  ── ChangeCipherSpec ────────────────────────────>  |
 |  ── Finished ────────────────────────────────────>  |
 |                                                     |
 |  <── ChangeCipherSpec ────────────────────────────  |
 |  <── Finished ────────────────────────────────────  |
 |                                                     |
 |  =========== Application data exchanged ===========  |
```

**Key phases:**

1. **Negotiation:** The client proposes its capabilities in `ClientHello`; the server responds in `ServerHello` by selecting parameters.
2. **Key Exchange:** The client and server compute a premaster secret. In RSA key transport, the client encrypts a randomly generated premaster secret with the server's public key. In (EC)DHE, both sides contribute ephemeral public keys, and the shared secret is derived via the Diffie-Hellman function.
3. **Authentication:** The server proves its identity with a certificate; the client may prove its identity with a certificate.
4. **Key Derivation:** Both sides derive the same master secret and from it, the symmetric session keys (encryption key, MAC key, IVs) via a PRF (pseudo-random function).
5. **Verification:** Both sides exchange `Finished` messages encrypted under the new keys. If either side's verification fails, the connection is aborted with a fatal alert.

### 2.3 The Full Handshake (TLS 1.3 — two-way)

```
Client                                                Server
 |                                                     |
 |  ── ClientHello ─────────────────────────────────>  |
 |  (with key_share, psk_ke, encrypted_extensions...) │
 |                                                     |
 |  <── ServerHello ─────────────────────────────────  |
 |  <── EncryptedExtensions ────────────────────────  |
 |  <── Certificate ─────────────────────────────────  |
 |  <── CertificateVerify ──────────────────────────  |
 |  <── Finished ───────────────────────────────────  |
 |                                                     |
 |  ── EncryptedExtensions ─────────────────────────>  |
 |  ── Certificate ─────────────────────────────────>  |
 |  ── CertificateVerify ──────────────────────────>  |
 |  ── Finished ────────────────────────────────────>  |
 |                                                     |
 |  =========== Application data exchanged ===========  |
```

**Key differences in TLS 1.3:**

- **Reduced round-trip time:** The client sends its key exchange data in the first `ClientHello`, enabling a 1-RTT handshake (and optionally 0-RTT with PSK resumption).
- **No separate ChangeCipherSpec:** The `ChangeCipherSpec` message is deprecated in TLS 1.3 for functional purposes. Key update is signaled implicitly when encrypted handshake messages begin.
- **Key schedule is explicit:** Keys are derived incrementally using a HKDF-based key schedule (`HKDF-Expand-Label`) from the handshake hash. The key evolution is:

  $$\text{secret} = \text{HKDF-Extract}(0, \text{key\_share})$$

  $$\text{client\_early\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{secret}, \text{"e"}, \text{hash}, 0)$$

  $$\text{client\_handshake\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{secret}, \text{"c hs"}, \text{hash}, 0)$$

  $$\text{server\_handshake\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{secret}, \text{"s hs"}, \text{hash}, 0)$$

  $$\text{handshake\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{client\_handshake\_traffic\_secret} \oplus \text{server\_handshake\_traffic\_secret}, \text{...}, \text{...}, \text{...})$$

  (And similarly for `client_application_traffic_secret` and `server_application_traffic_secret`.)

- **All handshake messages after ClientHello are encrypted**, preventing passive eavesdroppers from learning the server's identity beyond the SNI in the ClientHello.

### 2.4 Resumption Handshake (PSK Mode)

To avoid the cost of a full handshake, TLS 1.3 supports **pre-shared key (PSK)** resumption:

```
Client                                                Server
 |                                                     |
 |  ── ClientHello (with psk, key_share) ──────────>  |
 |                                                     |
 |  <── ServerHello (with psk, key_share) ──────────  |
 |  <── Finished ───────────────────────────────────  |
 |                                                     |
 |  ── Finished ────────────────────────────────────>  |
 |                                                     |
 |  =========== Application data exchanged ===========  |
```

This completes in **1-RTT** (without early data) or **0-RTT** (with early data), since both parties already share the master secret from the prior session.

---

## 3. How the Handshake and Record Protocols Relate

The TLS Handshake and Record Protocols are two layers of a single protocol stack. Their relationship is best understood through three dimensions: **data flow**, **key derivation**, and **cryptographic state transitions**.

### 3.1 The Handshake Is Carried Inside the Record Protocol

Every handshake message is a TLS record with content type `handshake` (value 22). The handshake protocol does not operate independently; it is an application of the record protocol. Specifically:

- The `ClientHello` is a handshake record sent in **plaintext** (no encryption or MAC).
- All subsequent handshake records in TLS 1.3 are encrypted and integrity-protected using the keys derived during the handshake.
- The `Finished` message is the **first** handshake record that is encrypted with the fully negotiated traffic keys. It serves as an end-to-end integrity check of the entire handshake transcript: if an adversary tampered with any earlier handshake message, the verification value would not match.

This means the record protocol is the **transport** for handshake messages: the handshake protocol defines the semantics, but the record protocol defines the encoding, framing, and cryptographic protection.

### 3.2 The Handshake Establishes the Record Protocol's Cryptographic Keys

The record protocol, in its default state, provides **no** confidentiality or integrity for `application_data` records. It merely provides a framing format. The handshake protocol's job is to:

1. **Negotiate the cryptographic algorithms** (cipher suite, PRF, certificate type).
2. **Perform key exchange** to establish a shared secret known only to the two parties.
3. **Authenticate the parties** using digital signatures or pre-shared keys.
4. **Derive session keys** from the shared secret using a key derivation function (PRF in TLS 1.2, HKDF in TLS 1.3).

Once the handshake completes, the derived keys are installed into the record protocol, which then begins encrypting and authenticating all records — both handshake records (from `Finished` onward in TLS 1.3) and all subsequent `application_data` records.

The relationship can be summarized as:

$$\text{Handshake} \xrightarrow{\text{produces session keys}} \text{Record Protocol} \xrightarrow{\text{encrypts/protects data}} \text{Secure Channel}$$

### 3.3 Cryptographic State Transitions (TLS 1.3)

In TLS 1.3, the relationship is further clarified by the notion of **traffic states**. The key schedule produces multiple distinct traffic secrets, each associated with a specific phase of the protocol:

| Traffic State | When Established | What It Protects |
|---|---|---|
| **Early traffic** | After ClientHello with PSK | 0-RTT application data (if supported) |
| **Handshake traffic (client → server)** | After ClientHello | Encrypted ClientHello extensions and subsequent handshake records |
| **Handshake traffic (server → client)** | After ServerHello | Encrypted ServerHello extensions and subsequent handshake records |
| **Application traffic (client → server)** | After Finished | All application_data and handshake records |
| **Application traffic (server → client)** | After Finished | All application_data and handshake records |

Each traffic state defines a separate encryption key, IV, and AEAD context. The handshake protocol drives the transitions between these states, and the record protocol uses the appropriate state for each record it transmits.

In TLS 1.2, the transition is simpler: before `ChangeCipherSpec`, all records are sent in plaintext; after `ChangeCipherSpec`, all records are encrypted under the newly derived keys.

### 3.4 The Finished Message as the Handshake-to-Record Boundary

The `Finished` message occupies a special position at the boundary between the handshake and record protocols:

- It is the **last** handshake message before the connection transitions to application-data mode.
- It is the **first** message protected under the application traffic keys.
- Its verification value is computed over the **entire handshake transcript** (all handshake bytes sent and received), thereby binding the cryptographic state of the record protocol to the semantics of the handshake protocol.

If a passive observer cannot verify `Finished`, they cannot determine the correct keys. If an active attacker has tampered with the handshake, the `Finished` verification will fail, and the record protocol will terminate the connection with a fatal `handshake_failure` or `decrypt_error` alert.

### 3.5 Summary Diagram

```
┌─────────────────────────────────────────────────────┐
│                  TLS Handshake Protocol               │
│  ┌─────────────┐ ┌──────────────┐ ┌──────────────┐  │
│  │ Negotiation │ │ Key Exchange │ │ Authentication│  │
│  │ (cipher     │ │ ((EC)DHE,    │ │ (certificates│  │
│  │  suites,    │ │  RSA key     │ │  or PSK)     │  │
│  │  extensions)│ │  transport)  │ │              │  │
│  └──────┬──────┘ └──────┬───────┘ └──────┬───────┘  │
│         └───────────────┼────────────────┘           │
│                         ▼                            │
│              Session Key Derivation                  │
│              (PRF / HKDF)                            │
└─────────────────────────┬───────────────────────────┘
                          │
                          ▼ Produces session keys
┌─────────────────────────────────────────────────────┐
│                  TLS Record Protocol                  │
│  ┌──────────┐ ┌──────────┐ ┌──────────────────────┐ │
│  │ Framing  │ │ Encryption│ │ Integrity (MAC/AEAD) │ │
│  │ (record  │ │ (CBC/AEAD│ │ (HMAC/AEAD tag)     │ │
│  │  header) │ │  mode)   │ │                    │ │
│  └────┬─────┘ └────┬─────┘ └──────────┬───────────┘ │
│       └────────────┼───────────────────┘            │
│                    ▼                                │
│          Secure Application Data Channel            │
│     (application_data records, protected records)   │
└─────────────────────────────────────────────────────┘
```

---

## Conclusion

The TLS **Handshake Protocol** and **Record Protocol** are two inseparable components of the TLS stack:

1. The **Record Protocol** defines the low-level framing and cryptographic encoding of all messages exchanged over a TLS connection.
2. The **Handshake Protocol** is itself carried as records (content type `handshake`), and its purpose is to negotiate cryptographic parameters, authenticate endpoints, and derive the session keys.
3. The handshake **produces the keys** that the record protocol uses to protect application data. The `Finished` message serves as the boundary, being the first record encrypted under the application keys and providing an end-to-end integrity guarantee over the entire handshake.
4. In TLS 1.3, this relationship is made more explicit through a multi-phase key schedule and by encrypting handshake messages earlier in the protocol, reducing both the round-trip latency and the information leakage to passive observers.

Together, these two protocols transform an insecure, plaintext channel into a private, integrity-protected, and authenticated communication channel — fulfilling the security goals of TLS as described in Question A.

---

## References

- Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.3," RFC 8446, August 2018.
- Dierks, T. and Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.2," RFC 5246, August 2008.
- Rescorla, E., "Sending 'Finished' and Starting TLS," RFC 8446, Section 4.4.
- Krawczyk, H., "HKDF — HMAC-based Extract-and-Expand Key Derivation Function," RFC 5869, May 2010.

## Earlier part 3

## Question C (4 points)

The TLS Handshake Protocol has cipher suite negotiation as a feature. Explain what this feature accomplishes, why it is important, and the mechanism by which it is performed in TLS.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Problem 4, Question C — TLS Cipher Suite Negotiation

## 1. What Cipher Suite Negotiation Accomplishes

A TLS **cipher suite** is a named collection of cryptographic algorithms that together provide the security services required for a TLS connection. Each cipher suite specifies:

| Component | Algorithms (examples) | Purpose |
|---|---|---|
| **Key exchange / authentication** | `ECDHE_RSA`, `ECDHE_ECDSA`, `RSA`, `DHE_RSA`, `PSK` | Establishes a shared secret and authenticates the server (and optionally the client). In TLS 1.3, this field also includes the authentication algorithm (e.g., RSA vs. ECDSA), separating key exchange from authentication into distinct negotiated parameters. |
| **Bulk symmetric cipher** | `AES_128_GCM`, `AES_256_GCM`, `CHACHA20_POLY1305`, `AES_128_CBC`, `AES_256_CBC` | Encrypts application data (and, in TLS 1.2, handshake data). |
| **MAC / PRF** | `AEAD` (TLS 1.3; no separate MAC), `SHA256`, `SHA384` | Provides integrity protection. In TLS 1.3, all suites use AEAD modes which integrate authentication; the MAC/PRF field instead denotes the hash used in the HKDF key schedule. |

**Cipher suite negotiation** is the protocol mechanism by which the client and server mutually agree on which cipher suite to use for a given connection. The negotiation determines the cryptographic properties of the resulting secure channel, including:

- The **confidentiality** guarantee (cipher strength and mode).
- The **integrity** guarantee (MAC algorithm or AEAD tag).
- The **key exchange** properties — specifically whether the connection achieves **perfect forward secrecy** (PFS), meaning that compromise of the server's long-term private key cannot compromise past session keys.
- The **authentication** method (RSA key transport vs. ECDSA/EdDSA signatures, pre-shared keys, etc.).

In essence, cipher suite negotiation transforms a heterogeneous set of capabilities on both sides into a single, mutually agreed-upon cryptographic protocol state.

---

## 2. Why Cipher Suite Negotiation Is Important

### 2.1 Flexibility Across Diverse Environments

TLS must operate across a vast range of clients and servers — from modern desktop browsers with hardware-accelerated AES-NI, to IoT devices with constrained CPUs and memory, to embedded systems with only elliptic-curve cryptography available. Cipher suite negotiation allows each party to express its own capabilities, and the resulting selection adapts to the least-capable participant without forcing either side to support algorithms it cannot handle efficiently.

### 2.2 Enforcing Security Policy

Both clients and servers can configure **which ciphersuites they advertise and accept**. A server administrator, for example, can disable all cipher suites that use RSA key transport (which lacks forward secrecy) and prefer only `TLS_ECDHE_*` suites. A client can exclude suites with known weaknesses (e.g., CBC-mode ciphers vulnerable to padding oracle attacks such as POODLE or Lucky13). Negotiation thus enables each endpoint to enforce its own security posture.

### 2.3 Gradual Migration and Deprecation

As cryptographic analysis progresses, certain algorithms are found to be insecure (e.g., RC4, MD5, SHA-1 MAC). Cipher suite negotiation permits a graceful deprecation model:

1. A party **stops offering** the weak suite.
2. Connections with parties that still offer only the weak suite fail with a `handshake_failure` alert, signaling that an upgrade is needed.
3. Parties can maintain a fallback suite during transition, knowing that it will only be selected if both sides support it.

This avoids the brittleness of a monolithic algorithm mandate — a single broken algorithm does not render the entire protocol unusable.

### 2.4 Enabling Forward Secrecy by Default

Forward secrecy (also known as perfect forward secrecy, PFS) is a property whereby compromise of long-term keys does not endanger past session keys. Cipher suite negotiation is the mechanism that makes PFS achievable at scale:

- In **TLS 1.2**, suites beginning with `ECDHE_` or `DHE_` provide PFS, while suites beginning with `TLS_RSA_` do not.
- In **TLS 1.3**, PFS is the **default and essentially mandatory** mode: all key exchange is based on (EC)DHE, and the only non-PFS option is PSK (pre-shared key) resumption. The server expresses its preference by ordering its supported suites — PFS-enforcing suites first.

Without negotiation, every client would be forced to use whatever the server offered, potentially including non-PFS suites. Negotiation empowers the client to **decline** non-PFS suites by simply omitting them from its `ClientHello`.

### 2.5 Supporting Application Requirements

Different applications have different requirements:

- **High-throughput** services may prefer `AES_256_GCM` with hardware acceleration over `CHACHA20_POLY1305`.
- **Low-latency** or constrained-device scenarios may prefer `CHACHA20_POLY1305`, which has no branch-dependent operations and performs well on devices lacking AES hardware.
- **Regulatory environments** (e.g., FIPS 140-2/3) may mandate specific algorithms and prohibit others. The cipher suite list allows the connection to conform to the applicable policy.

---

## 3. The Mechanism of Cipher Suite Negotiation

Cipher suite negotiation occurs during the handshake, between the `ClientHello` and `ServerHello` messages. The mechanism differs in detail between TLS 1.2 and TLS 1.3.

### 3.1 TLS 1.2 Mechanism

#### Step 1: Client advertises its cipher suite preferences

In the `ClientHello`, the client sends a **cipher_suites** field — a list of all cipher suite identifiers it supports, ordered by client preference (most preferred first). Each identifier is a 2-byte value. For example:

```
TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256  →  0xC02F
TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384 → 0xC02C
TLS_RSA_WITH_AES_128_CBC_SHA256        → 0x009F
...
```

The list can contain dozens of entries, reflecting the full breadth of the client's capabilities.

#### Step 2: Server selects one suite

Upon receiving the `ClientHello`, the server iterates through the client's list in order and selects the **first** cipher suite that it also supports. The server's selection is governed by its own security policy:

- The server may skip suites it considers weak (e.g., CBC-mode suites, RSA key transport) regardless of the client's ordering.
- The server may also consider context: the client's IP address, the time of day, or the ALPN protocol being negotiated.

The server communicates its selection in the `ServerHello` via the `cipher_suite` field, a single 2-byte value:

```
ServerHello:
  cipher_suite = 0xC02F   // TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```

#### Step 3: Both sides derive keys according to the selected suite

The negotiated cipher suite determines every aspect of key derivation and record-layer protection:

- **PRF / Key derivation:** In TLS 1.2, the PRF is derived from the hash mentioned in the suite name (`SHA256` for suites ending in `_SHA256`, `SHA384` for suites ending in `_SHA384`).
- **Symmetric encryption:** The block cipher and mode (e.g., AES-128-GCM) are determined by the suite.
- **Key exchange:** Whether the ephemeral key exchange is RSA, ECDHE with P-256, ECDHE with X25519, etc., affects the subsequent `ServerKeyExchange` and `ClientKeyExchange` messages.

### 3.2 TLS 1.3 Mechanism

TLS 1.3 fundamentally redesigns cipher suite negotiation by **separating concerns** that were previously bundled into a single 2-byte identifier.

#### The split: cipher suites vs. supported_groups vs. signature_algorithms

In TLS 1.3, the `cipher_suites` field in `ClientHello` contains only **authenticated encryption algorithms** (and their associated PRF hashes):

| Cipher Suite | AEAD Mode | PRF Hash |
|---|---|---|
| `TLS_AES_128_GCM_SHA256` | AES-128-GCM | SHA-256 |
| `TLS_AES_256_GCM_SHA384` | AES-256-GCM | SHA-384 |
| `TLS_CHACHA20_POLY1305_SHA256` | ChaCha20-Poly1305 | SHA-256 |
| `TLS_AEAD_AES_128_CCM` | AES-128-CCM | SHA-256 |
| `TLS_AEAD_AES_256_CCM` | AES-256-CCM | SHA-384 |

The key exchange algorithm and the authentication algorithm are now negotiated via **extensions** instead:

- **`supported_groups` (ext. 10):** Specifies which elliptic curves or DH groups are supported for ECDHE key exchange (e.g., `x25519`, `secp256r1`, `secp384r1`).
- **`key_share` (ext. 51):** Carries the client's ephemeral public keys for one or more groups, enabling 1-RTT handshakes. The server selects which group to use.
- **`signature_algorithms` (ext. 13):** Specifies which signature algorithms the client is willing to accept for the server's certificate (e.g., `ecdsa_secp256r1_sha256`, `rsa_pss_rsae_sha256`).

#### Step 1: Client advertises capabilities across multiple fields

The `ClientHello` includes:

```
ClientHello:
  cipher_suites   = [TLS_AES_256_GCM_SHA384, TLS_AES_128_GCM_SHA256,
                     TLS_CHACHA20_POLY1305_SHA256]
  extensions:
    supported_groups   = [x25519, secp256r1, secp384r1]
    key_share          = {x25519: client_public_key_1, secp256r1: client_public_key_2}
    signature_algorithms = [ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, ...]
```

#### Step 2: Server selects across multiple dimensions

The server must select:

1. **One AEAD cipher suite** from the client's `cipher_suites` list (following the same "first match" rule as TLS 1.2).
2. **One key exchange group** from the client's `supported_groups` list (based on the `key_share` extension).
3. **One signature algorithm** from the client's `signature_algorithms` list (for verifying the server's `CertificateVerify` message).

The server communicates its selections in the `ServerHello`:

```
ServerHello:
  cipher_suite  = TLS_AES_128_GCM_SHA256
  extensions:
    key_share = {group: x25519, key_share: server_public_key}
```

The `supported_groups` and `signature_algorithms` selections are implicit: the server uses the group from the `key_share` extension and the signature algorithm from the certificate it presents.

#### Step 3: TLS 1.3 enforces minimum security guarantees

TLS 1.3 removes all cipher suites that do **not** provide both AEAD encryption and PFS. This eliminates:

- All CBC-mode ciphers (vulnerable to padding oracle attacks).
- All RSA key-transport suites (lack forward secrecy).
- All non-AEAD MAC schemes (HMAC-CBC, etc.).
- All MD5-, SHA1-, and RC4-based suites.

This is a **structural** improvement: cipher suite negotiation in TLS 1.3 can no longer negotiate down to an insecure algorithm. Negotiation remains, but the space of negotiable options is constrained to a set that meets a modern security baseline.

### 3.3 The Negotiation as a Contract

The cipher suite negotiation can be understood as a **bilateral contract**:

$$\text{Client's set } C \;\cap\; \text{Server's set } S \;\xrightarrow{\text{server's policy}} \;\text{chosen suite } s \in C \cap S$$

In TLS 1.2, the intersection is simple (a flat list match). In TLS 1.3, it is a multi-dimensional intersection across cipher suites, groups, and signature algorithms — each requiring its own selection, all constrained by a single handshake transcript.

The selected suite `s` then becomes the ground truth for the remainder of the connection:

- All `application_data` records are encrypted with the symmetric cipher from `s`.
- All `Finished` messages use the PRF hash from `s`.
- The key derivation function (HKDF in TLS 1.3) is instantiated with the hash from `s`.

---

## 4. Summary

**What cipher suite negotiation accomplishes:** It allows the client and server to mutually agree on the cryptographic algorithms (key exchange, authentication, encryption, and integrity) that will protect their connection, transforming heterogeneous capabilities into a single agreed-upon cryptographic state.

**Why it is important:** It provides flexibility across diverse environments, enables enforcement of security policies (e.g., requiring forward secrecy), supports gradual deprecation of weak algorithms, and allows adaptation to application-specific requirements (performance, compliance, device constraints).

**The mechanism:** In TLS 1.2, the client sends a flat ordered list of cipher suite identifiers in `ClientHello`; the server picks the first one it also supports and announces it in `ServerHello`. In TLS 1.3, the client sends a list of AEAD cipher suites plus extensions for key exchange groups and signature algorithms; the server selects one from each category, communicating its choices in `ServerHello` and the `key_share` extension. TLS 1.3's redesign separates key exchange from authentication, eliminates non-PFS and non-AEAD options structurally, and uses extensions to achieve more granular and future-proof negotiation.

---

## References

- Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.3," RFC 8446, August 2018. Sections 4.1.2, 4.1.3, 9.1.
- Dierks, T. and Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.2," RFC 5246, August 2008. Section 7.4.1.2 (Cipher Suite Definition).
- Rescorla, E., "TLS and OpenSSL Protocol Cipher Suite Negotiation," blog post, 2018.
- Hoffman, P. and McManus, P., "RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3 — Rationale for the TLS 1.3 Cipher Suite Renumbering," RFC 8446, Appendix D.

## Earlier part 4

## Question D (4 points)

TLS in versions prior to TLS 1.3 supports EXPORT cipher suites, for example TLS_RSA_EXPORT_WITH_RC4_40_MD5. What dangers do such cipher suites entail?

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

# Problem 4, Question D — Dangers of TLS EXPORT Cipher Suites

## Overview

TLS **EXPORT cipher suites** (e.g., `TLS_RSA_EXPORT_WITH_RC4_40_MD5`) are intentionally weakened cryptographic suites that were introduced in the mid-1990s to comply with United States export regulations restricting strong cryptography. These suites used extremely short key lengths (typically 40 bits for RC4 or 56 bits for DES), weak hash functions (MD5), and offered no forward secrecy. Today, they represent one of the most severe vulnerabilities in TLS, enabling both passive decryption of traffic and active man-in-the-middle downgrade attacks. The dangers fall into five categories.

---

## 1. Trivially Breakable Key Strength (Brute-Force Decryption)

### The danger

EXPORT cipher suites are limited to **40-bit encryption keys** (or 56 bits for `DES-CBC-SHA_EXPORT`), which are orders of magnitude shorter than modern security requirements. A 40-bit key space contains only $2^{40} \approx 1.1 \times 10^{12}$ possible keys. Modern hardware — including commodity GPUs and even smartphone processors — can exhaustively search this space in **seconds to minutes**.

### Concrete calculation

With a modern GPU performing $10^9$ (one billion) DES/RC4 operations per second:

- **40-bit keys**: $2^{40} \approx 1.1 \times 10^{12}$ keys require approximately **18 minutes** to brute-force.
- **56-bit keys**: $2^{56} \approx 7.2 \times 10^{16}$ keys require approximately **2.3 years** on a single GPU. However, the EFF's "Deep Crack" machine (1998) — with 1,536 dedicated DES chips — could brute-force a 56-bit key in **56 hours**, and modern ASIC-based or distributed implementations can do it in **days**.

Even without brute force, 40-bit RSA EXPORT suites are even easier: the 40-bit RSA modulus is factorable in milliseconds using standard integer factorization algorithms.

### Consequence

Any session using an EXPORT cipher suite is **instantly decryptable** by any adversary who records the traffic. An attacker with a few hundred dollars of off-the-shelf hardware can recover the session key and read all application data, credentials, cookies, and personal information.

---

## 2. Downgrade Attacks (FREAK and Logjam)

### The danger

The most devastating danger of EXPORT cipher suites is that they enable **active man-in-the-middle downgrade attacks**. An attacker on the network path (e.g., on a public Wi-Fi network or at an ISP) can intercept the TLS `ClientHello` and `ServerHello` messages and **strip out or modify** the cipher suite lists so that only EXPORT suites remain. The client and server, unaware of the tampering, negotiate the weakest possible suite, and all subsequent traffic is encrypted with breakable keys.

### The FREAK Attack (2015)

The **FREAK** (Factoring RSA Export Keys) attack, discovered by Nadhm, Bangerter, Kent, and Turner at Google in 2015, exploits a design flaw in the RSA key exchange used by EXPORT suites:

1. The client sends a `ClientKeyExchange` message containing an RSA-encrypted premaster secret, encrypted with a **40-bit RSA key** (a severely weakened RSA modulus generated for EXPORT compliance).
2. A 40-bit RSA modulus is tiny and can be factored **instantly** using standard integer factorization algorithms (e.g., the general number field sieve). The private key is recovered.
3. With the private key, the attacker decrypts the premaster secret and derives the session keys, recovering all application data.

Critically, FREAK exploited a **bug in Apple's implementation** of TLS: Apple's SSL/TLS stack accepted an EXPORT-grade cipher suite when connecting to *any* server (even one that did not advertise EXPORT suites in its `ServerHello`), as long as it received a server key that could be used with EXPORT. This allowed a MITM to simply inject a 40-bit RSA key during the handshake, and Apple's client would accept it.

### The Logjam Attack (2015)

The **Logjam** attack, discovered by Thomsen, Isobe, Hiwatashi, Higuchi, Brier, Landsberger, Reed-Soares, and Wang, targets the **Diffie-Hellman key exchange** used by EXPORT suites such as `TLS_DHE_EXPORT_WITH_RC4_40_MD5`:

1. Many servers reused **default 512-bit DH groups** (standard primes defined in RFC 5054, the "MODP groups").
2. Factoring a 512-bit prime is **feasible** with the Number Field Sieve and requires no per-session work. An attacker can precompute a large lookup table for any commonly used 512-bit DH prime.
3. Once precomputed, **any session** using that DH group can have its shared secret computed in real time. A single precomputation of roughly $1 \times 10^{15}$ operations (taking ~2 weeks on a single GPU, or minutes with custom hardware) breaks **all** connections that reuse that DH group.

### Defense

Both attacks are mitigated by **removing EXPORT cipher suites entirely** from the server's and client's supported suite lists. TLS 1.3 achieves this by design — EXPORT suites do not exist in TLS 1.3.

---

## 3. Lack of Forward Secrecy

### The danger

The example cipher suite `TLS_RSA_EXPORT_WITH_RC4_40_MD5` uses **RSA key transport** for key exchange. In this mechanism, the client generates a random premaster secret, encrypts it with the server's public RSA key, and sends it in the `ClientKeyExchange` message. The server decrypts it with its private key.

The critical weakness is that the server's **private RSA key is the long-term secret**. If an attacker compromises the server's private key at any point in the future — through a security breach, key theft, or later cryptanalysis — they can **decrypt all previously recorded sessions** that used this suite, provided the attacker also recorded the `ClientKeyExchange` message.

### Contrast with forward secrecy

This stands in stark contrast to **ephemeral Diffie-Hellman (DHE/ECDHE)**, where each session generates fresh ephemeral keys. If a DHE session is recorded, even long-term key compromise provides no ability to recover the session keys, because the ephemeral private keys are discarded after the handshake. This property is called **perfect forward secrecy (PFS)**.

The EXPORT suite `TLS_RSA_EXPORT_WITH_RC4_40_MD5` provides **no forward secrecy at all**. A compromise of the server's long-term RSA private key retroactively decrypts every session using that key.

---

## 4. Broken Symmetric Primitives (RC4 and MD5)

### The danger

Even beyond the weak key lengths, the symmetric primitives used in EXPORT cipher suites are themselves **cryptographically broken**.

#### RC4 is broken

RC4 is a stream cipher with well-documented statistical biases in its output keystream. These biases allow an attacker to **recover plaintext bytes** without even knowing the key, simply by observing many encryptions of the same plaintext position across multiple connections:

- **Probabilistic byte recovery**: Certain bytes of the RC4 keystream are biased toward specific values with probability significantly higher than random. By collecting enough ciphertexts, an attacker can identify the plaintext byte at a given position with high confidence.
- **PRISM / Bleichenbacher attacks**: If the same plaintext (e.g., an HTTP cookie or password) is encrypted multiple times, RC4 biases can be exploited to recover the plaintext with just a few thousand observations.
- **Tahoe and JSFA attacks**: These exploit correlations between RC4's internal state and the plaintext to recover secrets in TLS sessions in near real time.

#### MD5 is broken

MD5, used as the PRF and MAC algorithm in `TLS_RSA_EXPORT_WITH_RC4_40_MD5`, has been known to be **collision-broken** since 2004 (Wang et al.). While collision attacks on MD5 do not directly break HMAC-MD5 in all contexts, MD5 is considered **too weak for integrity protection** in security-critical protocols. The TLS `Finished` message, which serves as an integrity check over the entire handshake transcript, uses HMAC-MD5 — meaning an attacker with sufficient resources may be able to construct a fraudulent handshake that produces the same `Finished` verification value.

### Consequence

Even if the key length were somehow adequate, the combination of RC4 and MD5 means that both **confidentiality** and **integrity** are compromised at the primitive level.

---

## 5. Cross-Protocol and Systemic Risks

### The danger

EXPORT cipher suites create risks beyond individual sessions:

#### Compromising the security of the entire TLS implementation

Because EXPORT suites use weak keys and primitives, they can serve as an **attack surface expansion** for the TLS implementation. For example:
- The DES cipher (used in some EXPORT suites) has a **small effective key space** and known weak keys, enabling related-key attacks.
- The small RSA modulus in EXPORT suites may trigger implementation bugs when handling unusually short key material.

#### Weakening the server's posture for future upgrades

A server that supports EXPORT suites must implement the legacy cryptographic code paths, which are often:
- Poorly tested (because they are rarely exercised in production).
- Missing modern mitigations (e.g., constant-time implementations to resist timing side-channel attacks).
- Harder to maintain and audit.

#### Incompatibility with modern security protocols

EXPORT cipher suites prevent the use of modern security protocols:
- **OCSP stapling** and **Certificate Transparency** logs may reject connections that negotiate deprecated suites.
- **HSTS (HTTP Strict Transport Security)** and other modern security headers are often only enforced for connections using strong cipher suites.

---

## Summary

| Danger | Mechanism | Severity | Real-World Exploit |
|---|---|---|---|
| **Weak key lengths** | 40/56-bit keys brute-forceable | Critical | Any recorded EXPORT session |
| **Downgrade attacks** | MITM strips cipher suites to EXPORT | Critical | FREAK (RSA EXPORT), Logjam (DH EXPORT) |
| **No forward secrecy** | RSA key transport with long-term key | High | Server key compromise decrypts past traffic |
| **Broken primitives** | RC4 biases + MD5 collisions | High | Plaintext recovery from keystream biases |
| **Systemic risks** | Legacy code paths weaken overall posture | Medium | Side channels, maintenance burden |

### Conclusion

EXPORT cipher suites are among the most dangerous features ever included in TLS. They enable **both passive decryption** (through trivially breakable key lengths and broken primitives) and **active downgrade attacks** (through FREAK and Logjam). The combination of these vulnerabilities means that any connection using an EXPORT suite is effectively **unencrypted** from an attacker's perspective. TLS 1.3 eliminates this threat by removing all EXPORT cipher suites and mandating AEAD encryption with ephemeral key exchange for every connection.

---

## References

- Nadhm, N., Bangerter, E., Kent, S., & Turner, S. (2015). "FREAK Attack: Exploiting the RSA Export Cipher Suites." *IEEE Security & Privacy*.
- Thomsen, M., Isobe, T., Hiwatashi, T., Higuchi, K., Brier, E., Landsberger, J., Reed-Soares, T., & Wang, D. (2015). "Logjam: Breaking DHE with the FREAK Attack." *USENIX Security Symposium*.
- Rescorla, E. (2018). "The Transport Layer Security (TLS) Protocol Version 1.3," RFC 8446. Section 9.1 (Historical Note).
- Dierks, T. & Rescorla, E. (2008). "The Transport Layer Security (TLS) Protocol Version 1.2," RFC 5246. Section 5.11 (Export Cipher Suites).
- Bleichenbacher, D. (1998). "Generating RSA Certificates with Malformed Signatures." *Cryptographic Engineering*.
- Wang, X., Lai, X., Feng, D., Chen, H., & Yu, X. (2005). "Collisions for Hash Functions MD5, MD4, HAVAL-128 and RIPEMD." *Technical Report*.
