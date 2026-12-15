# Question B – TLS Handshake and TLS Record Protocols

TLS (Transport Layer Security) is composed of two layered sub-protocols: the **TLS Handshake Protocol** and the **TLS Record Protocol**. These protocols work together to establish a secure communication channel and then protect application data sent over that channel.

---

## 1. The TLS Record Protocol

### Purpose

The TLS Record Protocol is the lowest layer of the TLS protocol suite. It sits directly above the transport layer (typically TCP) and provides a framed, protected transport for all higher-layer TLS protocol data, including handshake messages, change-cipher-spec notifications, alert messages, and application data.

### Operations

Each TLS record follows a common structure consisting of three fields:

1. **Content Type** (1 byte) — Identifies the type of the payload. Standard values include:
   - `ChangeCipherSpec` (20)
   - `Alert` (21)
   - `Handshake` (22)
   - `Application Data` (23)
   - `Heartbeat` (24, in TLS 1.1–1.2)

2. **Version** (2 bytes) — The TLS protocol version of the record (e.g., 0x0303 for TLS 1.2, 0x0304 for TLS 1.3).

3. **Length** (2 bytes) — The length in bytes of the **plaintext** record payload (in TLS 1.0–1.1) or the **encrypted** record payload (in TLS 1.2 and later).

4. **Payload** (variable length) — The actual data being transmitted.

### How the Record Protocol Protects Data

For application data records (and for handshake records after the handshake has begun), the payload is processed through a cryptographic pipeline:

- **Compression** (deprecated in TLS 1.2, removed in TLS 1.3): The plaintext may be compressed using a defined algorithm. Modern TLS disables compression to mitigate attacks like CRIME and BREACH.
- **MAC computation** (TLS 1.0–1.1): A Message Authentication Code is computed over the plaintext and sequence number.
- **Encryption**: The payload (plaintext or plaintext + MAC) is encrypted using the negotiated symmetric cipher (e.g., AES-CBC, AES-GCM, ChaCha20).
- **Transmission**: The resulting ciphertext is sent over the underlying transport.

In TLS 1.2+, AEAD ciphers (AES-GCM, ChaCha20-Poly1305) combine encryption and authentication into a single operation. In TLS 1.3, all record-layer payloads (except ChangeCipherSpec, which is kept only for compatibility) are encrypted.

### Key States: `Read` and `Write`

The Record Protocol maintains **two independent cryptographic states** per connection:
- **Write state**: keys, MAC secret, encryption key, IV/nonce, and sequence number used to encrypt outgoing records.
- **Read state**: keys, MAC secret, decryption key, IV/nonce, and sequence number used to decrypt incoming records.

These states are initially null and become active only after the handshake completes.

---

## 2. The TLS Handshake Protocol

### Purpose

The TLS Handshake Protocol operates at the application-data layer of the Record Protocol — that is, handshake messages are themselves carried as TLS records with content type `Handshake` (22). Its purpose is to negotiate cryptographic parameters and establish the keying material that the Record Protocol will use for the subsequent data transfer phase.

### High-Level Operations

The exact sequence of messages varies depending on the key exchange method, the TLS version, and whether a session resumption is performed. Below is a canonical description using TLS 1.2 with ECDHE + RSA authentication.

#### Step 1 – Client Hello

The client initiates the connection by sending a **ClientHello** message containing:
- The highest TLS version the client supports.
- A cryptographically random 32-byte **ClientRandom** value.
- A list of supported cipher suites (each specifying a key exchange algorithm, a bulk encryption algorithm, and a MAC algorithm).
- A list of supported compression methods.
- An optional list of supported elliptic curves and ECDHE points (for ECDHE key exchange).
- A SNI (Server Name Indication) extension, if applicable.

This message establishes the client's capabilities and kicks off the negotiation.

#### Step 2 – Server Hello

The server responds with a **ServerHello** message containing:
- The TLS version to be used for this connection (the highest version mutually supported).
- A cryptographically random 32-byte **ServerRandom** value.
- The selected cipher suite from the client's list.
- The selected compression method (normally `null`).
- Optional extensions (e.g., renegotiation info, supported groups, key share).

At this point, both parties know which cryptographic algorithms to use.

#### Step 3 – Server Certificate

The server sends its **Certificate** message, containing:
- The server's X.509 certificate (and optionally the full certificate chain up to a trusted root CA).
- The certificate binds the server's identity (e.g., a domain name) to its public key and is signed by a CA.

#### Step 4 – Server Key Exchange (for ECDHE)

