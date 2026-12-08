

# High-Level Operations of the TLS Handshake and Record Protocols

The Transport Layer Security (TLS) protocol is composed of a layered architecture, primarily consisting of the **Handshake Protocol** and the **Record Protocol**. Their respective operations and interrelation are described below.

## 1. TLS Handshake Protocol
The Handshake Protocol functions as the **control plane** of the connection. Its primary purpose is to authenticate the communicating parties and establish a secure cryptographic state (session context) without the need for pre-shared keys.

**Key Operations:**
*   **Negotiation:** The handshake begins with a `ClientHello` containing a list of supported protocol versions and cipher suites, followed by a `ServerHello` where the server selects the protocol version and cipher suite. This ensures both parties agree on a secure subset of algorithms (encryption, MAC, key exchange).
*   **Authentication and Key Exchange:** The server (and optionally the client) presents X.509 certificates signed by a trusted Certificate Authority (CA) to prove identity. Simultaneously, a shared secret is established. In modern TLS, **ephemeral Diffie-Hellman (DHE/ECDHE)** is used, where both parties contribute temporary public keys to compute a shared pre-master secret. This achieves **Forward Secrecy**, ensuring that the compromise of long-term private keys does not allow decryption of past traffic.
*   **State Transition:** Both parties derive the Master Secret and subsequently traffic secrets (symmetric keys and IVs) using a Key Derivation Function (KDF). The handshake concludes with `Finished` messages, encrypted with the new keys, which serve as a cryptographic verification that the handshake was not tampered with.

## 2. TLS Record Protocol
The Record Protocol functions as the **data plane**. It is responsible for the secure encapsulation of data for transmission over the transport layer (typically TCP).

**Key Operations:**
*   **Fragmentation:** Application data is broken down into manageable blocks (records), typically limited to 16KB for efficiency and memory management.
*   **Compression and Integrity:** Historically, data was compressed. Modern TLS (1.2+) requires a Message Authentication Code (MAC) or an Authenticated Encryption with Associated Data (AEAD) tag to guarantee integrity.
*   **Encryption:** The record is encrypted using the symmetric session keys negotiated during the handshake.
*   **Encapsulation:** A header is appended containing the content type (e.g., Application Data, Handshake), the TLS version, and the length of the record. The result is transmitted over the network. The receiver performs these steps in reverse order, strictly enforcing sequence numbers to prevent replay attacks.

## 3. Relationship Between Protocols
The relationship between the two protocols is one of **initialization and execution**:

1.  **Configuration:** The Handshake Protocol is responsible for determining the parameters (cipher suites, keys, and algorithms) that the Record Protocol must use. The Record Protocol effectively acts as a state machine that is initialized or updated by the Handshake Protocol.
2.  **Dependency:** Secure data transmission cannot occur until the Handshake Protocol has successfully established the session keys. The Record Protocol relies on the output of the Handshake to function.
3.  **Encapsulation of Control Data:** Paradoxically, the Handshake Protocol uses the Record Protocol to transmit its messages. During the handshake, the `ClientHello` and `ServerHello` messages are encapsulated as records of content type `Handshake`.
4.  **State Switching:** Once the Handshake Protocol completes, it notifies the Record Protocol to switch contexts from the `Handshake` content type to the `Application Data` content type, enabling the secure transport of user data using the established keys.