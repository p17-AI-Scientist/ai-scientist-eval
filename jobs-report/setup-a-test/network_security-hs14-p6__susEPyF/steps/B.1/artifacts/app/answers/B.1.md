Certificate pinning means that a client associates a particular server (hostname/service) with a specific expected certificate or public key (or a specific issuing CA), rather than trusting any certificate that chains to a trusted root CA.

During TLS validation, the client first performs normal certificate-chain validation and then additionally checks that the server’s certificate/public key matches the pinned value. If an attacker presents a different certificate—even one signed by a compromised or malicious trusted CA—the pin check fails and the connection is rejected. This reduces the attack surface for man-in-the-middle attacks involving rogue or misissued certificates.

Pinning can be implemented by pinning the leaf certificate, its public key, or an intermediate/root CA. It requires careful key rotation and backup pins, since changing the server key/certificate without updating the client’s pins would cause valid connections to fail.
