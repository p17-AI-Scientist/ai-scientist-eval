# Main Security Goals of TLS

TLS is designed to establish a secure communication channel between two endpoints over an untrusted network. Its main security goals are:

1. **Confidentiality**  
   Application data exchanged after the handshake is encrypted so that eavesdroppers cannot learn its contents. TLS negotiates fresh session keys, and modern TLS modes provide forward secrecy.

2. **Integrity and authenticity of transmitted data**  
   TLS protects records against undetected modification, insertion, deletion, reordering, and replay within a connection using MACs or authenticated encryption. The receiver can detect tampering.

3. **Peer authentication**  
   TLS authenticates the server to the client using certificates and public-key signatures; client authentication is optional. This prevents man-in-the-middle attacks by ensuring the client shares keys with the intended server.

4. **Secure key establishment and freshness**  
   The handshake negotiates cryptographic algorithms and derives shared traffic keys bound to the authenticated endpoints. Fresh random nonces prevent replay of old handshakes and ensure session key freshness.

TLS is not intended to provide non-repudiation, hide all traffic metadata such as message sizes and timing, or guarantee availability. Its central goal is an authenticated, confidential, and integrity-protected channel.
