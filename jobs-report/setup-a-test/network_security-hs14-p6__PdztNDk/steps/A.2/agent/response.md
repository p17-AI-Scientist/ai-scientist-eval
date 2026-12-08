

The primary difference in key exchange mechanism metrics between RSA key transport and DH-based key exchange (specifically ephemeral variants like DHE/ECDHE) centers on **Perfect Forward Secrecy (PFS)** and **Computational Overhead**.

1. **Security Metric: Perfect Forward Secrecy**
   - **RSA:** Lacks PFS. The client generates a pre-master secret, encrypts it with the server's long-term RSA public key, and transmits it. The server decrypts it using its long-term private key. If the server's long-term private key is compromised at any point in the future, an attacker can retroactively derive the pre-master secret and decrypt all previously recorded TLS sessions that used that key.
   - **DH (Ephemeral):** Guarantees PFS. Both parties independently generate fresh, short-lived key pairs for each specific handshake. The shared secret is derived mathematically from the exchanged ephemeral public keys and is never transmitted over the network. After the handshake, the ephemeral private keys are securely erased from volatile memory. Consequently, compromising the server's long-term RSA key (which is used only for signing the DH parameters) does not reveal any historical or future session keys.

2. **Performance Metric: Computational Cost & Latency**
   - **RSA:** Highly efficient for the server side, requiring only a single RSA decryption operation per handshake. It imposes minimal CPU overhead, making it favorable for high-throughput servers under heavy load, though server CPU usage scales linearly with the number of concurrent connections.
   - **DH:** Computationally heavier. Both the client and server must perform resource-intensive mathematical operations—specifically modular exponentiation for DHE or elliptic curve scalar multiplication for ECDHE—to generate ephemeral public keys and compute the shared secret. This increases per-handshake latency and CPU utilization, although modern ECDHE significantly mitigates this overhead compared to classic DHE.

3. **Operational Metric: Key Management & Agility**
   - **RSA:** Cryptographically tied to the long-term certificate. Rotating the key exchange key requires issuing, distributing, and installing a new certificate, creating operational friction.
   - **DH:** Decouples authentication from key exchange. Ephemeral keys are generated algorithmically per session, allowing seamless cryptographic agility and key rotation without administrative intervention, certificate reissuance, or service downtime.

**Conclusion:** RSA optimizes for low computational overhead and handshake speed at the cost of long-term session security. DH-based exchange optimizes for forward secrecy and operational agility at the cost of higher per-connection computational resources.