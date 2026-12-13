# Problem 4, Question C — TLS Cipher Suite Negotiation

## What the Feature Accomplishes

Cipher suite negotiation is the mechanism by which the client and server agree on a **shared set of cryptographic algorithms** to be used for a TLS session. A **cipher suite** is a named collection of algorithms that together provide the essential security services for the connection.

In TLS, each cipher suite defines the behavior of the Record Protocol and the Handshake Protocol by specifying:

| Component | Purpose | Cipher Suite Slot |
|---|---|---|
| Key exchange (Kx) | How the client and server establish a shared secret (e.g., RSA, DHE, ECDHE, PSK) | `KeyExchangeAlgorithm` |
| Authentication (Au) | How the server (and optionally client) prove identity via certificates or pre-shared keys | `Authentication` |
| Bulk encryption (Enc) | The symmetric cipher used to encrypt application data (e.g., AES-128-GCM, AES-256-CBC, ChaCha20) | `CipherSpec` |
| Message authentication (MAC) | Integrity protection of records (e.g., SHA-256 HMAC in TLS 1.2; absent in TLS 1.3 where AEAD covers this) | `MACAlgorithm` |

For example, the cipher suite `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256` (defined in RFC 5289) means:
- **ECDHE** — Ephemeral Elliptic Curve Diffie-Hellman for key exchange
- **RSA** — RSA certificate for server authentication
- **AES_128_GCM** — AES with 128-bit keys in Galois/Counter Mode for bulk encryption
- **SHA256** — SHA-256 for the PRF used in key derivation

### Summary of Cipher Suite Components

```
Cipher Suite = (Key Exchange, Authentication, Bulk Encryption, MAC/PRF)
```

---

## Why Cipher Suite Negotiation Is Important

### 1. Interoperability Across Heterogeneous Systems

TLS must work across a vast ecosystem of clients (web browsers, mobile apps, IoT devices, library implementations) and servers, each with different capabilities, performance constraints, and regulatory requirements. Cipher suite negotiation allows any two endpoints to find a **common subset** of supported algorithms and agree on a working configuration. A mobile IoT device with limited CPU might only support lightweight ciphers (e.g., AES-128-CTR with HMAC-SHA1), while a modern server can offer strong options (e.g., AES-256-GCM with SHA-384). Through negotiation, they find a mutually acceptable cipher.

### 2. Progressive Security Upgrades (Backward Compatibility with Forward Progress)

Newer TLS versions introduce stronger algorithms (e.g., AEAD ciphers in TLS 1.3, ECDHE in TLS 1.2) while deprecating older, weaker ones (e.g., RC4, 3DES, static RSA key exchange). Cipher suite negotiation enables **graceful upgrades**: a client that supports only TLS 1.2 ciphers can still connect to a server offering both TLS 1.2 and TLS 1.3 suites, and the server can guide the selection toward the strongest mutually supported option.

### 3. Security Policy Enforcement

Servers can **disfavor or reject** cipher suites that provide insufficient security, effectively enforcing a security policy across all clients. By listing only strong suites (e.g., requiring ECDHE for forward secrecy, requiring AEAD encryption, requiring SHA-256 or stronger MACs), a server can ensure that even clients with poor defaults cannot negotiate a weak connection. This is a critical defense-in-depth measure.

### 4. Client Preference Ordering

The client's ordering of cipher suites signals its **preference** for certain security properties. For example:
- A client that lists ECDHE-RSA suites before RSA suites signals a preference for forward secrecy.
- A client that lists AEAD suites before CBC suites signals a preference for authenticated encryption.

The server respects this ordering (in most configurations) by choosing the **first** mutually supported suite in the client's list, thereby allowing the client to express its security priorities.

### 5. Support for Different Use Cases

Different applications may require different security properties:
- **Forward secrecy** is essential for applications handling sensitive long-term data (HTTPS, email).
- **Certificateless authentication** (PSK-based suites) is useful for IoT and machine-to-machine communication.
- **Low-latency handshakes** (pre-shared key or session resumption suites) benefit high-frequency trading or gaming.
- **Dual authentication** (client certificates) is needed for API gateways and enterprise access.

Negotiation allows each application to express and enforce its needs.

### 6. Defense Against Downgrade Attacks (with TLS_FALLBACK_SCSV)

Without negotiation, a malicious man-in-the-middle could strip the highest protocol version or strongest cipher from the client's offer and force both parties into a weaker configuration. The **TLS_FALLBACK_SCSV** extension (RFC 7507) mitigates this by including a special "special-cipher" value in the client's list when it has downgraded its version intentionally (e.g., the server refused TLS 1.3, so the client falls back to TLS 1.2). If the server accepts this value and the client's actual intention was a higher version, the server rejects the connection, detecting the downgrade.

---

## How Cipher Suite Negotiation Is Performed in TLS

### TLS 1.2 Mechanism

The negotiation takes place during the Handshake Protocol in two messages:

#### Step 1 — ClientHello (Client → Server)

The client sends its full list of supported cipher suites in the `cipher_suites` field of the ClientHello message. This is a list of 2-byte identifiers, ordered by the client's preference:

