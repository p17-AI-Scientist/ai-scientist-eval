# Question A: Main Security Goals of TLS

The main security goals of TLS are to establish a secure communication channel between two endpoints, typically a client and a server, with the following properties:

1. **Confidentiality**  
   TLS protects application data from being read by passive eavesdroppers. It achieves this by encrypting records using keys established during the handshake. Only the communicating parties should learn the session keys.

2. **Integrity and authenticity of transmitted data**  
   TLS ensures that data cannot be modified, inserted, or deleted undetected by an active attacker. This is achieved through authenticated encryption or by combining encryption with a MAC, so any tampering causes the record to be rejected. Replay protection is also provided at the record/protocol level so old messages are not accepted as fresh.

3. **Peer authentication**  
   TLS authenticates at least the server to the client, usually via X.509 certificates and signatures in the handshake. Client authentication is optional and may be performed with certificates. This prevents an active attacker from impersonating the server without possessing the corresponding private key, and similarly protects client authentication when enabled.

4. **Secure session key establishment and forward secrecy**  
   TLS performs an authenticated key exchange so that both parties agree on fresh session keys. Modern TLS (especially TLS 1.3) provides forward secrecy, meaning compromise of long-term private keys after the session does not reveal previously established session keys.

5. **Protection against downgrade and handshake manipulation**  
   TLS authenticates handshake messages and negotiates protocol versions and cipher suites in a way intended to prevent an active attacker from silently forcing weak parameters or altering the handshake.

In summary, TLS aims to provide a confidential, integrity-protected, and authenticated channel with fresh session keys, while resisting eavesdropping, tampering, impersonation, replay, and downgrade attacks. TLS does not by itself guarantee availability, endpoint security, or hide all traffic metadata such as IP addresses and approximate message sizes.
