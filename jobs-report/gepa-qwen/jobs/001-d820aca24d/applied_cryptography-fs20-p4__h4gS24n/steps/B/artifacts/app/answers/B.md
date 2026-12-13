# Problem 4B — TLS Handshake Protocol and TLS Record Protocol

## Overview

TLS is built from two layered sub-protocols that operate at different stages and serve fundamentally different purposes:

1. **The TLS Handshake Protocol** — runs *first*, establishing cryptographic parameters and keys for a secure session.
2. **The TLS Record Protocol** — runs *after* the handshake (and periodically during it), providing the actual per-record encryption, authentication, and transport of application data.

They relate to one another in a producer–consumer relationship: the Handshake Protocol is the key-establishment phase that "configures" the Record Protocol, and the Record Protocol is the data-transport mechanism that *uses* the keys and parameters negotiated by the Handshake.

---

## 1. The TLS Handshake Protocol

### High-Level Purpose

The Handshake Protocol negotiates all security parameters for a session and authenticates at least the server (and optionally the client). It operates over a reliable channel — its own messages are integrity-protected but *not* encrypted until the handshake itself is complete (hence the "handshake" metaphor of securely agreeing on keys before encrypting anything).

### Major Operations

The handshake follows a well-defined sequence of message exchanges between Client and Server. Below we describe the flow for TLS 1.2 / TLS 1.3 (noting differences where relevant).

---

### TLS 1.2 Handshake Flow

| Step | Direction | Message | Purpose |
|------|-----------|---------|---------|
| 1 | Client → Server | **ClientHello** | Proposes protocol version, random value, cipher suite preferences, and extension list. |
| 2 | Server → Client | **ServerHello** | Chooses protocol version, cipher suite, compression method; sends server random value. |
| 3 | Server → Client | **Certificate** (optional) | Sends the server's X.509 certificate chain for authentication. |
| 4 | Server → Client | **ServerKeyExchange** (optional) | Supplies additional key-exchange parameters (e.g., DH/ECDH server parameters) signed with the server's private key. |
| 5 | Server → Client | **CertificateRequest** (optional) | Requests a client certificate for mutual authentication. |
| 6 | Server → Client | **ServerHelloDone** | Signals the server's part of the handshake is complete. |
| 7 | Client → Server | **Certificate** (optional) | Sends client certificate if requested. |
| 8 | Client → Server | **ClientKeyExchange** | Supplies key-exchange data (e.g., pre-master secret, or ephemeral DH value). |
| 9 | Client → Server | **CertificateVerify** (optional) | Signs a hash of all handshake transcript so far, proving possession of the client's private key. |
| 10 | Both | **ChangeCipherSpec** | Not a handshake message per se; a one-line record instructing the Record Protocol to begin using the newly derived keys. |
| 11 | Both | **Finished** | HMAC of the entire handshake transcript under the new keys. Verifies handshake integrity and confirms key agreement. |

After step 11, the handshake is complete and encrypted application data can be exchanged via the Record Protocol.

### Key Derivation (TLS 1.2)

The Handshake Protocol derives all traffic keys using the following PRF-based derivation:

$$
\text{master\_secret} = \text{PRF}(\text{pre\_master\_secret}, \text{"master secret"}, \text{ClientHello.random} \mathbin\| \text{ServerHello.random})
$$

$$
\text{key\_block} = \text{PRF}(\text{master\_secret}, \text{key expansion source}, \text{ClientHello.random} \mathbin\| \text{ServerHello.random})
$$

The `key_block` is then split into:
- Client write MAC key, Server write MAC key
- Client write encryption key, Server write encryption key
- Client write IV, Server write IV

Each direction gets its own set of keys, ensuring bidirectional security.

### TLS 1.3 Simplified Flow

TLS 1.3 streamlined the handshake significantly:

1. **ClientHello** → includes key-share extensions (ephemeral public keys), PSK binders, and other extensions.
2. **ServerHello** → confirms parameters.
3. **EncryptedExtensions** → server extensions (e.g., SNI).
4. **Certificate** → server certificate chain.
5. **CertificateVerify** → server signature.
6. **Finished** → server verifies handshake transcript.
7. *(Server may request client certificate at this point.)*
8. **Client Certificate + CertificateVerify + Finished** → client authentication.

All handshake messages after ServerHello are encrypted (unlike TLS 1.2 where Certificate, KeyExchange, etc. were sent in the clear). Key derivation uses the HKDF construction with a hash of the transcript:

$$
\text{shared\_secret} = \text{DH}(\text{client\_ephemeral}, \text{server\_ephemeral})
$$

$$
\text{deriving}(\dots) \xrightarrow{\text{HKDF}} \text{handshake traffic key, application traffic key, \dots}
$$

---

## 2. The TLS Record Protocol

### High-Level Purpose

The Record Protocol operates *on top* of the Handshake (and other) protocols and provides per-record confidentiality, integrity, and ordered delivery for all application data. It is the workhorse that actually carries encrypted user data.

### Major Operations

Every record sent over TLS follows this structure:

```
+---------------------+------------------------+------------------------+
|   Content Type      |      Version           |     Length             |
|   (1 byte)          |      (2 bytes)         |     (2 bytes)          |
+---------------------+------------------------+------------------------+
|                   Encrypted/Payload Data                           |
+--------------------------------------------------------+----------+
```

#### Sending (Record Layer)

1. **Fragment** → The upper-layer protocol data (application data, handshake messages, alerts, etc.) is segmented into fragments of at most $2^{14}$ bytes.

