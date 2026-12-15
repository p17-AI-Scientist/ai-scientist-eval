

Perfect Forward Secrecy (PFS) ensures that the compromise of a server's long-term private key does not allow an attacker to decrypt past TLS session traffic. The principle to achieve PFS is to use **ephemeral (temporary) key pairs** for the key exchange in every session, guaranteeing that session keys are not derived from the server's long-term private key.

In practice, this is achieved by replacing static key exchange methods (like static RSA) with **Ephemeral Diffie-Hellman (DHE)** or **Ephemeral Elliptic Curve Diffie-Hellman (ECDHE)**. The mechanism operates as follows:

1. **Ephemeral Key Generation:** During the TLS handshake, both the client and server generate a fresh, temporary public/private key pair specifically for that session.
2. **Key Agreement:** The parties exchange these ephemeral public keys to mathematically compute a shared secret, which is subsequently used to derive the symmetric session keys for encrypting the channel traffic.
3. **Authentication via Signature:** The server uses its long-term private key solely to digitally sign its ephemeral public key (and the handshake messages). This proves the server's identity and binds it to the temporary keys, but the long-term key is not used to directly encrypt the session keys.
4. **Key Destruction:** Immediately after the session ends, both parties securely discard their ephemeral private keys.

Because the session keys are derived from the short-lived ephemeral keys, compromising the server's long-term private key in the future cannot help an attacker retroactively compute past session keys or decrypt previously recorded TLS communications.