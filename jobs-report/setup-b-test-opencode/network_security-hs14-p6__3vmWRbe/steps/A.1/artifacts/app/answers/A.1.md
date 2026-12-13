To achieve perfect forward secrecy (PFS) in TLS connections, the principle involves using ephemeral key exchange mechanisms. Here's a brief explanation:

1. **Ephemeral Key Exchange**: PFS is achieved by using ephemeral keys for the key exchange process. In this method, a new key pair is generated for each session. This ensures that even if a long-term private key is compromised at a later time, it cannot be used to decrypt past sessions.

2. **Diffie-Hellman Key Exchange**: One common method to achieve PFS is by using the Diffie-Hellman (DH) key exchange protocol. In TLS, this can be done using either the Ephemeral Diffie-Hellman (DHE) or Elliptic Curve Ephemeral Diffie-Hellman (ECDHE) key exchange mechanisms. These methods generate a temporary key pair for each session, which is used to derive the session key.

3. **Session-Specific Keys**: The session keys derived from the ephemeral key exchange are unique to each session. Even if an attacker manages to obtain the session key for one session, they cannot use it to decrypt any other sessions.

By using ephemeral key exchange mechanisms, TLS ensures that the compromise of a long-term key does not compromise the confidentiality of past sessions, thus achieving perfect forward secrecy.