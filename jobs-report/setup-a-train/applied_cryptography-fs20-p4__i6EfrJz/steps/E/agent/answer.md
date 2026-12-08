# Question E: Why TLS 1.3 Was Needed and Its Main Enhancements

## Why an overhaul was needed

Earlier TLS versions accumulated many optional and legacy features: static RSA key transport, static Diffie–Hellman, export cipher suites, CBC-mode encryption with MAC-then-encrypt constructions, RC4, compression, renegotiation, and numerous algorithm choices. This large and flexible design created a broad attack surface and many subtle interactions. It led to practical attacks and weaknesses such as:

- padding-oracle attacks against CBC/MAC-then-encrypt constructions (e.g. Lucky 13, POODLE),
- weaknesses in RC4 and 64-bit block ciphers,
- downgrade attacks exploiting export-grade RSA/DH parameters (FREAK, Logjam),
- compression side channels (CRIME),
- renegotiation-related attacks,
- lack of forward secrecy with static RSA key transport,
- complexity that made secure implementation and formal analysis difficult.

Incremental patches were possible, but the protocol still had to support dangerous legacy options for compatibility. TLS 1.3 therefore redesigns the protocol around a smaller set of modern, safer primitives and removes insecure or unnecessary features rather than preserving them.

## Main enhancements of TLS 1.3

### 1. Mandatory forward secrecy for full handshakes

TLS 1.3 removes static RSA and static Diffie–Hellman key exchange. In a full handshake, key establishment uses ephemeral (EC)DHE, so compromise of a server’s long-term private key after the session does not reveal past session keys. Resumption uses PSK; when combined with (EC)DHE, it also provides forward secrecy. PSK-only resumption does not provide forward secrecy, but TLS 1.3 supports and recommends PSK-with-DHE modes.

### 2. AEAD-only record protection and a simplified cipher suite model

TLS 1.3 permits only AEAD algorithms for record protection, such as AES-GCM and ChaCha20-Poly1305. It removes CBC mode, RC4, stream ciphers, separate MAC-then-encrypt constructions, export suites, and truncated MACs. A TLS 1.3 cipher suite specifies only the AEAD algorithm and the HKDF hash. Key exchange groups and signature algorithms are negotiated separately. This removes entire classes of padding-oracle and related attacks and simplifies secure configuration.

### 3. A cleaner key schedule based on HKDF

TLS 1.3 uses HKDF to derive multiple independent secrets: early secrets for 0-RTT, handshake traffic secrets, application traffic secrets, exporter secrets, and resumption secrets. Separate keys protect client-to-server and server-to-client traffic and handshake versus application data. The transcript hash is incorporated into the key schedule and into the `Finished` messages, binding authentication and key establishment to the exact handshake. The protocol also supports `KeyUpdate` for deriving fresh traffic keys.

### 4. Faster handshake and optional 0-RTT resumption

A full TLS 1.3 handshake normally takes one round trip, compared with two in TLS 1.2. The client can send a guessed key share in `ClientHello`; if the server selects a different group, a `HelloRetryRequest` causes an extra round trip. Resumption supports optional 0-RTT early data, reducing latency, but 0-RTT has important limitations: early data is replayable and does not have the same forward-secrecy and freshness guarantees as 1-RTT data. Applications must therefore use it only for safe, idempotent requests or otherwise handle replay.

### 5. Encryption of handshake data and improved privacy

After `ServerHello`, most of the TLS 1.3 handshake is encrypted, including the server certificate and certificate-related messages. This protects certificate contents and handshake metadata from passive observers and improves integrity. Some metadata, such as the server name in SNI, may still be visible unless additional mechanisms such as Encrypted Client Hello are used.

### 6. Stronger downgrade protection

TLS 1.3 negotiates versions using the `supported_versions` extension and includes explicit downgrade protections. If a server supporting TLS 1.3 negotiates TLS 1.2 or lower, it places a special sentinel value in the `ServerHello.random`; a TLS 1.3-capable client detects this when it offered TLS 1.3, exposing an attempted downgrade. The transcript-bound `Finished` messages authenticate the negotiated parameters.

### 7. Removal of dangerous legacy features

TLS 1.3 removes or disallows:

- static RSA key transport,
- static Diffie–Hellman,
- export cipher suites,
- CBC-mode and RC4 ciphers,
- compression,
- renegotiation,
- DSA and other obsolete signature algorithms,
- custom or weak Diffie–Hellman parameter negotiation.

Client authentication is still supported, and post-handshake authentication is available, but renegotiation is replaced by cleaner mechanisms such as `CertificateRequest`, `NewSessionTicket`, and `KeyUpdate`.

## Summary

TLS 1.3 was needed because earlier TLS versions carried too much legacy complexity and too many insecure options. Its overhaul removes dangerous features, mandates modern AEAD and ephemeral key exchange for full handshakes, simplifies cipher suite negotiation, uses a robust HKDF-based key schedule, encrypts most of the handshake, provides downgrade protection, and reduces handshake latency. The result is a simpler protocol with a smaller attack surface and stronger default security properties.
