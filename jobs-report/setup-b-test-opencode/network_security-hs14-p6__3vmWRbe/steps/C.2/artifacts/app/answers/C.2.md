When submitting a certificate signing request (CSR) to a Certificate Authority (CA) like CAsimple, the type of key that is part of the CSR is a public key. Here's a detailed explanation:

1. **Public Key**:
   - The CSR contains the public key that corresponds to your private key. The private key is kept secret and is never part of the CSR or the issued certificate.
   - The public key is used by clients to encrypt data that can only be decrypted by the private key held by the server. It is also used for digital signatures, where the private key signs data and the public key verifies the signature.

2. **Key Pair**:
   - The key pair consists of a private key and a public key. The private key is used for decryption and signing, while the public key is used for encryption and verification.
   - When you generate a key pair, you typically generate both the private and public keys simultaneously. The private key is stored securely on your server, and the public key is included in the CSR.

3. **CSR Contents**:
   - The CSR includes the public key along with other identifying information about the entity requesting the certificate, such as the common name (domain name), organization, and location.
   - The CA uses the public key from the CSR to issue a certificate that binds the public key to the identified entity.

4. **Security Considerations**:
   - It is crucial to keep the private key secure and never share it. The private key should be stored in a secure location and protected with strong access controls.
   - The public key, on the other hand, can be freely distributed as it is used to encrypt data or verify signatures created with the corresponding private key.

In summary, the type of key that is part of your certificate signing request is the public key. This public key is used by the CA to issue a certificate that binds the public key to your identified entity, enabling secure communication and authentication.