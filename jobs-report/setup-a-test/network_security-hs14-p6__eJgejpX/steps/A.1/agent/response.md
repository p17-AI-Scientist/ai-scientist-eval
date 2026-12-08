

Perfect Forward Secrecy (PFS) is achieved in TLS by using **ephemeral key exchange** mechanisms, specifically Ephemeral Diffie-Hellman (DHE) or Ephemeral Elliptic Curve Diffie-Hellman (ECDHE), instead of static key transport (such as RSA).

During the TLS handshake, both the client and the server generate a new, temporary key pair for each individual session. The ephemeral private keys are used to compute a shared secret via the Diffie-Hellman mathematical protocol and are strictly discarded immediately after the handshake completes. The server's long-term private key is used solely to sign the key exchange parameters (providing authentication), not to encrypt the key exchange material itself.

Because the session-specific private keys are generated on the fly, are unique to each connection, and are never persisted to storage, compromising the server's long-term private key at a later date does not enable an attacker to retroactively compute the ephemeral private keys or derive the session keys used in past recorded sessions. This guarantees that historical traffic remains confidential even if long-term credentials are eventually exposed.