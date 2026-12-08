The user wants to know what keys are included in a Certificate Signing Request (CSR) for a CA.
A CSR typically includes:
- The public key of the entity requesting the certificate.
- The subject's distinguished name (DN) / metadata.
- The signature generated using the entity's private key.

The question asks for "which type(s) of key(s) are part of your certificate signing request".
It contains only the public key.
The private key remains with the entity.
I should state clearly that the CSR contains the public key of the RSA or EC key pair, and possibly mention the signature is made with the corresponding private key, but the private key itself is never sent.
Let's keep it precise.

Key types: The public key of the asymmetric key pair (e.g., RSA or ECC).
Is it the only key? Yes.
I'll write a concise and rigorous explanation.

Explanation:
A Certificate Signing Request (CSR) is an ASN.1 structure (typically formatted as PKCS#10) sent by an entity to a Certificate Authority (CA) to request a digital certificate. The only cryptographic key material included in a CSR is the **public key** of the asymmetric key pair (e.g., RSA, ECC) that the entity intends to use. 

The corresponding **private key is never part of the CSR** and must remain strictly confidential on the requesting entity's system. Instead of transmitting the private key, the entity uses it to cryptographically sign the CSR itself (along with the associated metadata and subject fields). The CA uses the public key included in the CSR to verify the digital signature on the request, ensuring that the entity possessing the private key authorized the request. Once verified, the CA embeds the included public key into the issued certificate, binding it to the requested identity.
