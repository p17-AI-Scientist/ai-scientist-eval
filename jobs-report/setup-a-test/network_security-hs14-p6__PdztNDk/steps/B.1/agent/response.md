

**Certificate Pinning**

Certificate pinning (also known as Public Key Pinning) is a security mechanism designed to harden the trust model of TLS connections by replacing the general reliance on a system's trusted Certificate Authority (CA) root store with a strict, explicit trust in a specific server certificate or public key.

**The Vulnerability Addressed**
In the standard Public Key Infrastructure ($PKI$), a client trusts any certificate signed by any CA present in the global root store. This creates a vulnerability: if a CA is compromised, coerced, or if malware installs a rogue CA certificate into the system store, an attacker can issue a fraudulent certificate for a target domain and perform a Man-in-the-Middle ($MitM$) attack.

**The Mechanism**
Certificate pinning mitigates this by restricting the set of trusted identities for a specific server:
1.  **Explicit Trust Anchoring:** The client application is pre-loaded with the specific public key (or the certificate fingerprint/SHA-256 hash) of the server it intends to communicate with. This is the "pin."
2.  **Handshake Verification:** During the TLS handshake, the server presents its certificate chain. The client verifies that the public key used by the server matches the pinned value stored locally.
3.  **Security Enforcement:** If the presented certificate is signed by a trusted CA but does not match the pin, the client rejects the connection. Even if the system trust store is compromised, the client will only accept the connection if the attacker possesses the private key corresponding to the pinned public key.

**Conclusion**
The fundamental idea is to decouple the security of the session from the integrity of the general CA ecosystem. By pinning the certificate, the application ensures that only the intended server (possessing the correct private key) can authenticate. This provides robust protection against compromised CAs but introduces operational rigidity, as legitimate key rotations require updating the client application to include the new pinned certificate.