2. **Compress** → (TLS 1.0–1.1 only; deprecated in TLS 1.3.) In TLS 1.3, compression is never used.

3. **Compute MAC / Authenticate** →
   - **TLS 1.2 (CBC + HMAC)**: A MAC is appended to the plaintext: $ \text{MAC}(K_{mac}, \text{sequence\_number} \mathbin\| \text{content\_type} \mathbin\| \text{version} \mathbin\| \text{plaintext}) $. The result is then encrypted.
   - **TLS 1.2 (AEAD)** / **TLS 1.3**: The plaintext is encrypted using an AEAD cipher (e.g., AES-GCM, ChaCha20-Poly1305), which simultaneously provides confidentiality and integrity: $ \text{AEAD\_encrypt}(K, \text{nonce}, \text{plaintext}, \text{AAD}) $, where AAD includes the record header.

4. **Encrypt** → The data (and MAC, in non-AEAD mode) is encrypted using the negotiated symmetric cipher and session key.

5. **Send** → The encrypted record is transmitted over the underlying reliable transport (typically TCP).

The record sequence number (a 64-bit counter per direction, initialized to 0 and incremented per record) is used as part of the MAC/AEAD input to prevent record reordering and replay.

#### Receiving (Record Layer)

1. **Read** → Read a record from the transport.
2. **Decrypt / Verify** → Decrypt and verify the MAC or AEAD tag. If verification fails, an `illegal_message` or `bad_record_mac` alert is sent and the connection is terminated.
3. **Decompress** → (TLS 1.0–1.1 only.)
4. **Reassemble** → Fragments are reassembled and passed to the appropriate upper-layer protocol (e.g., the Handshake Protocol, Alert Protocol, or application data).

### Record Layer Content Types

| Content Type (1 byte) | Upper-Layer Protocol |
|---|---|
| 20 (0x14) | ChangeCipherSpec |
| 21 (0x15) | Alert |
| 22 (0x16) | Handshake |
| 23 (0x17) | Application Data |
| 24 (0x18) | Application Data (TLS 1.3 remapped all to 23) |

---

## 3. Relationship Between Handshake and Record Protocols

The relationship between the two protocols can be described at four levels:

### (a) Temporal / Procedural Relationship

The Handshake Protocol *must* complete successfully before the Record Protocol can begin transmitting application data. The handshake "opens the gate" to encrypted data transfer. In TLS 1.3, some data can be sent early (0-RTT / early data), but this is a special case that still requires the core handshake to eventually complete.

### (b) Key-Derivation Relationship

The Handshake Protocol produces the cryptographic keys; the Record Protocol consumes them. Every symmetric key, nonce, and MAC key used by the Record Protocol is derived by the Handshake Protocol through the PRF/HKDF key-derivation functions. The Record Protocol has no keys of its own — it is entirely configured by the Handshake.

### (c) Layered / Encapsulation Relationship

TLS is a layered protocol architecture. From top to bottom:

```
  Application Data  (e.g., HTTP)
  ┌─────────────────────────────────┐
  │    Record Protocol              │ ← per-record encryption & integrity
  ├─────────────────────────────────┤
  │    Handshake Protocol           │ ← key exchange & authentication
  ├─────────────────────────────────┤
  │    ChangeCipherSpec Protocol    │ ← one-line signaling
  ├─────────────────────────────────┤
  │    Alert Protocol               │ ← error/status notifications
  └─────────────────────────────────┘
       │
   TCP / UDP (transport)
```

All upper-layer protocol messages (Handshake, Alert, ChangeCipherSpec) are encapsulated as records by the Record Protocol. The `Content Type` field in the record header identifies which upper-layer protocol received the data at the receiver.

### (d) Mutual Integrity Binding

The two protocols are cryptographically bound together:

- The **Finished** messages (the last handshake messages) are computed as a MAC of the *entire handshake transcript* under the keys derived from that same transcript. This means the Record Protocol's keys depend on every handshake message that was exchanged, and the Handshake Protocol's final confirmation depends on the same keys the Record Protocol will use. Any tampering with the handshake changes both the keys *and* causes the Finished verification to fail, preventing the Record Protocol from ever activating with mismatched parameters.

- Similarly, in TLS 1.3, the PSK binders in ClientHello are MACs of the full handshake transcript, binding the resumption handshake to the original session.

### (e) Key Rollover / Renegotiation

The two protocols are independent enough that the Handshake Protocol can be invoked *after* the Record Protocol has been transmitting data (renegotiation in TLS 1.2, or early-data rehandshake in TLS 1.3). This allows key rollover without closing the underlying transport connection. The Record Protocol seamlessly switches to the new keys once a new handshake completes.

---

## Summary

| Aspect | Handshake Protocol | Record Protocol |
|---|---|---|
| **Phase** | Session setup / key establishment | Data transfer |
| **Confidentiality** | Messages in the clear (TLS 1.2); encrypted after ServerHello (TLS 1.3) | All application data encrypted |
| **Integrity** | Transcript-bound Finished messages | Per-record MAC / AEAD tag |
| **Keys** | Derives keys via PRF/HKDF | Consumes keys for encryption |
| **Content Types** | Handshake messages (ClientHello, ServerHello, Certificate, etc.) | Application data, alerts, ChangeCipherSpec |
| **Dependency** | Independent (runs first) | Depends on Handshake for keys |

In essence, the **Handshake Protocol is the negotiator** and the **Record Protocol is the transporter** — together they provide the complete TLS security service.