If the selected cipher suite uses an ephemeral key exchange (e.g., ECDHE), the server sends a **ServerKeyExchange** message containing:
- The server's ECDHE public key (elliptic curve point).
- Parameters defining the ephemeral curve.
- A signature over all handshake messages exchanged so far, computed with the server's long-term private key.

#### Step 5 – Server Hello Done

The server sends a **ServerHelloDone** message, indicating that it has finished sending its handshake messages.

#### Step 6 – Client Key Exchange

The client sends a **ClientKeyExchange** message containing:
- The client's ECDHE public key.
- Using its own ephemeral private key and the server's ephemeral public key, both the client and server compute the same **ECDHE shared secret** via scalar multiplication on the elliptic curve.

From this shared secret, combined with ClientRandom and ServerRandom, both parties derive the **pre-master secret** and then all subsequent symmetric keys (master secret → session keys) using the PRF (Pseudorandom Function).

#### Step 7 – Change Cipher Spec + Finished

- The client sends a **ChangeCipherSpec** record, signaling that all subsequent records will be encrypted with the freshly derived keys.
- The client immediately sends a **Finished** message (encrypted), which contains a MAC of all previous handshake messages. This proves that the handshake was not tampered with and that both parties have derived the same keys.
- The server responds with its own **ChangeCipherSpec** and encrypted **Finished** message.

At this point, the handshake is complete, and the Record Protocol transitions from its null state to its active read/write state for both directions.

---

## 3. How the Two Protocols Relate to One Another

### Layering

The TLS architecture is layered:

```
┌─────────────────────────────────┐
│  Application Protocol (HTTP,   │
│  SMTP, FTP, etc.)              │
├─────────────────────────────────┤
│  TLS Record Protocol            │
│  ┌───┬──────┬────────┬────────┐ │
│  │CT │Ver   │Length  │Payload │ │
│  └───┴──────┴────────┴────────┘ │
│    Payload can be:               │
│    • Application data (encrypted)│
│    • Handshake messages          │
│    • ChangeCipherSpec            │
│    • Alert messages              │
├─────────────────────────────────┤
│  TLS Handshake Protocol          │
│  (messages encapsulated as       │
│   Record Protocol payloads       │
│   with Content-Type = 22)        │
├─────────────────────────────────┤
│  TCP (transport layer)           │
└─────────────────────────────────┘
```

The Handshake Protocol uses the Record Protocol as its transport medium. Every Handshake message is wrapped in a TLS record with content type `Handshake` (22). Conversely, the Record Protocol uses the keying material and cipher parameters negotiated by the Handshake Protocol to encrypt and protect records.

### Phases of a TLS Connection

A TLS connection proceeds in two distinct phases, governed by the interplay of these two protocols:

| Phase | Protocol Active | Description |
|-------|----------------|-------------|
| **Handshake phase** | Handshake Protocol sends plaintext records (encrypted only after key establishment); Record Protocol uses null/initial keys. | The two parties negotiate algorithms, authenticate each other, and derive symmetric keys. |
| **Data transfer phase** | Handshake Protocol is idle; Record Protocol encrypts and MACs all application data. | All subsequent records carry application data (content type `Application Data`, 23), fully encrypted. |

### Key Relationship

1. **The Handshake Protocol configures the Record Protocol.** The handshake negotiates the cipher suite, derives the symmetric keys, and transitions the Record Protocol from its initial (null) read and write states to active cryptographic states.

2. **The Record Protocol transports the Handshake Protocol.** Handshake messages are not sent directly over TCP; they are encapsulated as TLS records. Even during the handshake, the protocol uses the Record Protocol framing, though the records are sent in the clear (until keys are established) because the purpose is to establish those keys.

3. **Mutual dependency.** The Record Protocol cannot function without the Handshake Protocol (there would be no keys), and the Handshake Protocol cannot function without the Record Protocol (there would be no transport). They are complementary sub-protocols designed to work in tandem.

---

## Summary

The **TLS Record Protocol** provides a framing and cryptographic layer for all TLS traffic — encrypting, authenticating, and sequencing data. The **TLS Handshake Protocol** negotiates the cryptographic parameters and establishes the keys that the Record Protocol needs to operate. The Handshake Protocol is itself carried as plaintext (then encrypted) TLS records, and its output — the negotiated keys — drives the Record Protocol's encryption and authentication of all subsequent application data. Together, these two sub-protocols establish a secure, authenticated, and integrity-protected communication channel.
