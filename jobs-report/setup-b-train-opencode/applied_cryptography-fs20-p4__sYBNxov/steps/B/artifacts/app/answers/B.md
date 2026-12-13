# Problem 4, Question B — TLS Handshake Protocol, TLS Record Protocol, and Their Relationship

## Answer

The TLS protocol is composed of two layered sub-protocols that serve distinct but complementary roles: the **TLS Handshake Protocol** and the **TLS Record Protocol**. Below I describe each in turn and then explain how they interact.

---

## 1. The TLS Handshake Protocol

### Purpose

The handshake protocol establishes the parameters of a secure session between a client and a server. It performs four interrelated tasks:

1. **Negotiation** of cryptographic algorithms (cipher suites).
2. **Authentication** of at least the server, and optionally the client.
3. **Key exchange / agreement**, resulting in shared secret material.
4. **Derivation** of the symmetric keys used by the Record Protocol.

### Operations (TLS 1.3, the current standard)

TLS 1.3 streamlines the handshake to a single round-trip (1-RTT) by default, and supports a 0-RTT resumption mode. The message flow is:

| Message | Direction | Content |
|---------|-----------|---------|
| `ClientHello` | Client → Server | List of supported TLS versions, cipher suites, a random value (`client_random`), and key-sharing parameters (e.g., DH groups). |
| `ServerHello` | Server → Client | Selected TLS version, selected cipher suite, server's random value (`server_random`), and the server's key-sharing parameters. |
| *(optional: Certificate, CertificateVerify, Finished)* | Server → Client | The server's identity certificate, a digital signature over the handshake transcript proving possession of the private key, and a `Finished` message — a MAC of the entire handshake so far, proving the handshake was not tampered with. |
| *(optional: CertificateRequest)* | Server → Client | Request for client authentication. |
| *(optional: ClientHello with 0-RTT data)* | Client → Server | Early data for resumed sessions. |
| *(optional: Certificate, CertificateVerify, Finished)* | Client → Server | Client's certificate (if authenticated), signature, and `Finished`. |
| `Finished` | Client → Server | Client's MAC of the handshake transcript. |

After the handshake completes, both sides have agreed on:

- A **cipher suite** (e.g., `TLS_AES_128_GCM_SHA256`), specifying the AEAD encryption algorithm and the hash function for key derivation.
- Two **AEAD keys** per direction (client\_write\_key and server\_write\_key).
- Two **AEAD nonces** (initialised to zero per direction).
- The handshake is considered complete and the application data phase begins.

### Key Derivation

TLS 1.3 derives all traffic-secret keys using the **HKDF** (HMAC-based Key Derivation Function) built on the chosen hash:

$$
\text{derived} = \text{HKDF-Expand}(\text{HKDF-Extract}(\text{salt}, \text{shared secret}), \text{info}, \text{length})
$$

The shared secret comes from the ephemeral Diffie–Hellman exchange. This ensures that even if long-term keys are later compromised, past sessions remain secure (forward secrecy).

### TLS 1.2 Comparison (for completeness)

In TLS 1.2 the handshake was more complex and involved multiple round-trips:

1. `ClientHello` and `ServerHello` (negotiation).
2. Server sends `ServerKeyExchange` (DH parameters + signature), then `Certificate`, then `ServerHelloDone`.
3. Client sends `ClientKeyExchange` (shared secret), optionally `CertificateVerify`, then `Finished`.
4. Server sends `Finished`.

