

The primary difference between RSA and Diffie-Hellman (DH) based key exchange mechanisms lies in the method of shared secret establishment and the resulting security property known as Perfect Forward Secrecy (PFS).

1. **Transport vs. Agreement Mechanism**:
   - **RSA** is a **key transport** mechanism. The client generates a random pre-master secret and encrypts it using the server’s long-term public key. The server decrypts it using its long-term private key. The server contributes no randomness to the key generation.
   - **DH** is a **key agreement** mechanism. Both parties generate temporary key pairs, exchange public keys, and independently compute the shared secret. The secret is derived locally on both sides and never transmitted.

2. **Perfect Forward Secrecy (PFS)**:
   - **RSA**: Static RSA key exchange **lacks PFS**. If an adversary captures the handshake and later compromises the server's long-term private key, they can decrypt the pre-master secret and recover the session keys for that recorded session.
   - **DH (Ephemeral/DHE)**: Ephemeral DH **provides PFS**. Because the private keys used to compute the shared secret are generated uniquely for each session and immediately discarded, compromising the long-term private key later reveals nothing about past session keys.

3. **Computational Overhead**:
   - **RSA**: Requires only one asymmetric operation (decryption) on the server side per handshake.
   - **DH**: Requires computationally expensive asymmetric operations (e.g., modular exponentiation) on **both** the client and server sides to generate ephemeral keys and compute the shared secret.