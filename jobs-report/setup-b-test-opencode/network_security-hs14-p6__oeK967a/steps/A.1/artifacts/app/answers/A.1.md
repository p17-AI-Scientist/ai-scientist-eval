To achieve perfect forward secrecy (PFS) in TLS connections, the principle involves using ephemeral key exchange mechanisms. Here's a brief explanation:

1. **Ephemeral Key Exchange**: PFS is achieved by using ephemeral keys for the key exchange process. In this method, a new key pair is generated for each session. This ensures that even if a long-term private key is compromised at a later time, it cannot be used to decrypt past sessions.

2. **Diffie-Hellman Key Exchange**: One common method to achieve PFS is by using the Diffie-Hellman (DH) key exchange protocol. In TLS, this can be done using either:
   - **Ephemeral Diffie-Hellman (DHE)**: The server has a static DH key pair, but during the handshake, it generates a new ephemeral DH key pair for each session.
   - **Ephemeral Elliptic Curve Diffie-Hellman (ECDHE)**: Similar to DHE, but uses elliptic curve cryptography for better performance and smaller key sizes.

3. **Session-Specific Keys**: The ephemeral keys are used to derive a session-specific master secret, which is then used to generate the session keys for encryption and decryption. Since these keys are unique to each session, compromising one session does not compromise others.

4. **No Long-Term Key Compromise**: Because the ephemeral keys are generated for each session and not stored, even if an attacker gains access to the ephemeral private key used in a session, they cannot use it to decrypt other sessions or future sessions.

By using ephemeral key exchange mechanisms like DHE or ECDHE, TLS ensures that the compromise of long-term keys does not jeopardize the confidentiality of past communications, thus achieving perfect forward secrecy.