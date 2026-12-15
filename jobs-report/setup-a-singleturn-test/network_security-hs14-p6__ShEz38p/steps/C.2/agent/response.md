

When obtaining a certificate from a CA, the Certificate Signing Request (CSR) contains the **public key** of the requester. 

**Rigorous Explanation:**
1. **Inclusion of the Public Key:** The CSR explicitly includes the requester's public key (typically encapsulated in a `SubjectPublicKeyInfo` structure). The CA reads this public key, verifies the requester's identity (via the submitted metadata/distinguished name), and cryptographically signs the binding to produce the final X.509 certificate. Clients later receive this certificate and use the embedded public key to authenticate the server's identity and securely negotiate session keys.
2. **Exclusion of the Private Key:** The corresponding **private key** is *never* part of the CSR. It is generated locally on the requester's machine and must remain strictly confidential. Transmitting the private key to a CA would completely break the security guarantees of TLS. If the CA or any network observer possessed the private key, they could decrypt traffic, forge digital signatures, and impersonate the server.
3. **Conclusion:** Therefore, the only cryptographic key type included in a standard CSR is the **public key**. The confidentiality and integrity of the future TLS session rely entirely on the private key remaining known only to the server and unknown to the CA.