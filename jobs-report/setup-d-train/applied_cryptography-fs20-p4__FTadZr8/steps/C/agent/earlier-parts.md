# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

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
