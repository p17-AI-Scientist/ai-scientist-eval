# Question B — TLS Handshake and Record Protocols

TLS is layered into two main subprotocols: the **Handshake Protocol**, which establishes the cryptographic context for a connection, and the **Record Protocol**, which protects the actual traffic using that context.

## TLS Handshake Protocol

The handshake negotiates the security parameters and authenticates the parties before application data is sent. At a high level it performs the following operations:

1. **Algorithm and version negotiation**  
   The client and server agree on a TLS version and a cipher suite / set of cryptographic algorithms. In TLS 1.3 the key-exchange group and signature algorithms are also negotiated.

2. **Freshness and key exchange**  
   Both sides contribute fresh random values, and they perform a key exchange, typically ephemeral Diffie–Hellman in modern TLS. This establishes a shared secret from which session/traffic keys are derived. In TLS 1.2 this may involve RSA key transport or (EC)DHE; in TLS 1.3 only (EC)DHE or PSK-based key establishment is allowed.

3. **Authentication**  
   The server is normally authenticated by proving possession of the private key corresponding to a certificate, e.g. by signing the handshake transcript. Client authentication is optional. Authentication binds the key exchange to the claimed identity.

4. **Transcript integrity and key confirmation**  
   Handshake messages are hashed into a transcript. The `Finished` messages contain MACs over this transcript using the derived handshake keys, confirming that both parties have seen the same handshake and derived the same keys. In TLS 1.3, `Finished` also serves as key confirmation.

After the handshake, both parties hold a consistent set of traffic keys and security parameters. In TLS 1.3, most of the handshake after `ServerHello` is already encrypted; in TLS 1.2, encryption begins after `ChangeCipherSpec`.

## TLS Record Protocol

The record protocol carries all TLS traffic, including handshake messages and application data. For each record it:

1. **Fragments** higher-layer data into manageable records.
2. **Protects** each record using the negotiated algorithms:
   - confidentiality by encryption,
   - integrity by a MAC or an AEAD construction,
   - replay/reordering protection using sequence numbers (implicit in TLS 1.3 AEAD nonces).
3. **Frames** the result with a content type, version, and length, so the receiver can parse and decrypt/verify it.

In TLS 1.3, the record layer uses AEAD only; in TLS 1.2, older constructions such as MAC-then-encrypt may appear depending on the cipher suite.

## Relationship between the two protocols

The handshake and record protocols are complementary:

- The **handshake** runs **inside records** (initially plaintext, later encrypted in TLS 1.3) and establishes the keys and algorithms that the record layer will use.
- The **record protocol** then uses those negotiated keys, sequence numbers, and algorithms to provide confidentiality, integrity, and replay protection for subsequent handshake and application data.
- Thus the handshake creates and authenticates the cryptographic state, while the record protocol enforces that state on every message. Without the handshake, the record layer would have no trustworthy keys or authenticated peer; without the record layer, handshake messages and application data would not be protected.
