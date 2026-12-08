

The primary differences in metrics between RSA and DH-based key exchanges in TLS are:

1. **Computational Complexity**: RSA key exchange places the asymmetric cryptographic burden solely on the server, which performs a single decryption operation to recover the pre-master secret. In contrast, DH-based exchange (DHE/ECDHE) requires *both* the client and the server to perform computationally intensive key agreement operations (modular exponentiation or elliptic curve scalar multiplication) to independently derive the shared secret. Consequently, DH has a higher per-session CPU overhead.

2. **Forward Secrecy**: As a critical security metric, RSA key exchange inherently lacks Perfect Forward Secrecy (PFS). If the server's long-term private key is compromised, all past session keys can be retroactively derived from recorded handshakes. DH-based exchange (with ephemeral keys) guarantees PFS, mathematically isolating each session's cryptographic state and ensuring that long-term key compromise does not jeopardize historical communications.

3. **Bandwidth and Key Size**: RSA relies on fixed, relatively large key sizes (typically $2048$ bits) to maintain security against factoring attacks. DH, particularly when using Elliptic Curves (ECDH), achieves equivalent security with significantly smaller key sizes (e.g., $256$–$384$ bits). This results in lower network bandwidth consumption during the handshake and reduced storage requirements for exchanging public keys.