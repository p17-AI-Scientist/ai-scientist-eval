

### TLS Record Protocol Operations

The TLS Record Protocol is responsible for encapsulating, protecting, and transmitting data across the network. At a high level, it performs four sequential operations on data passed from higher-layer protocols (such as HTTP):

1. **Fragmentation:** The Record Protocol splits incoming application data into manageable blocks of at most 16 KB each to fit within the underlying transport layer's maximum segment size.
2. **Compression (Optional/Deprecated):** Historically, a compression algorithm could be applied to reduce bandwidth. This feature was permanently removed in TLS 1.3 due to vulnerabilities like CRIME and BREACH.
3. **Integrity Protection and Encryption:** Each fragment is integrity-protected using either a MAC (Message Authentication Code) computed over the plaintext and a shared secret, or directly encrypted using an AEAD (Authenticated Encryption with Associated Data) construction. The payload is then encrypted with symmetric keys and IVs/nonce strategies derived from the handshake.
4. **Transmission:** The resulting ciphertext, along with a type field and length, is packaged into a Record Protocol PDU (Protocol Data Unit) and handed to the underlying transport layer (typically TCP) for delivery.

### TLS Handshake Protocol Operations

The TLS Handshake Protocol is responsible for authenticating the peers, negotiating cryptographic parameters, and establishing shared secrets. Its high-level operations proceed as follows:

1. **Hello Exchange:** The client initiates with a `ClientHello`, specifying supported protocol versions, a list of preferred cipher suites, and a cryptographically secure random value. The server responds with a `ServerHello`, selecting the protocol version and cipher suite, providing its own random value, and indicating whether it supports session resumption.
2. **Authentication and Key Exchange:** The server typically transmits its `Certificate` (and optionally a `CertificateRequest` for mutual authentication), followed by key exchange parameters (e.g., Diffie-Hellman parameters or ephemeral public keys). The client verifies the server's certificate chain and responds with its own key exchange data (and certificate, if required). Both parties independently compute a shared secret using their private ephemeral keys and the peer's public data.
3. **Key Derivation:** Using the shared secret and the two random values exchanged during the Hello phase, both sides deterministically derive a master secret (in TLS 1.2) or directly compute traffic encryption keys and handshake keys (in TLS 1.3).
4. **Finished and Transition to Secure State:** Both parties exchange a `Finished` message, which contains a cryptographic hash/MAC of all preceding handshake messages. This step provides immediate verification that the handshake has not been tampered with. Upon successful verification, both sides signal a `ChangeCipherSpec` (TLS 1.2) or implicitly transition (TLS 1.3) to switch the Record Protocol to the newly negotiated encryption parameters, marking the connection as secured.

### Relationship Between the Handshake and Record Protocols

The two protocols are architecturally layered and functionally interdependent:

1. **Encapsulation:** The Handshake Protocol is itself carried by the Record Protocol. Handshake messages are treated as application-like data by the Record layer: they are fragmented, encrypted, and authenticated using the Record Protocol's mechanisms before transmission. Even the initial handshake messages that establish encryption are sent as cleartext records until the protocol state machine explicitly switches the Record layer to secure mode.
2. **Operational Dependency:** The Handshake Protocol must complete successfully before the Record Protocol can begin protecting actual application data. The handshake establishes the cryptographic context (selected cipher suite, symmetric keys, IV/nonce rules), which the Record Protocol consumes to provide confidentiality, integrity, and replay protection for all subsequent data flows.
3. **State Synchronization:** Both protocols maintain synchronized sequence numbers and state machines. The Record Protocol's counters are derived from keys generated during the handshake, ensuring that handshake completion directly gates the Record Protocol's ability to encrypt/decrypt traffic. In modern TLS (1.3), this relationship is tightly optimized: the handshake is structured to minimize round-trips, and key derivation is explicitly tied to handshake message boundaries, allowing the Record Protocol to transition to protected data transmission immediately after the `Finished` exchange.