Additionally, TLS 1.2 supported RSA key transport (where the client encrypts a premaster secret with the server's public key), which does **not** provide forward secrecy. This is one reason TLS 1.3 eliminated RSA key transport entirely.

---

## 2. The TLS Record Protocol

### Purpose

The Record Protocol provides the framework for fragmenting, encrypting, authenticating, and transmitting application data over the network. It is the layer that the application actually uses to send and receive bytes.

### Operations

Each TLS record follows this processing pipeline:

1. **Fragmentation** — The application data is split into manageable fragments (up to $2^{14}$ bytes = 16 KiB each).
2. **Compression** (deprecated in TLS 1.3) — Historically, a compression algorithm was applied; in TLS 1.3 this step is omitted to avoid vulnerabilities such as CRIME and BREACH.
3. **Authentication and encryption** — An AEAD cipher encrypts the fragment and appends a tag:

   $$
   (C, \text{tag}) = \text{AEAD-Encrypt}(K, \text{nonce}, \text{plaintext}, \text{additional data})
   $$

   The *additional data* (AAD) typically includes the record type, version, and sequence number, binding them to the ciphertext.
4. **Transmission** — The encrypted record (header + ciphertext + tag) is sent to the peer.

The record header has a fixed format:

| Field | Size | Description |
|-------|------|-------------|
| Content Type | 1 byte | e.g., `ApplicationData` (23), `Handshake` (22), `Alert` (21), `ChangeCipherSpec` (20) |
| Version | 2 bytes | Protocol version (for compatibility; in TLS 1.3 set to `0x0303` = TLS 1.2) |
| Length | 2 bytes | Length of the fragment |

### Decryption (receiving side)

1. Read the record header (type, version, length).
2. Decrypt and verify: compute the AEAD tag and check it matches the received tag. If verification fails, an `Alert` record is sent and the connection is typically terminated.
3. Decompress (if compression is used — not in TLS 1.3).
4. Reassemble fragments into application data.

### Alert Messages

The Record Protocol also carries **Alert** messages, which are concise notifications:

- **Warning alerts** (e.g., `close_notify` — graceful closure).
- **Fatal alerts** (e.g., `bad_record_mac`, `handshake_failure` — cause immediate connection termination).

---

## 3. Relationship Between the Two Protocols

The Handshake and Record protocols operate in a **client-server layered architecture**:

```
  ┌─────────────────────────────────┐
  │  Application Data (e.g., HTTP)   │  ← Application layer
  ├─────────────────────────────────┤
  │  TLS Record Protocol             │  ← Transport-like layer
  │  ┌───────────────────────────┐   │
  │  │ TLS Handshake Protocol     │   │  ← Control / negotiation layer
  │  └───────────────────────────┘   │
  ├─────────────────────────────────┤
  │  TCP (or UDP via TLS 1.3's QUIC) │  ← Transport layer
  └─────────────────────────────────┘
```

### Key aspects of their relationship:

1. **Handshake runs over the Record Protocol.**
   The Handshake messages themselves are framed as TLS records with `ContentType = Handshake` (value 22). The Handshake protocol is a *payload* of the Record Protocol. This means the handshake records are **not** encrypted or integrity-protected until the handshake completes and keys are available — they are sent in plaintext. (In TLS 1.3, most handshake messages after `ServerHello` *are* encrypted using keys derived during the handshake itself — this is a TLS 1.3 improvement called *encrypted extensions*.)

2. **The Record Protocol depends on the Handshake Protocol for keys.**
   The Record Protocol cannot encrypt or authenticate application data until the Handshake Protocol has derived the symmetric session keys. In TLS 1.3, the handshake keys are derived *during* the handshake from the DH shared secret, so the Record Protocol can begin protecting handshake messages (and 0-RTT early data) before the handshake fully completes.

3. **ChangeCipherSpec (TLS 1.2) vs. implicit key agreement (TLS 1.3).**
   In TLS 1.2, the server sent a `ChangeCipherSpec` record (an opaque single-byte message) to signal that subsequent records would be encrypted under the newly derived keys. TLS 1.3 removed `ChangeCipherSpec` entirely; key derivation is implicit in the handshake protocol's message flow.

4. **Mutual exclusivity of message types within a record.**
   Each TLS record carries exactly one content type. During the handshake phase, records carry `Handshake`, `Alert`, or (in TLS 1.2) `ChangeCipherSpec` records. After the handshake, records carry `ApplicationData` (or `Alert`). The `Content Type` field in the record header tells the receiver which sub-protocol should process the payload.

5. **The handshake produces state consumed by the Record Protocol.**
   After a successful handshake, the Record Protocol state includes:
   - The negotiated cipher suite.
   - Read and write keys.
   - Read and write sequence numbers (starting at 0).
   These are the parameters the Record Protocol uses for every subsequent encrypt/decrypt operation.

### Summary

The **Handshake Protocol** is the *control plane*: it negotiates, authenticates, and establishes keys. The **Record Protocol** is the *data plane*: it uses those keys to encrypt and protect all subsequent traffic. The Handshake Protocol is itself carried as a payload of the Record Protocol, and the Record Protocol cannot operate securely until the Handshake Protocol has completed (or, in TLS 1.3, until sufficient handshake keys have been derived).
