# Question E — Why TLS 1.3 Was Needed and Its Main Enhancements

## Why the overhaul was needed

TLS 1.2 and earlier versions had accumulated a large number of optional and legacy features: static RSA key transport, CBC-mode ciphers, RC4, EXPORT cipher suites, compression, renegotiation, custom Diffie–Hellman groups, and many cipher-suite combinations. This flexibility aided interoperability but created a large attack surface. Weak or dangerous options could be negotiated, and implementation complexity repeatedly led to attacks.

Important examples motivating the redesign include:

- **BEAST** and related CBC-IV issues, and **Lucky13** padding-oracle attacks against CBC-mode MAC-then-encrypt constructions.
- **POODLE** against CBC padding in SSL 3.0 and legacy TLS.
- **CRIME** against TLS compression.
- **FREAK** and **Logjam** against EXPORT-grade RSA and Diffie–Hellman parameters.
- **RC4** statistical biases.
- **Sweet32** against 64-bit block ciphers such as 3DES.
- Renegotiation and triple-handshake attacks.
- Lack of forward secrecy with static RSA key transport.
- Cleartext handshake metadata, including certificates, in earlier versions.

Patching each issue individually left many insecure configurations possible. TLS 1.3 therefore took a “clean slate” approach: instead of adding more options, it removed entire classes of dangerous features and made secure choices mandatory.

## Main enhancements of TLS 1.3

### 1. Only modern AEAD ciphers

TLS 1.3 supports only **AEAD** algorithms, such as AES-GCM, ChaCha20-Poly1305, and AES-CCM. It removes CBC-mode ciphers, RC4, 3DES, static RSA key transport, and EXPORT cipher suites. This eliminates padding-oracle and MAC-then-encrypt weaknesses by construction. The record layer uses AEAD with implicit nonces derived from sequence numbers, providing confidentiality, integrity, and replay/reordering protection.

### 2. Mandatory forward secrecy in normal handshakes

TLS 1.3 uses ephemeral **(EC)DHE** key exchange in ordinary full handshakes, so compromise of long-term signing keys does not reveal past session keys. Pure PSK resumption can lack forward secrecy, but the recommended and normal configuration combines PSK with (EC)DHE. Earlier TLS versions allowed static RSA key transport without forward secrecy.

### 3. Encrypted handshake

After the plaintext `ClientHello` and `ServerHello`, the rest of the handshake is encrypted, including `EncryptedExtensions`, `Certificate`, `CertificateVerify`, and `Finished`. This improves privacy by hiding certificates and most handshake metadata from passive observers. The `ClientHello` remains largely plaintext unless privacy extensions such as Encrypted Client Hello are used.

### 4. Simplified and safer cipher-suite negotiation

In TLS 1.3, a cipher suite specifies only the **AEAD algorithm and HKDF hash**, e.g. `TLS_AES_128_GCM_SHA256`. Key-exchange groups, signature algorithms, and PSK modes are negotiated separately via extensions. This reduces the combinatorial explosion of suites and avoids suites that combine good and bad primitives. The server selects from the client’s offered options, and the transcript is authenticated by `Finished`, preventing silent tampering.

### 5. Better downgrade protection

TLS 1.3 clients advertise `supported_versions`. If a TLS 1.3-capable server negotiates TLS 1.2 or lower, it sets a **downgrade sentinel** in the last bytes of `ServerHello.random`; the client checks this and aborts if it indicates an illegitimate downgrade. The `Finished` MACs also cover the handshake transcript, so an active attacker cannot alter the negotiated version or suite without detection.

### 6. Faster handshake and resumption

A full TLS 1.3 handshake takes **1-RTT**, compared with 2-RTT for TLS 1.2 in many configurations. Session resumption uses PSK tickets and can support **0-RTT** early data. 0-RTT has known replay risks and is therefore only suitable for replay-safe application data; it is not a replacement for the full handshake’s security guarantees.

### 7. Improved key schedule

TLS 1.3 uses **HKDF** with a structured key schedule that derives separate secrets for early data, handshake traffic, master secret, application traffic, resumption, and exporters. This provides strong key separation and avoids reusing the same key material for different purposes. It replaces the older TLS PRF and ad hoc key derivations.

### 8. Removal of dangerous legacy features

TLS 1.3 removes:

- renegotiation,
- TLS-level compression,
- static RSA and static DH key exchange,
- CBC-mode and stream ciphers such as RC4,
- EXPORT suites,
- custom/arbitrary Diffie–Hellman groups (only named groups are used),
- separate MAC algorithms in cipher suites.

It also simplifies `ChangeCipherSpec`, which remains only for middlebox compatibility and is not part of the actual TLS 1.3 state machine. Alerts are encrypted after the handshake keys are established.

### 9. Additional protocol improvements

TLS 1.3 supports post-handshake authentication and `KeyUpdate`, allowing keys to be refreshed without a new handshake. Signature algorithms are negotiated explicitly, and certificate-based authentication is bound to the handshake transcript via `CertificateVerify`.

Overall, TLS 1.3 replaces a flexible but fragile collection of legacy options with a smaller, cleaner, and more uniformly secure protocol. Its main gains are mandatory modern AEAD encryption, forward secrecy by default, encrypted handshake metadata, reduced latency, a stronger key schedule, and the elimination of major classes of historical attacks.
