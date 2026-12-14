The user wants me to answer Question B from an Applied Cryptography exam.
The question asks for:
1. High-level description of the TLS Handshake Protocol.
2. High-level description of the TLS Record Protocol.
3. Explanation of how they relate to one another.

I need to write this as a Markdown file at `/app/answers/B.md`.
The content should be rigorous, suitable for a university exam.

Plan:
1.  **TLS Record Protocol**:
    *   Function: Encapsulates higher-level protocols (like Handshake).
    *   Operations: Fragmentation, Compression (historically, now usually null), MAC (historically) or AEAD (modern), Encryption, Sequence numbers.
    *   Structure: Type, Version, Length, Payload.
    *   Goal: Confidentiality, Integrity, Reliability for all TLS messages.

2.  **TLS Handshake Protocol**:
    *   Function: Authentication, Key Exchange, establishing parameters for the Record Protocol.
    *   Operations: ClientHello, ServerHello, Certificate, ServerKeyExchange, ClientKeyExchange, ServerHelloDone (historical), Finished (MAC/Hash of handshake).
    *   Goal: Securely negotiate a symmetric session key and cipher suite.

3.  **Relationship**:
    *   Handshake runs *over* the Record Protocol.
    *   Handshake messages are plaintext fragments encrypted by the Record Protocol.
    *   The output of the Handshake (session parameters) configures the Record Protocol for subsequent application data.
    *   The Handshake verifies the parameters negotiated.

Drafting the content:

**The TLS Record Protocol**
The Record Protocol serves as the foundational layer of TLS, responsible for encapsulating, encrypting, and protecting all higher-level TLS messages. Its primary operations include:
1. **Fragmentation**: Breaking incoming application data or TLS messages into manageable chunks with a maximum length of $2^{14}$ bytes.
2. **Compression**: (Historically applied, though often omitted in modern TLS 1.2/1.3 to mitigate CRIME/BREACH attacks).
3. **Integrity and Encryption**: Applying a MAC (in TLS 1.2) or integrating it via Authenticated Encryption with Associated Data (AEAD in TLS 1.3) to each record. This includes computing a sequence number to prevent replay attacks.
4. **Transmission**: Packaging the ciphertext, MAC/AAD, and record headers (containing content type, version, and length) for transmission over the underlying transport (typically TCP).

**The TLS Handshake Protocol**
The Handshake Protocol is responsible for authenticating the peers and establishing the cryptographic parameters for the secure session. Its high-level operations typically involve:
1. **Negotiation**: The client and server exchange `ClientHello` and `ServerHello` messages to agree on the TLS version, a cipher suite, and extensions.
2. **Key Exchange and Authentication**:
   - The server sends its `Certificate`, proving its identity via a PKI.
   - A key exchange occurs (e.g., ephemeral Diffie-Hellman) to derive a shared pre-master secret.
   - The server (and optionally the client) proves possession of the private key associated with its certificate.
3. **State Transition**: Both parties compute the same master secret and subsequently derive the necessary symmetric keys (client/server write keys) and initialization vectors (IVs).
4. **Verification**: The handshake concludes with `Finished` messages, which contain a Message Authentication Code (MAC) or AEAD tag over the entire handshake transcript. This verifies that the handshake was not tampered with (Integrity) and that both parties have derived identical keys.

**Relationship between the Protocols**
The relationship is hierarchical and interdependent:
1. **Encapsulation**: The Handshake Protocol is a content type *of* the Record Protocol. Handshake messages (like `ClientHello`) are not sent as raw bytes; they are treated as application data for the Record Protocol, which fragments, encrypts, and adds integrity checks to them before transmission.
2. **Parameterization**: The Handshake Protocol dynamically configures the Record Protocol. Before the Handshake completes, the Record Protocol typically sends messages (like the Hello exchanges) without encryption (or with a generic handshake cipher) and with integrity protection only. Upon successful completion of the Handshake, the Record Protocol switches to the negotiated state (e.g., AEAD cipher), enabling encrypted and integrity-protected transport for subsequent application data.
3. **Sequencing**: The Record Protocol enforces in-order delivery and prevents replay attacks on Handshake messages via sequence numbers, ensuring that the cryptographic parameters established during the Handshake cannot be reordered or replayed.

