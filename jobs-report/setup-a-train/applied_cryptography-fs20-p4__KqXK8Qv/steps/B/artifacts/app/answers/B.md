# TLS Handshake and Record Protocols

TLS consists of two related subprotocols: the **handshake protocol**, which establishes and authenticates a shared cryptographic context, and the **record protocol**, which uses that context to protect all subsequent traffic.

## TLS Handshake Protocol

At a high level, the handshake performs the following operations:

1. **Algorithm and version negotiation**  
   The client and server agree on a TLS version and a cipher suite (in TLS 1.3, on cryptographic algorithms and key-exchange group). This determines the key-exchange method, authentication algorithm, and record-layer protection mechanism.

2. **Peer authentication**  
   The server proves its identity, typically by sending a certificate chain and a signature over handshake data. The client verifies the certificate chain and signature. Client authentication is optional and uses a client certificate and corresponding signature.

3. **Key establishment**  
   The parties establish a shared secret using a key-exchange protocol, such as (EC)DHE or, in older TLS versions, RSA key transport. Modern TLS prefers ephemeral Diffie–Hellman so that the session keys provide forward secrecy.

4. **Key derivation**  
   From the shared secret and handshake transcript, both sides derive traffic keys, including keys for confidentiality and integrity protection, and possibly keys for early data, handshake messages, and application data.

5. **Handshake confirmation**  
   Each side sends a `Finished` message containing a MAC or AEAD tag computed over the handshake transcript using the newly derived keys. This confirms that both parties derived the same keys and that the handshake was not modified. In TLS 1.2, a `ChangeCipherSpec` message signals the switch to the negotiated protection; in TLS 1.3, most of the handshake after `ServerHello` is already encrypted.

After a successful handshake, both endpoints possess an authenticated shared session state and fresh traffic keys.

## TLS Record Protocol

The record protocol is the carrier and protection layer for TLS messages and application data. At a high level:

1. **Fragmentation**  
   Upper-layer data (application data, handshake messages, alerts, etc.) is divided into records of bounded length. Each record carries a content type, protocol version information, length, and payload.

2. **Protection**  
   In modern TLS, each record is protected using the negotiated AEAD algorithm (or, in older TLS, a MAC-then-encrypt or encrypt-then-MAC construction). The protection uses the traffic keys and a per-connection sequence number, so that the receiver can detect modification, forgery, and reordering/replay within the connection.

3. **Transmission and reception**  
   Protected records are sent over the transport connection. The receiver decrypts and verifies each record using the corresponding receive keys. If verification fails, the record is rejected and the connection is terminated with an alert.

4. **Delivery to upper layers**  
   Successfully verified records are reassembled and delivered according to their content type, e.g. handshake messages to the handshake protocol or application bytes to the application.

## Relationship Between the Two Protocols

The handshake and record protocols are tightly coupled:

- The handshake negotiates algorithms, authenticates the peers, and establishes the shared secret from which record-layer keys are derived. Without a successful handshake, the record protocol has no authenticated keys and cannot securely protect application data.
- Handshake messages are themselves carried as records. Early handshake records may be sent in plaintext or under preliminary keys; after key derivation, later handshake messages (including `Finished`) are protected by the record protocol.
- The record protocol provides the actual confidentiality and integrity for application data using the state established by the handshake. It also protects alerts and post-handshake messages.
- The handshake confirms that both parties have the same record-layer state; the `Finished` verification binds the handshake transcript to the derived keys.
- Record protection uses per-connection sequence numbers and keys, so it relies on the handshake to establish fresh session state and to prevent cross-connection replay.

In short: the **handshake establishes who the parties are and what keys they share**, while the **record protocol uses those keys to protect each subsequent message**. TLS security therefore depends on both: a secure handshake without record protection gives no ongoing confidentiality/integrity, and record protection without an authenticated handshake could be vulnerable to man-in-the-middle attacks.
