

# Question B

## TLS Handshake Protocol

The TLS Handshake Protocol is responsible for negotiating the security parameters of a connection and authenticating the parties. Its primary objective is to establish a shared secret key and derive symmetric encryption keys without exposing them to passive eavesdroppers.

1.  **Negotiation**:
    The process begins with the exchange of `ClientHello` and `ServerHello` messages. The client lists its supported cipher suites and protocol versions; the server selects the strongest mutually supported set.
    *   *Reasoning*: This ensures protocol compatibility while adhering to security best practices by maximizing the strength of the agreed-upon cryptographic primitives.

2.  **Authentication**:
    The server authenticates itself to the client by transmitting a digital certificate (X.509). The client validates the certificate chain against trusted root CAs and checks constraints (e.g., validity period, hostname).
    *   *Reasoning*: This prevents Man-in-the-Middle (MitM) attacks by cryptographically binding the server's public key to a verified identity. Optional mutual authentication may also occur if required by the server.

3.  **Key Exchange**:
    The parties execute a key exchange algorithm (e.g., ECDHE). The server sends its public key parameters, and the client computes a `Pre-Master Secret`.
    *   *Reasoning*: Using ephemeral key exchange ensures Perfect Forward Secrecy. Even if the server's long-term private key is compromised later, past session keys cannot be derived because they rely on ephemeral values unique to that session.

4.  **Key Derivation**:
    Both sides independently derive the `Master Secret` and subsequent Traffic Secrets (client/server write keys and IVs) from the exchanged random values and the `Pre-Master Secret`.
    *   *Reasoning*: This deterministic derivation ensures both parties achieve an identical connection state without transmitting the sensitive key material in the clear.

5.  **Verification**:
    The handshake concludes with `Finished` messages, which are encrypted using the newly negotiated keys. These messages contain a Message Authentication Code (MAC) of the entire handshake transcript.
    *   *Reasoning*: This step verifies the integrity of the negotiation process. If an attacker modified any message during the handshake, the MAC verification would fail, causing the connection to terminate.

## TLS Record Protocol

The TLS Record Protocol serves as the fundamental transport layer for all data exchanged within a TLS connection, providing confidentiality and integrity.

1.  **Fragmentation**:
    Higher-layer messages (from the Handshake protocol or an application) are fragmented into chunks of at most $2^{14}$ bytes (16 KB).
    *   *Reasoning*: This accommodates the Maximum Transmission Unit (MTU) limits of the underlying network stack (e.g., IP) and limits the volume of data encrypted with a single nonce to prevent counter reuse.

2.  **Security Transformation**:
    *   **MAC/Encryption**: In TLS 1.2, a MAC is computed over the plaintext, and then the concatenation is encrypted. In modern TLS, Authenticated Encryption with Associated Data (AEAD) is used to provide confidentiality and integrity simultaneously.
    *   **Sequence Number**: A monotonically increasing 64-bit sequence number is prepended to the MAC or used in the AEAD nonce.
    *   *Reasoning*: The encryption provides confidentiality. The MAC/AEAD tag ensures message integrity and authenticity. The sequence number prevents replay attacks by ensuring that duplicate or out-of-order records are detected and discarded.

3.  **Transmission**:
    The processed record is sent to the underlying reliable transport (typically TCP).

4.  **Reception**:
    Upon receipt, the Record Protocol decrypts the record, verifies the MAC/AEAD tag, checks the sequence number, and reassembles the data for delivery to the upper-layer protocol.

## Relationship Between the Protocols

The relationship between the Handshake and Record protocols is hierarchical and sequential:

1.  **Encapsulation**:
    The Handshake Protocol is an application protocol that runs over the Record Protocol. During the initial phase of a connection, the `ClientHello`, `ServerHello`, and `Finished` messages are encapsulated within TLS Record layers.
    *   *Reasoning*: The Record Protocol provides the necessary transport mechanism for the Handshake messages. The initial Handshake records are sent in the clear (unencrypted) to establish the security parameters that the Record Protocol will use subsequently.

2.  **State Dependency**:
    The Handshake Protocol creates the "Connection State" (session keys, cipher suite, sequence numbers) that the Record Protocol relies on.
    *   *Reasoning*: The Record Protocol cannot securely process application data until the Handshake has completed successfully and keys are available. The Handshake bootstraps the secure channel.

3.  **Operational Continuity**:
    Once the connection is established (after the exchange of `Finished` messages), the Handshake protocol becomes dormant. The Record Protocol assumes sole responsibility for encrypting, authenticating, and transporting all subsequent application data using the parameters negotiated by the Handshake.