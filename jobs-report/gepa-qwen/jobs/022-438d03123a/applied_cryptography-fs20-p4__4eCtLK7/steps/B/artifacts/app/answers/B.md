# Problem 4B — TLS Handshake Protocol, TLS Record Protocol, and Their Relationship

## 1. The TLS Handshake Protocol

The TLS Handshake Protocol is responsible for negotiating all security parameters before any application data is exchanged. In TLS 1.3 (RFC 8446), the handshake is streamlined into a well-defined sequence of message exchanges that establish identity, negotiate algorithms, and derive cryptographic keys. The handshake operates over a separate logical channel from application data and consists of the following high-level operations:

### 1.1 ClientHello

The client initiates the handshake by sending a `ClientHello` message containing:
- A TLS **version** it supports (used to negotiate the highest mutually supported version).
- A **random value** (32 bytes: 28 bytes of client-generated entropy + 4 bytes of a Unix timestamp in TLS 1.2).
- A list of **supported cipher suites** (each cipher suite specifies the key exchange, authentication, bulk encryption, and MAC/AEAD algorithm).
- A list of **supported groups** (elliptic curves for key exchange, e.g., `x25519`, `secp256r1`).
- A list of **signature algorithms** it supports for authentication.
- Extensions, most notably the **key share** extension (TLS 1.3), which contains the client's ephemeral public key for the agreed key exchange.

### 1.2 ServerHello and Server Credentials

The server responds with a `ServerHello` message containing:
- The negotiated **TLS version**.
- The server's **random value** (32 bytes).
- The selected **cipher suite** and other negotiated parameters.
- The server's **key share** (its ephemeral public key for key exchange).
- Relevant **extensions**.

In TLS 1.3, the `ServerHello` is followed by additional messages sent in the **encrypted handshake phase**:
- **EncryptedExtensions**: Contains non-cryptographic extensions (e.g., `server_name`, `early_data`).
- **CertificateRequest** (optional): Sent when client authentication is required.
- **Certificate**: The server's X.509 certificate chain, proving its identity.
- **CertificateVerify**: The server signs the handshake transcript to prove possession of the private key corresponding to the certificate.
- **Finished**: A verification message. It is an encrypted HMAC of the entire handshake transcript, allowing both parties to confirm that the handshake has not been tampered with.

### 1.3 Key Derivation

Both parties independently derive a full set of cryptographic keys from a shared secret established via key exchange (typically Elliptic Curve Diffie-Hellman, ECDHE):

1. **ECDHE key exchange**: The client and server combine their ephemeral key pairs to compute a shared secret.
2. **HKDF (HMAC-based Key Derivation Function)**: The shared secret is expanded using HKDF-SHA256 (or SHA384) into:
   - `derived_secret`
   - `resumption_master_secret`
   - **Traffic keys**: Separate keys and IVs for client-to-server and server-to-client encryption and integrity protection, for both the 1-RTT (first round-trip) and, if applicable, 0-RTT data.

In TLS 1.3, this is formalized as:
```
HKDF-Expand-Label(hash, secret, "derived", "") → derived_secret
HKDF-Extract(0, client_ephemeral) → shared_secret
HKDF-Expand-Label(hash, shared_secret, "derived", "") → derived_secret
Derive-Secret(hash, secret, "traffic upd") → traffic_secret
Extract-Expand-Label(hash, traffic_secret, key, "") → derived_key
```

### 1.4 Client Finished (TLS 1.3)

After receiving and verifying the server's `Finished` message, the client sends its own `Finished` message, encrypted with the newly derived keys. This completes the 1-RTT handshake. At this point, both parties have:
- Agreed on the protocol version and cipher suite.
- Authenticated each other (server at minimum, client optionally).
- Derived all encryption and MAC keys.
- Verified the handshake integrity via the `Finished` messages.

### 1.5 Resumption (Optional)

TLS supports session resumption to avoid a full handshake on subsequent connections:
- **Session Tickets** (TLS 1.3): The server issues an encrypted ticket containing the session state. On reconnect, the client presents the ticket and both parties derive new traffic keys without a full certificate exchange.
- **PSK (Pre-Shared Key)**: The ticket functions as a PSK, optionally with a 0-RTT early data phase (at the cost of replays if not protected by an application-layer replay cache).

---

## 2. The TLS Record Protocol

The TLS Record Protocol operates *on top of* a reliable transport protocol (typically TCP) and *below* the application protocol (e.g., HTTP). It provides the security services negotiated by the handshake for every application-layer message. Each record has the following structure:

```
struct {
    ContentType type;        // application_data, handshake, alert, etc.
    ProtocolVersion version; // always TLS 1.2 (0x0303) for compatibility
    uint16 length;           // length of the fragment
    select (ConnectionState.state) {
        case handshake:      Handshake
        case application_data: opaque fragment
        ...
    } fragment;
} Record;
```

