# Question C — Cipher Suite Negotiation in TLS

## What the feature accomplishes

Cipher suite negotiation allows the client and server to agree on a **mutually supported set of cryptographic algorithms and parameters** for the connection. In TLS 1.2 and earlier, a cipher suite names a combination such as:

- key-exchange algorithm, e.g. ECDHE, DHE, RSA key transport;
- authentication algorithm, e.g. RSA, ECDSA;
- bulk encryption algorithm, e.g. AES-GCM, AES-CBC, ChaCha20-Poly1305;
- MAC algorithm or AEAD mode;
- PRF/hash function.

In TLS 1.3 the cipher suite is narrower: it specifies only the **AEAD algorithm** and the **HKDF hash** used for key derivation. Key-exchange groups and signature algorithms are negotiated separately via extensions such as `supported_groups`, `key_share`, and `signature_algorithms`.

Negotiation thus determines the exact cryptographic protection used for the connection, rather than forcing all implementations to support one fixed algorithm set.

## Why it is important

Cipher suite negotiation is important for several reasons:

1. **Interoperability.** Different clients and servers are implemented at different times and support different algorithm sets. Negotiation lets them find a common suite without requiring every peer to implement every algorithm.

2. **Cryptographic agility.** Algorithms become weak or deprecated over time, e.g. RC4, SHA-1, RSA key transport, CBC-mode issues. Negotiation allows new algorithms to be deployed and old ones phased out without changing the protocol itself.

3. **Security policy and performance.** Servers can prefer stronger or faster suites depending on policy and hardware. Clients can refuse suites they consider unacceptable. This supports compliance and risk management.

4. **Avoiding insecure defaults.** A well-designed negotiation lets the server choose from the client’s offered list according to its own preference, so it need not accept a weak suite merely because the client listed it.

## Mechanism in TLS

The negotiation is performed during the handshake:

- The **client sends a `ClientHello`** containing a list of cipher suites it supports, in its order of preference (the server is not obliged to follow that order). In TLS 1.3 the `ClientHello` also carries `supported_versions`, `supported_groups`, `key_share`, and `signature_algorithms`.

- The **server selects one suite** from the client’s list according to its own policy and preference and indicates the selection in the **`ServerHello`**. In TLS 1.2 this is the `cipher_suite` field. In TLS 1.3 the `cipher_suite` field selects the AEAD/HKDF pair, while the key-exchange group is selected by the server’s `key_share` or `HelloRetryRequest`.

- If the server cannot or will not support any offered suite, it terminates the handshake with an alert such as `handshake_failure`. The client can also abort if the server’s selection is unacceptable.

- The negotiation is protected against tampering by the handshake transcript: the `Finished` messages authenticate the full handshake transcript, so an active attacker cannot silently alter the offered or selected suite without causing the handshake to fail.

Thus cipher suite negotiation provides a flexible, policy-driven, and integrity-protected way for TLS peers to agree on the cryptographic algorithms used for the connection.