```
ClientHello {
    ...
    CipherSuite cipher_suites<2..2^16-2>;   // client's list, in order of preference
    ...
}
```

Typically, the client lists 20–50 cipher suites. Examples:
- `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256` (0xC02F)
- `TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA384` (0xC028)
- `TLS_RSA_WITH_AES_128_CBC_SHA256` (0x009F)

#### Step 2 — ServerHello (Server → Client)

The server examines the client's list and selects **exactly one** cipher suite to use for this session. It responds with that chosen suite in the `cipher_suite` field of the ServerHello message:

```
ServerHello {
    ...
    CipherSuite cipher_suite;    // single selected cipher suite
    ...
}
```

**Selection rule (de facto standard):** The server chooses the **first** cipher suite from the client's list that the server also supports and is willing to use. This means the server respects the client's preference ordering. Some servers may apply additional policy (e.g., a "strong cipher" policy that skips weak suites even if the client prefers them), but the baseline behavior is to follow the client's ordering.

#### Example Exchange

```
ClientHello.cipher_suites = [
    0xC02F,  // ECDHE-RSA-AES128-GCM-SHA256
    0xC014,  // ECDHE-RSA-AES128-SHA
    0x0035,  // ECDHE-RSA-AES128-SHA256
    0x0067,  // ECDHE-RSA-AES256-SHA384
    0x009F,  // RSA-AES128-CBC-SHA256
    0x0033,  // ECDHE-RSA-AES256-GCM-SHA384
]

Server supported suites = {0xC02F, 0x009F, 0x0033}

ServerHello.cipher_suite = 0xC02F  // First match from client's list
```

In this example, the server selects `ECDHE-RSA-AES128-GCM-SHA256` because it is the first suite in the client's preference order that the server supports.

### TLS 1.3 Mechanism

TLS 1.3 significantly simplifies cipher suite negotiation. The cipher suite field in ClientHello/ServerHello now encodes **only the bulk encryption and PRF algorithms**, since TLS 1.3 has standardized the key exchange and authentication mechanisms:

- Key exchange: **Always ephemeral** (ECDHE), with the specific curve negotiated separately in the `key_share` extension of ClientHello.
- Authentication: **Always certificates** (via PKI), with the signature algorithm negotiated in the `signature_algorithms` extension.
- Key derivation: **Always HKDF-SHA256** (or SHA-384 for 384-bit suites).

Therefore, a TLS 1.3 cipher suite name such as `TLS_AES_128_GCM_SHA256` encodes:
- Bulk encryption: AES-128-GCM
- PRF: SHA-256

The TLS 1.3 ClientHello includes:

```
ClientHello {
    ...
    CipherSuite cipher_suites<2..2^16-2>;   // e.g., [TLS_AES_256_GCM_SHA384,
                                             //          TLS_AES_128_GCM_SHA256,
                                             //          TLS_CHACHA20_POLY1305_SHA256]
    ...
    supported_groups<1..2^16-1>;            // ECDHE curves (key exchange)
    signature_algorithms<2..2^16-1>;         // signature algorithms (auth)
    key_share<3..2^16-1>;                    // actual key exchange parameters
}
```

The ServerHello responds with:

```
ServerHello {
    ...
    CipherSuite cipher_suite;    // single selected cipher suite
    ...
}
```

**Selection rule in TLS 1.3:** Same as TLS 1.2 — the server picks the first cipher suite from the client's list that it supports. However, because TLS 1.3 suites are more homogeneous (all AEAD, all ECDHE), the practical differences between suites are narrower.

### Post-Negotiation: Key Derivation Based on the Selected Suite

Once the cipher suite is selected, both parties derive session keys using algorithms from that suite:

- **TLS 1.2:** The `PRF` (Pseudo-Random Function) from the cipher suite — e.g., SHA-256 — is used to expand the pre-master secret into master secret and then into per-key and per-IV material.
- **TLS 1.3:** The `SHA` component of the cipher suite name determines the HKDF hash function (SHA-256 or SHA-384).

---

## Summary

| Aspect | Description |
|---|---|
| **What** | Agreement on a shared set of cryptographic algorithms (Kx, Au, Enc, MAC/PRF) |
| **Why interoperable** | Different clients/servers support different algorithms; negotiation finds a common subset |
| **Why important for security** | Enables enforcement of strong ciphers, client preference signaling, graceful upgrades, and forward progress |
| **Mechanism (TLS 1.2)** | Client lists suites (ordered by preference) in ClientHello; server selects the first matching suite in ServerHello |
| **Mechanism (TLS 1.3)** | Same mechanism, but suites encode only encryption and PRF; Kx and Au are negotiated via extensions (key_share, signature_algorithms) |
| **Downgrade protection** | TLS_FALLBACK_SCSV prevents active MitM from stripping suites/versions to force a weaker configuration |

Cipher suite negotiation is thus the cornerstone of TLS's ability to provide secure, interoperable, and future-proof communication across the heterogeneous landscape of the modern internet.
