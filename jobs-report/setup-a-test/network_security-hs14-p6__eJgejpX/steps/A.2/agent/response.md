

The main difference in key exchange mechanism metrics between RSA and DH lies in computational distribution, communication overhead, and key size requirements:

- **Computational Cost Distribution:** RSA key exchange is asymmetric in computational load. The client performs a single, fast public-key modular exponentiation to encrypt the premaster secret, placing negligible CPU burden on the client. The server, however, must perform a costly private-key decryption operation, which creates a computational bottleneck under high concurrency. DH key exchange requires both the client and server to perform computationally intensive modular exponentiations to generate ephemeral keys and compute the shared secret, resulting in higher but more evenly distributed CPU usage.

- **Communication Overhead:** RSA is a unidirectional key transport mechanism. The client sends only one ciphertext message to the server, minimizing handshake bytes and round-trip latency. DH requires bidirectional exchange of ephemeral public parameters (client public key + server public key), increasing the number of handshake messages and the total bytes transmitted.

- **Key Size & Security Efficiency Metrics:** For equivalent security margins, RSA typically requires larger key sizes (e.g., 2048–4096 bits) compared to DH parameters, leading to larger serialized key sizes, greater memory footprint, and slower cryptographic operations. DH achieves comparable security with smaller keys and more predictable computation times, though at the cost of the aforementioned bidirectional handshake traffic and symmetric computational expense.

These metric differences dictate trade-offs in TLS implementations: RSA favors minimal client overhead and low bandwidth consumption, while DH favors balanced server-side computation and smaller key storage, alongside inherent perfect forward secrecy.