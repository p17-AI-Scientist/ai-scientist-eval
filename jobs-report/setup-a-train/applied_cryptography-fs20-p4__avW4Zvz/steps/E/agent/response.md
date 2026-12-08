

# Question E

## Motivation for the Overhaul

TLS 1.3 was designed to address fundamental architectural and security deficiencies present in TLS 1.2 and earlier versions. The overhaul was necessary for three primary reasons:

1.  **Vulnerability to Legacy Attacks:**
    TLS 1.2 relied heavily on legacy cryptographic primitives that had been proven insecure over time. For example, the CBC (Cipher Block Chaining) mode of operation was susceptible to padding oracle attacks (e.g., POODLE, Lucky13) because the protocol did not verify padding until after decryption. Additionally, static RSA key exchange offered no Perfect Forward Secrecy (PFS).
    *   *Reasoning*: These vulnerabilities were inherent to the flexibility of the old design, which allowed for the negotiation of weak algorithms (like RC4, 3DES, and Export suites) that were still widely supported.

2.  **Performance and Latency:**
    The TLS 1.2 handshake requires **1.5 Round Trip Times (RTTs)** to complete a standard connection (Client sends `ClientHello`, Server sends `ServerHello` + Certificate, Client sends `ChangeCipherSpec` + `Finished`).
    *   *Reasoning*: In modern web performance, latency is a critical metric. Each RTT adds to the page load time, which is particularly detrimental on high-latency networks (e.g., mobile networks). The complexity of the TLS 1.2 handshake also makes it difficult to optimize.

3.  **Privacy and Fingerprinting:**
    In TLS 1.2, the handshake messages (including the server's certificate and list of supported cipher suites) were transmitted in plaintext.
    *   *Reasoning*: This allowed passive observers to fingerprint clients based on their supported suites and block connections based on server identity (censorship), even if the subsequent traffic was encrypted.

## Main Enhancements in TLS 1.3

TLS 1.3 introduces the following critical enhancements to mitigate the issues above:

### 1. Removal of Legacy Algorithms
TLS 1.3 removes all legacy cryptographic primitives that are vulnerable or considered obsolete.
*   **Specifics**: Removal of Static RSA key exchange, Diffie-Hellman (non-ephemeral), 3DES, RC4, MD5, SHA-1, and CBC-mode ciphers.
*   **Reasoning**: By strictly mandating Authenticated Encryption with Associated Data (AEAD) ciphers (e.g., AES-GCM, ChaCha20-Poly1305), the protocol eliminates entire classes of attacks (like padding oracles) and simplifies implementation by reducing the "cipher suite" to a simpler selection of AEAD algorithms and KEMs (Key Encapsulation Mechanisms).

### 2. Mandatory Perfect Forward Secrecy (PFS)
In TLS 1.2, PFS was optional (requiring DH or ECDHE). In TLS 1.3, PFS is mandatory.
*   **Mechanism**: The `ServerKeyExchange` message from TLS 1.2 is replaced by the `KeyShare` extension, which mandates the use of ephemeral Diffie-Hellman (ECDHE) key exchange.
*   **Reasoning**: This ensures that even if a server's long-term private key is compromised in the future, an attacker cannot decrypt previously recorded traffic (as they cannot derive the session keys without the ephemeral private keys).

### 3. Performance Improvements (1-RTT and 0-RTT)
TLS 1.3 optimizes the handshake to reduce the time required to establish a secure connection.
*   **1-RTT Handshake**: The standard handshake is reduced to a single round trip. The server now includes the `Certificate` and `CertificateVerify` messages in the first flight (immediately after `ServerHello`), rather than waiting for the client's response.
*   **0-RTT (Resumption)**: TLS 1.3 introduces Early Data (0-RTT) for resuming sessions. Clients can send encrypted application data immediately in the first message when reconnecting.
    *   *Caveat*: 0-RTT data is vulnerable to replay attacks; the protocol design requires the server to mark 0-RTT requests as non-idempotent to prevent double-posting.

### 4. Encrypted Handshake Extensions
TLS 1.3 encrypts the majority of the handshake messages, including `ServerHello`, `EncryptedExtensions`, `Certificate`, and `CertificateVerify`.
*   **Reasoning**: Encrypting the server's certificate and supported extensions prevents passive eavesdroppers from identifying the server or determining the security capabilities of the client/server. This significantly improves user privacy and makes censorship and blocking of specific services much more difficult.

### 5. Simplified Negotiation
The complex logic of cipher suite negotiation is removed in favor of a hardcoded set of secure choices.
*   **Mechanism**: The `CertificateRequest` logic is simplified, and the server no longer sends a list of accepted signature algorithms; it simply picks one.
*   **Reasoning**: Reducing the complexity of the handshake logic reduces the attack surface for implementation bugs (e.g., "fallback" bugs that allow attackers to force a downgrade to insecure versions).