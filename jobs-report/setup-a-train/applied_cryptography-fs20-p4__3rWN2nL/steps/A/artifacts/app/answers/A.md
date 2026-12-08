# Question A — Main Security Goals of TLS

The main security goals of TLS are to establish a **secure, authenticated channel** between two communicating parties over an untrusted network. More specifically:

1. **Confidentiality**  
   TLS protects application data from being read by eavesdroppers by encrypting the connection after the handshake. Keys are established using a key-exchange protocol and are used to encrypt record-layer traffic.

2. **Integrity**  
   TLS detects modification, insertion, deletion, or replay of protected records. In TLS 1.2 this is done with MAC-then-encrypt or AEAD constructions; in TLS 1.3 only AEAD ciphers are used. This ensures that data received is the data sent, apart from unavoidable traffic-analysis information.

3. **Authentication**  
   TLS authenticates at least the server, typically using X.509 certificates bound to the server’s public key, so the client knows it is talking to the intended party. Client authentication is optional and may use certificates or other mechanisms. Authentication prevents active man-in-the-middle attacks when the certificate/PKI or pre-shared key is trustworthy.

4. **Freshness and replay protection**  
   The handshake establishes fresh session keys, and record sequence numbers/cryptographic nonces prevent replay or reordering of protected records within a connection. TLS also includes protections against downgrade attacks in modern versions.

5. **Forward secrecy**  
   Modern TLS, especially TLS 1.3, aims to provide forward secrecy: compromise of long-term keys should not compromise past session keys. TLS 1.3 requires ephemeral Diffie–Hellman key exchange; TLS 1.2 can provide forward secrecy with appropriate ephemeral cipher suites.

TLS does **not** by itself provide authorization, non-repudiation, endpoint security, or protection against traffic analysis. Its core cryptographic goals are **confidentiality, integrity, and authentication**, with session freshness and forward secrecy as important additional properties.
