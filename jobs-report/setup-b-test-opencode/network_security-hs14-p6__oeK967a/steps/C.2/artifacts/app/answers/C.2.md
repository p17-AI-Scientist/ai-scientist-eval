When submitting a certificate signing request (CSR) to a Certificate Authority (CA) like CAsimple, the type of key that is part of the CSR is typically a **public key**. Here's a detailed explanation:

1. **Public Key**:
   - The CSR contains the public key that corresponds to the private key you have generated and kept secure. The public key is used by the CA to create the certificate that will be issued to you.
   - The public key is part of an asymmetric key pair, which includes both a public key and a private key. The private key is kept secret and is used for decrypting data or creating digital signatures, while the public key is used for encrypting data or verifying digital signatures.

2. **Key Pair Generation**:
   - Before creating a CSR, you generate a key pair (public and private keys) using a cryptographic algorithm such as RSA or Elliptic Curve Cryptography (ECC). The choice of algorithm and key size depends on the security requirements and the policies of the CA.
   - The private key is used to sign the CSR, proving that you possess the private key corresponding to the public key in the CSR. This ensures the integrity and authenticity of the CSR.

3. **CSR Content**:
   - The CSR includes the public key and other identifying information about the entity requesting the certificate, such as the common name (CN), organization (O), organizational unit (OU), city (L), state (ST), and country (C).
   - The CSR is then signed with the private key, creating a digital signature that is included in the CSR. This signature allows the CA to verify that the CSR has not been tampered with and that the requester possesses the private key.

4. **CA Verification**:
   - The CA receives the CSR and verifies the information contained within it. This may include validating the identity of the requester through various means, such as domain validation, organization validation, or extended validation.
   - Once the CA has verified the information, it issues a certificate that binds the public key to the identified entity. This certificate can then be used to establish secure connections, such as those using TLS.

In summary, the type of key that is part of your certificate signing request is the **public key**. The public key is used by the CA to create the certificate, while the corresponding private key is kept secure by the requester. The CSR also includes other identifying information and is signed with the private key to ensure its integrity and authenticity.