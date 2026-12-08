# Question B: TLS Handshake and TLS Record Protocols

TLS is organized into two main subprotocols: the **Handshake Protocol** and the **Record Protocol**. At a high level, the handshake establishes the security parameters and keys for a connection, while the record protocol uses those parameters and keys to protect the actual transmitted data.

## TLS Handshake Protocol

The TLS Handshake Protocol performs the following high-level operations:

1. **Algorithm and version negotiation**  
   The client and server exchange hello messages to agree on a TLS version and a cipher suite. In TLS 1.3 the client sends a `ClientHello` containing supported versions, cipher suites, key-share values, and other extensions; the server replies with a `ServerHello` selecting parameters and contributing its own key share.

2. **Key exchange**  
   The parties perform an authenticated key exchange, typically ephemeral Diffie–Hellman in modern TLS. This establishes a shared secret from which the handshake traffic keys and later application traffic keys are derived. In TLS 1.3 the key schedule derives multiple traffic secrets, providing forward secrecy when ephemeral key exchange is used.

3. **Peer authentication**  
   The server generally authenticates itself using a certificate and a signature over the handshake transcript. The client verifies the certificate chain and the signature. Client authentication is optional and, when used, similarly involves a certificate and a signature by the client.

4. **Handshake transcript authentication and key confirmation**  
   Both parties compute a transcript hash of the handshake messages. The `Finished` messages contain a MAC over this transcript using the negotiated keys. Successful verification of `Finished` confirms that both parties derived the same keys and that the handshake messages were not altered by an active attacker.

Thus, the handshake provides authentication, establishes fresh session keys, negotiates parameters, and protects against tampering and downgrade attempts.

## TLS Record Protocol

The TLS Record Protocol is responsible for carrying and protecting data after the handshake has established the necessary state. Its high-level operations are:

1. **Framing and fragmentation**  
   Application data and handshake messages are divided into records. Each record has a content type, version information, length, and payload.

2. **Protection**  
   Once traffic keys are active, records are protected using the negotiated cipher suite. In modern TLS this is typically an AEAD algorithm such as AES-GCM or ChaCha20-Poly1305, which provides both confidentiality and integrity. In older TLS versions, confidentiality and integrity could be provided by separate encryption and MAC algorithms. Record sequence numbers are included in the protected data or associated data so that reordering, replay, or deletion of records is detected.

3. **Transmission and decryption**  
   The protected record is sent over the underlying transport, usually TCP. The receiver checks integrity and decrypts the record. If authentication fails, the record is rejected.

The record protocol therefore provides a confidential and integrity-protected channel for data once the appropriate keys are installed.

## Relationship Between the Two Protocols

The two protocols are layered and mutually dependent:

- **Handshake messages are carried inside TLS records.** The handshake protocol is not a separate transport; its messages are sent as record payloads with the handshake content type. Early handshake messages may be sent in plaintext records, while later handshake messages are protected by records once handshake traffic keys are available.

- **The handshake bootstraps the record protocol.** The handshake negotiates the protocol version and cipher suite and derives the traffic keys. The record protocol cannot protect application data until the handshake has established this state.

- **The record protocol protects the handshake and application data.** After keys are available, the record layer provides integrity and confidentiality for handshake messages and then for application data. This protects the `Finished` messages and, in TLS 1.3, most of the handshake after `ServerHello`.

- **Authentication binds the keys to the peers.** The handshake authenticates the key exchange and transcript, so the keys used by the record protocol are associated with the intended peer. Successful `Finished` verification confirms that both sides share the same record-layer keys.

In summary, the TLS Handshake Protocol establishes and authenticates the cryptographic context, while the TLS Record Protocol uses that context to securely carry handshake and application data. The handshake runs over the record layer, and the record layer’s security depends on keys and parameters established by the handshake.
