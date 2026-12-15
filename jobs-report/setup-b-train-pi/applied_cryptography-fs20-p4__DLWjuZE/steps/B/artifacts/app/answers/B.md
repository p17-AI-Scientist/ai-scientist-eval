# Question B: TLS Handshake and Record Protocols

## Overview

The TLS protocol is layered into two distinct sub-protocols, each with a specific role, operating on the same transport connection (typically TCP). They are tightly coupled: the **TLS Handshake Protocol** establishes the security parameters for the session, and the **TLS Record Protocol** provides the framing and protection layer for all application data and even for the handshake messages themselves (from the server's *ServerHello* onward).

---

## 1. The TLS Handshake Protocol

The Handshake Protocol negotiates the parameters of a secure session. Its primary objectives are to:

- Authenticate the server (and optionally the client),
- Exchange keying material securely,
- Agree on cryptographic algorithms (the *ciphersuite*),
- Derive a set of **master secrets** and session keys used by the Record Layer.

### High-Level Operation (TLS 1.2, illustrating the key phases)

```
Client                          Server
  |--- ClientHello -------------->|
  |                               |-- ServerHello ----->|
  |                               |-- Certificate ------>|
  |                               |-- ServerKeyExchange ->|
  |                               |-- CertificateRequest ->|
  |<-- 200 OK (2-RTT)  <---------|
  |-- Certificate -------------->|
  |-- ClientKeyExchange ---------->|
  |-- CertificateVerify ---------->|
  |-- ChangeCipherSpec ---------->|
  |-- Finished ------------------>|
  |                               |-- ChangeCipherSpec ->|
  |<-- Finished --------------  <-|
  |<== Secure bidirectional channel ==>|
```

### Step-by-step Description

1. **ClientHello** — The client initiates the handshake, sending:
   - A TLS version it supports,
   - A 32-byte random value (`ClientRandom`) and a timestamp,
   - A list of supported ciphersuites (e.g., `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256`),
   - A list of supported signature algorithms,
   - Extension data (SNI, ALPN, supported groups, key shares, etc.).

2. **ServerHello + Certificate** — The server responds with:
   - Its chosen ciphersuite,
   - A 32-byte random value (`ServerRandom`),
   - A **X.509 certificate** (or certificate chain) containing its public key,
   - Optionally, **ServerKeyExchange**, which sends parameters for the key exchange (e.g., an ephemeral ECDH public key and its signature over the handshake transcript).

3. **Client Key Exchange** — The client sends its key-exchange response:
   - For ephemeral DH variants (ECDHE), an ephemeral public key; the shared secret is computed locally using the server's ephemeral public key and the client's own ephemeral private key.
   - For static RSA key transport, the client encrypts a *pre-master secret* with the server's public key.

4. **CertificateVerify (optional client auth)** — If the server requested client authentication, the client signs the handshake transcript with its private key, allowing the server to verify the client's certificate.

5. **ChangeCipherSpec** — Both parties send a single-byte `ChangeCipherSpec` message to signal that all subsequent messages will be protected using the newly derived keys.

6. **Finished** — Both parties send a `Finished` message, which is a **MAC (or AEAD tag) over the entire handshake transcript** using the derived keys. This is the critical verification step: if the `Finished` messages match, both parties are assured that:
   - The handshake has not been tampered with,
   - Both parties have independently derived the same set of session keys,
   - An active MITM attacker who could not forge the handshake signatures could not have modified the exchange unnoticed.

### Key Derivation

Upon completion of the handshake, both parties derive session keys from a **master secret** (or, in TLS 1.3, from the *early secret* / *handshake secret* / *traffic secret* hierarchy). The key derivation function (HKDF in TLS 1.3; the PRF based on MD5+SHA-1 in TLS 1.2) takes as input the master secret and the two *Random* values (`ClientRandom || ServerRandom`) to produce:

- Client write encryption key,
- Server write encryption key,
- Client write MAC key,
- Server write MAC key,
- Client write IV,
- Server write IV.

These keys are then used exclusively by the Record Layer.

---

## 2. The TLS Record Protocol

The Record Protocol is the lower layer that actually carries data. It operates on **records**, which are self-contained units of application data or control messages. It provides the cryptographic protection (confidentiality and integrity) for the channel.

### Record Structure

Each TLS record has the following format:

```
+-------------+-------------+------------------+
| ContentType |   Version   |     Length       |
|  (1 byte)   |  (2 bytes)  |   (2 bytes)      |
+-------------+-------------+------------------+
|             Encrypted/Authenticated Data      |
+-----------------------------------------------+
```

The five record types defined by the specification are:

| Content Type (value) | Purpose                                           |
|----------------------|---------------------------------------------------|
| ChangeCipherSpec (20)| Signals that subsequent records are encrypted     |
| Alert (21)           | Indicates warnings or fatal errors                |
| Handshake (22)       | Carries handshake protocol messages               |
| Application Data (23)| Carries application data (HTTP, SMTP, etc.)       |
| Heartbeat (24)*      | Keep-alive mechanism (RFC 6520; optional)         |

*\*Deprecated due to the Heartbleed vulnerability.*

### High-Level Operation

1. **Framing** — The Record Layer takes a block of data (e.g., an HTTP response), fragments it into manageable chunks (max 16,383 bytes per fragment), prepends the record header, and applies cryptographic protection.

2. **Cryptographic Protection** — Depending on the negotiated ciphersuite:
   - **AEAD mode** (e.g., AES-GCM, ChaCha20-Poly1305, used in TLS 1.3): encrypts the plaintext and appends an authentication tag. The 96-bit IV is derived from a 32-bit explicit nonce combined with a 64-bit sequence number:
     ```
     nonce = explicit_nonce || sequence_number
     ciphertext = AEAD_Encrypt(key, nonce, plaintext, associated_data)
     ```
     The *associated data* includes the record header fields (content type, version, length).
   - **MAC-then-Encrypt** (TLS 1.2 legacy): computes a MAC over the plaintext (and associated data), encrypts the concatenation, and appends the IV.

3. **Transmission** — The protected record is sent over the underlying transport (TCP).

4. **Reception** — The receiving side reads the record header, verifies the content type and version, decrypts and authenticates the payload (rejecting the record if the tag/MAC verification fails), reassembles fragments, and passes the resulting plaintext to the appropriate higher-layer protocol (Handshake, Alert, or Application Data).

### Sequence Numbers and Replay Protection

Each connection maintains two sequence numbers (one for the client, one for the server), both starting at 0 and incrementing for every record sent. The sequence number is:
- Included in the AEAD nonce (in TLS 1.3 and AEAD ciphersuites of TLS 1.2),
- Included in the MAC computation (in TLS 1.2 MAC-then-Encrypt),
- Never reset during the connection.

This ensures every record is uniquely authenticated and provides replay protection within the connection.

---

## 3. How the Two Protocols Relate

The relationship between the Handshake and Record protocols is best understood in terms of their **layered dependency** and **temporal ordering**:

### Dependency: Handshake First, Then Record

The Handshake Protocol **must complete successfully** before the Record Protocol can protect any *Application Data*. This is because the Record Layer's keys are *derived from the Handshake*. Without a completed handshake, the client and server do not share a symmetric key and therefore cannot encrypt or authenticate application data.

This dependency is enforced in the protocol flow: the `ChangeCipherSpec` message acts as a synchronization point, signaling "keys are now ready." The `Finished` message serves as the final proof that both parties share the same keys.

### Nested Operation: Handshake Messages Are Sent Over the Record Layer

The Handshake Protocol does not operate on a separate connection — its messages are **carried as payloads inside Handshake-type records** on the Record Layer. This is why we say that even the handshake is protected starting from the server's *ServerHello*:

| Record Type     | Before ServerHello              | After ServerHello (in TLS 1.2) / Always (in TLS 1.3) |
|-----------------|----------------------------------|------------------------------------------------------|
| Content Type    | Handshake (plaintext)           | Handshake (encrypted with handshake traffic keys)   |
| Content Type    | Application Data (N/A yet)      | Application Data (encrypted with application traffic keys) |

- In **TLS 1.2**, the ClientHello is sent in the clear (unencrypted), and the server's ServerHello is also sent in the clear. All subsequent handshake messages, as well as all application data, are encrypted.
- In **TLS 1.3**, all handshake messages after the ClientHello are encrypted with *handshake encryption keys* derived from the first key exchange (the KeyShare). Only the ClientHello is sent unencrypted.

This design means the Record Protocol acts as a **cryptographic tunnel** that is progressively "turned on" during the handshake — first for the server's responses, then (after the Finished message) for all subsequent traffic.

### Shared Cryptographic Resources

Both protocols use the same underlying cryptographic primitives but at different stages:

| Resource          | Handshake Protocol                         | Record Protocol                                    |
|-------------------|--------------------------------------------|-----------------------------------------------------|
| Key exchange      | Public-key cryptography (RSA, DHE, ECDHE)  | Symmetric encryption (AES, ChaCha20)               |
| Authentication    | Digital signatures (RSA, ECDSA, EdDSA)     | MAC / AEAD tags                                     |
| Key derivation    | HKDF / PRF to derive session keys          | Uses session keys for per-record encryption/MAC     |
| Randomness        | `ClientRandom`, `ServerRandom` in handshake| Sequence number (monotonically increasing)          |

---

## Summary

The TLS architecture separates **key establishment** (Handshake Protocol) from **data transport** (Record Protocol), but tightly couples them through key derivation. The Handshake negotiates identities and derives shared secrets using public-key cryptography. The Record Layer then uses those shared secrets to provide symmetric-key confidentiality and integrity for all subsequent communication — including, in TLS 1.3, the handshake messages themselves. This layered, sequential design ensures that the secure channel is fully established (authenticated identities, agreed-upon algorithms, derived keys, and verified Finished messages) before any sensitive application data is exchanged.
