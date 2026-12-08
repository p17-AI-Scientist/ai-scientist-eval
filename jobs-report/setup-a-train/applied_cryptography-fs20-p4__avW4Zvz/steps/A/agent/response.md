

# Question A

The main security goals of the Transport Layer Security (TLS) protocol are:

1. **Confidentiality (Privacy)**: 
   Ensures that an eavesdropper cannot learn the contents of messages exchanged between the client and the server. 
   *Reasoning*: During the handshake phase, TLS securely negotiates a shared symmetric session key. All subsequent application data is encrypted using a symmetric cipher (e.g., AES-GCM or ChaCha20-Poly1305). Under standard cryptographic assumptions, the ciphertext remains computationally indistinguishable from random noise to any party without the session key.

2. **Message Integrity (Data Authenticity)**:
   Guarantees that an active adversary cannot alter, delete, or inject data in transit without detection.
   *Reasoning*: TLS cryptographically binds every data record to a verification tag. In TLS 1.2 and earlier, this was achieved using a Keyed-Hash Message Authentication Code (HMAC). Modern TLS versions favor Authenticated Encryption with Associated Data (AEAD) modes, which provably guarantee that any unauthorized modification to the ciphertext, headers, or metadata will cause the integrity check to fail upon processing.

3. **Authentication**:
   Verifies the identities of the communicating parties to prevent man-in-the-middle (MitM) attacks.
   *Reasoning*: TLS relies on Public Key Infrastructure (PKI). The server authenticates itself to the client by transmitting an X.509 digital certificate signed by a trusted Certificate Authority (CA). The client validates the certificate chain, checks expiration/CRLs, and verifies the server's signature against the public key. TLS also supports optional mutual authentication, where the client presents a certificate to prove its identity to the server.

4. **Replay Protection**:
   Prevents an attacker from capturing valid protocol messages or application data records and retransmitting them later to disrupt the session or trigger unintended application behavior.
   *Reasoning*: TLS maintains a strictly monotonically increasing 64-bit sequence number for each record within a given connection. This sequence number is incorporated into the AEAD nonce or the MAC computation. The receiver strictly validates that sequence numbers never repeat and only increment, causing any retransmitted historical message to fail integrity verification or be explicitly discarded.