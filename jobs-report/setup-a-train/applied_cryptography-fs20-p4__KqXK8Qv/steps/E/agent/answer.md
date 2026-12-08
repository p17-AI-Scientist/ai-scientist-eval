# TLS 1.3: Motivation and Main Enhancements

## Why the overhaul was needed

TLS 1.0–1.2 evolved incrementally and retained many legacy options for compatibility. This created both direct cryptographic weaknesses and a large attack surface:

- **Weak or obsolete algorithms were optional but still negotiable.** Earlier TLS allowed RC4, CBC-mode ciphers, static RSA key transport, static Diffie–Hellman, MD5/SHA-1-based constructions, and EXPORT suites. Since security is bounded by the weakest mutually supported configuration, attackers could force or exploit weak choices. Examples include FREAK and Logjam downgrade attacks against export-grade RSA/DH.
- **Fragile record-layer constructions caused recurring attacks.** MAC-then-encrypt with CBC padding led to padding-oracle attacks such as Lucky13 and POODLE; RC4 had statistical biases; compression enabled CRIME.
- **The handshake was complex and had many modes.** Renegotiation, session resumption, client authentication, and optional extensions interacted in complicated ways, making implementation errors likely. Renegotiation itself required patches after attacks.
- **Forward secrecy was not mandatory.** Static RSA key transport meant that compromise of a server’s long-term private key could allow decryption of previously recorded sessions.
- **The handshake was largely plaintext.** Certificates and identities were visible to eavesdroppers, and full handshakes required more round trips.
- **Version and algorithm negotiation was vulnerable to downgrade tampering** unless carefully protected.

TLS 1.3 therefore redesigns the protocol around a small set of modern, strong primitives rather than trying to preserve every legacy option.

## Main enhancements of TLS 1.3

1. **AEAD-only record protection and simplified cipher suites.**  
   TLS 1.3 cipher suites specify only an AEAD algorithm and a hash for the key schedule, e.g. `TLS_AES_128_GCM_SHA256` or `TLS_CHACHA20_POLY1305_SHA256`. CBC modes, RC4, separate MAC-then-encrypt constructions, static RSA, and EXPORT suites are removed. This eliminates padding-oracle and related record-layer attacks and greatly reduces configuration complexity.

2. **Mandatory forward secrecy for non-PSK handshakes.**  
   Static RSA key transport is removed. Non-PSK key establishment uses ephemeral (EC)DHE, so compromise of a long-term signing key does not reveal past session keys. PSK-only modes exist, but PSK can be combined with (EC)DHE to retain forward secrecy; 0-RTT early data is a deliberate exception with weaker properties.

3. **A new HKDF-based key schedule.**  
   TLS 1.3 derives separate secrets for early data, handshake traffic, application traffic, resumption, and exporters using HKDF and the handshake transcript. Keys are separated by direction and purpose, and `KeyUpdate` allows refreshing application traffic keys. This provides cleaner security boundaries than the older PRF-based schedule.

4. **A faster and more private handshake.**  
   A full TLS 1.3 handshake takes one round trip: the client sends a key share in `ClientHello` for a likely group, and the server can complete key establishment in `ServerHello`. Most of the handshake after `ServerHello` is encrypted, including the server certificate and many extensions. Only `ClientHello` and `ServerHello` are normally plaintext. This improves both latency and privacy.

5. **0-RTT resumption, with explicit caveats.**  
   TLS 1.3 supports PSK resumption and optional 0-RTT early data, allowing a client to send application data immediately using a previously established PSK. This reduces latency, but 0-RTT data is replayable and lacks full forward secrecy, so it must be used only for replay-safe operations.

6. **Safer negotiation and downgrade protection.**  
   TLS 1.3 uses an extension to negotiate the version and includes a downgrade sentinel in the server random when a newer client is negotiated down to TLS 1.2 or below. The negotiated parameters are bound to the handshake transcript and authenticated by the `Finished` messages and signatures, preventing undetected modification.

7. **Removal of dangerous legacy features.**  
   Renegotiation and compression are removed. The latter eliminates CRIME-style attacks; the former removes a complex source of state-machine bugs and attacks. `ChangeCipherSpec` is retained only for compatibility and is not part of the TLS 1.3 handshake logic.

8. **Modern authentication and post-handshake messages.**  
   TLS 1.3 uses modern signature schemes such as RSA-PSS, ECDSA, and EdDSA, with signature algorithms negotiated separately from cipher suites. It also supports post-handshake messages such as `NewSessionTicket`, `KeyUpdate`, and optional post-handshake client authentication.

Overall, TLS 1.3 replaces a large, compatibility-driven set of optional legacy mechanisms with a smaller set of mandatory modern ones: AEAD, ephemeral key exchange for forward secrecy, HKDF, an encrypted handshake, and a simpler state machine. The result is a protocol that is easier to implement correctly, resistant to many classes of attacks that plagued earlier TLS versions, and faster in common deployment scenarios. The main remaining caveats are inherent to PKI trust, PSK compromise, and the replay properties of 0-RTT data.
