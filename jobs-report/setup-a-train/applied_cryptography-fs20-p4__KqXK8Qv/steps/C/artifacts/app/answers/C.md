# Cipher Suite Negotiation in TLS

## What it accomplishes

Cipher suite negotiation lets the client and server agree on a common set of cryptographic algorithms and parameters for protecting the connection. In TLS 1.2 and earlier, a cipher suite specifies a bundle of algorithms:

- key-exchange method, e.g. ECDHE or RSA key transport;
- authentication algorithm, e.g. RSA or ECDSA signatures;
- bulk encryption algorithm and mode, e.g. AES-GCM or ChaCha20-Poly1305;
- MAC algorithm, if not provided by an AEAD mode;
- pseudorandom function / key-derivation hash.

In TLS 1.3, the cipher suite is narrower: it specifies only the AEAD algorithm and the HKDF hash, e.g. `TLS_AES_128_GCM_SHA256`. The key-exchange group and signature scheme are negotiated separately through extensions such as `supported_groups`, `key_share`, and `signature_algorithms`.

Thus cipher suite negotiation determines the cryptographic mechanisms used by the record layer and, in older TLS versions, also the handshake’s key-exchange and authentication mechanisms.

## Why it is important

1. **Interoperability.** Clients and servers are implemented independently and may support different algorithms. Negotiation allows two parties with overlapping but non-identical capabilities to communicate securely.

2. **Algorithm agility.** Cryptographic algorithms age and are broken or weakened over time. Negotiation allows deployments to add new algorithms and retire old ones without redesigning the protocol.

3. **Security policy.** Each endpoint can disable weak or unwanted algorithms. A server can refuse to use a cipher suite it considers unacceptable, and a client can avoid servers that only offer weak suites.

4. **Performance and platform constraints.** Different devices may have hardware acceleration for AES-GCM or may prefer ChaCha20-Poly1305. Negotiation permits selection of an algorithm that is both secure and efficient for the endpoints.

5. **Downgrade resistance.** Because the negotiation is included in the authenticated handshake transcript, an active attacker cannot silently modify the offered or selected suite without detection by the `Finished` check and, where applicable, the server signature.

## Mechanism in TLS

1. **Client offer.** The client sends a `ClientHello` containing a list of cipher suites it supports, typically in preference order. In TLS 1.2 this list contains full algorithm bundles. In TLS 1.3 it contains AEAD/hash pairs, while key-exchange groups and signature algorithms are sent in separate extensions.

2. **Server selection.** The server examines the client’s list and selects one suite that it supports and that satisfies its own policy. The server sends the selection in `ServerHello`. The selected suite must be one that the client offered; otherwise the client rejects the handshake.

3. **Failure case.** If there is no mutually acceptable cipher suite, the server terminates the handshake with an alert such as `handshake_failure` (or the TLS 1.3 equivalent).

4. **Negotiation binding.** The `ClientHello` and `ServerHello`, including the selected cipher suite, are part of the handshake transcript. The `Finished` messages authenticate this transcript using the derived keys, and in most TLS modes the server also signs the handshake transcript. Therefore, an active man-in-the-middle cannot alter the negotiated suite without causing verification to fail.

5. **Version downgrade protection.** TLS 1.3 additionally uses a downgrade sentinel in the server random when negotiating an older version, helping a TLS 1.3-capable client detect an active downgrade attack. The general principle is the same: negotiation is protected by authenticating the full handshake transcript.

In summary, cipher suite negotiation provides a flexible, policy-controlled way for independently implemented endpoints to agree on mutually supported cryptographic algorithms. It is essential for interoperability and algorithm agility, and it is secured against tampering by binding the negotiated parameters to the authenticated handshake transcript.
