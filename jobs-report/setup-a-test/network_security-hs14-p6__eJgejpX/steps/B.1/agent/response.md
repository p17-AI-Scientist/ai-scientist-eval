

Certificate pinning (also known as key or certificate pinning) is a security mechanism designed to mitigate the risk of man-in-the-middle (MITM) attacks facilitated by compromised or rogue Certificate Authorities (CAs).

In the standard Public Key Infrastructure (PKI) trust model, a client establishes trust in a server if its certificate is correctly signed by *any* CA present in the client's trusted root store. If an attacker compromises a trusted CA or obtains a fraudulent certificate through illicit means, they can issue a valid certificate for the target domain and successfully impersonate the server.

Certificate pinning addresses this by narrowing the trust boundary. Instead of trusting the entire CA hierarchy, the client is configured to only accept a specific, expected cryptographic identity (typically a specific X.509 certificate, public key, or a cryptographic hash thereof) for a given domain. This expected identity is bound to the application or client locally. 

During the TLS handshake, after the server presents its certificate chain, the client validates the server's identity against the locally pinned value. If the server presents a certificate that is validly signed by a trusted CA but does not match the pinned key, the connection is strictly rejected. This ensures that even if a CA is compromised or acts maliciously, an attacker cannot impersonate the target service without possessing the specific pinned private key.