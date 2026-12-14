To achieve perfect forward secrecy (PFS) in TLS connections, the principle involves using ephemeral key exchange mechanisms. This ensures that the session keys derived during the key exchange are not compromised even if the long-term private keys of the parties involved are compromised at a later time. Here is a detailed explanation:

1. **Ephemeral Key Exchange**: PFS is typically achieved using ephemeral key exchange algorithms such as **Ephemeral Diffie-Hellman (DHE)** or **Ephemeral Elliptic Curve Diffie-Hellman (ECDHE)**. These algorithms generate temporary key pairs for each session, which are used to derive the session keys.

2. **Session Key Derivation**: The session keys are derived from the ephemeral keys exchanged during the handshake. Since these keys are ephemeral, they are discarded after the session ends and cannot be used to decrypt past sessions.

3. **Independence from Long-Term Keys**: The use of ephemeral keys ensures that the compromise of a party's long-term private key does not compromise the session keys of past sessions. This is because the session keys are derived from ephemeral keys that are not stored long-term.

4. **Forward Secrecy**: By ensuring that each session uses unique ephemeral keys, PFS provides forward secrecy. Even if an adversary records the encrypted traffic and later obtains the long-term private key of one of the parties, they cannot decrypt the recorded sessions because the session keys were ephemeral and are no longer available.

In summary, perfect forward secrecy in TLS is achieved by using ephemeral key exchange mechanisms to ensure that session keys are unique and not derivable from long-term keys, thus protecting past sessions even if long-term keys are compromised.