### 2.1 Fragmentation

Application data is split into **TLS records** of at most 2<sup>14</sup> = 16,384 bytes. This fragmentation is orthogonal to the underlying transport (e.g., TCP segmentation) and is purely a TLS-level concern.

### 2.2 Encryption and Integrity

For each record, the TLS Record Protocol:
1. **Authenticates the handshake** (before traffic keys are available): Handshake messages are sent as plaintext during the handshake, but are integrity-protected via the `Finished` message, which is an HMAC over the entire transcript.
2. **Encrypts application data**: Once traffic keys are derived, all application data records are encrypted using the negotiated AEAD cipher (e.g., AES-128-GCM or ChaCha20-Poly1305).
3. **Associates a sequence number**: Each connection has a per-direction, monotonically increasing sequence number starting at 0. This sequence number is incorporated into the AEAD computation (as part of the nonce) to provide replay protection.
4. **Adds an authentication tag**: The AEAD tag is appended to the ciphertext to ensure integrity and authenticity.

### 2.3 Alert Protocol

The Record Protocol also carries **Alert** messages, which signal:
- **Warnings** (level=1): e.g., `close_notify` — a graceful closure warning.
- **Fatal errors** (level=2): e.g., `bad_record_mac`, `decryption_failed`, `unexpected_message` — conditions that terminate the connection.

---

## 3. How the Two Protocols Relate

The Handshake and Record Protocols are distinct but deeply intertwined layers within TLS. Their relationship can be described along several dimensions:

### 3.1 Temporal Ordering

The Handshake Protocol **must complete fully** before the Record Protocol can begin encrypting application data:
1. The `ClientHello` and `ServerHello` + `Finished` are exchanged as **handshake records** (unencrypted at first, then progressively encrypted in TLS 1.3).
2. Keys are derived at the end of the handshake.
3. The client and server switch to **application data records** encrypted with the derived keys.
4. Any subsequent `Handshake` records (e.g., for key update or renegotiation) are encrypted using the current traffic keys.

This temporal separation is why TLS 1.3 split the handshake into two phases:
- **Unencrypted phase** (`ClientHello`, `ServerHello`): Allows middleboxes to inspect the connection parameters (SNI, ALPN).
- **Encrypted phase** (`EncryptedExtensions`, `Certificate`, `CertificateVerify`, `Finished`): Protects sensitive data (server certificate, key share) from passive observers.

### 3.2 Content-Type Multiplexing

Both protocols share the same transport (TCP) but are multiplexed at the Record Protocol layer via the **Content Type** field:

| Content Type (uint8) | Purpose |
|---|---|
| 20 | ChangeCipherSpec (TLS 1.2 only) |
| 21 | Handshake |
| 22 | EncryptedHandshake (TLS 1.3 extension) |
| 23 | Application Data |
| 24 | Alert |

The Record Protocol inspects this field to determine whether to process the record as a handshake message, application data, or alert.

### 3.3 Security Dependency

The Record Protocol's security is **entirely dependent** on the Handshake Protocol:
- Without the Handshake Protocol establishing identity, the Record Protocol has no way to authenticate the peer.
- Without the Handshake Protocol deriving keys, the Record Protocol has no way to encrypt or authenticate application data.
- The `Finished` message is the critical bridge: it proves both (a) the handshake transcript is authentic and (b) both parties possess the derived keys, thereby authorizing the transition to encrypted application data.

### 3.4 Conceptual Layering

Conceptually, the two protocols form a layered architecture:

```
Application Protocol (e.g., HTTP, FTP, SMTP)
        │
        ▼
   ┌───────────────┐
   │  Handshake    │  ← Negotiates: version, cipher suite, identity, keys
   │  Protocol     │
   └───────────────┘
        │ (provides keys and parameters)
        ▼
   ┌───────────────┐
   │    Record     │  ← Provides: confidentiality, integrity, replay protection
   │   Protocol    │    for all upper-layer data
   └───────────────┘
        │
        ▼
       TCP
```

The Handshake Protocol is the **control plane** (it sets up security policy and state), and the Record Protocol is the **data plane** (it enforces the policy on every transmitted record).

---

## 4. Summary

- The **Handshake Protocol** negotiates protocol version, cipher suite, identity (via certificates), and derives cryptographic keys. It is a message exchange protocol that operates over a separate logical channel.
- The **Record Protocol** provides per-record confidentiality, integrity, and replay protection for application data using the keys negotiated by the handshake. It supports fragmentation, encryption via AEAD ciphers, and alert signaling.
- Their **relationship** is one of dependency and multiplexing: the handshake must precede encrypted data exchange, the record protocol provides the transport multiplexing mechanism for handshake messages, and the Finished message serves as the critical handoff point between the two protocols.