Review against constraints:
- High level description? Yes.
- Explain relation? Yes.
- Rigorous reasoning? Yes.
- Markdown format? Yes.

Structure the output clearly.

```markdown
# High-Level Operations of TLS Handshake and Record Protocols and Their Relationship

## 1. The TLS Record Protocol
The Record Protocol constitutes the base layer of the TLS stack, responsible for securing all subsequent protocol messages. Its primary operations include:
1.  **Fragmentation**: It breaks incoming data blocks from higher-layer protocols into manageable chunks of up to $2^{14}$ bytes.
2.  **Compression**: Historically, it performed lossless compression to reduce bandwidth, though this is now disabled in modern TLS versions to mitigate timing side-channels (e.g., CRIME).
3.  **Encryption and Integrity**: It applies cryptographic primitives to each fragment. This involves computing a Message Authentication Code (MAC) or applying Authenticated Encryption with Associated Data (AEAD) to guarantee integrity and confidentiality. Crucially, it calculates a MAC over the message plus a monotonically increasing sequence number to provide replay protection.
4.  **Encapsulation**: It wraps the encrypted payload in a TLS Record Header containing the content type (e.g., Handshake, Application Data), the protocol version, and the length of the payload.

## 2. The TLS Handshake Protocol
The Handshake Protocol is a state machine responsible for authentication, parameter negotiation, and key exchange. Its high-level operations proceed as follows:
1.  **Negotiation**: The client initiates with a `ClientHello` (proposing a TLS version, random values, and supported cipher suites). The server responds with a `ServerHello` (selecting the version, random values, and cipher suite).
2.  **Authentication and Key Exchange**: The server transmits its `Certificate` (containing its public key signed by a trusted CA) and optionally a `ServerKeyExchange` message. The client and server execute a key exchange algorithm (e.g., Ephemeral Diffie-Hellman) to derive a shared *pre-master secret*.
3.  **Key Derivation**: Both parties use the random values, the pre-master secret, and a pseudo-random function (PRF) to derive the master secret, from which they independently generate symmetric session keys (e.g., client write key, server write key) and initialization vectors (IVs).
4.  **Verification**: The handshake concludes with `Finished` messages. These contain a MAC or AEAD tag computed over the entire handshake transcript (up to but not including the Finished message itself). This verifies that both parties have successfully computed identical keys and that the handshake was not tampered with by a man-in-the-middle.

## 3. Relationship Between the Protocols
The TLS Handshake and Record Protocols are deeply integrated, functioning hierarchically:
1.  **Encapsulation**: The Handshake Protocol is essentially an application of the Record Protocol. Handshake messages are not transmitted as raw network packets; instead, they are fragmented and treated as application data for the Record Protocol. The Record Protocol is responsible for fragmenting, encrypting, and protecting the transmission of all Handshake messages over the network.
2.  **Dynamic Configuration**: The Record Protocol relies on the Handshake Protocol to establish the cryptographic state. Prior to the completion of the Handshake, the Record Protocol operates using default handshake encryption parameters. Once the Handshake verifies that both parties share the same session keys, the Record Protocol seamlessly transitions to the negotiated cipher suite and keys. Subsequently, all Application Data is encrypted and integrity-protected using the newly established state.
3.  **State Management**: The Record Protocol maintains the sequence numbers required by the integrity mechanism. This guarantees that the Handshake messages—which establish critical cryptographic trust—are delivered in the correct order and cannot be replayed, thereby securing the parameter negotiation process.
```
The formatting looks correct. I'll output this directly.
No code execution allowed, just text.
Double check LaTeX formatting. $2^{14}$ is fine.
The prompt mentions `LaTeX or Unicode math is fine`.
I will use standard LaTeX delimiters.

Final check on the exact question:
- "Describe at a high level the operations of the TLS Handshake" -> Done.
- "and TLS Record Protocols" -> Done.
- "explain how they relate to one another" -> Done.

I am ready to output.
