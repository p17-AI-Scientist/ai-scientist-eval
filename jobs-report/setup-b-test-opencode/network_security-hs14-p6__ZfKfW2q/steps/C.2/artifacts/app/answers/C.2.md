When submitting a certificate signing request (CSR) to a Certificate Authority (CA) like CAsimple, the type of key that is part of the CSR is typically a **public key**. Here's a detailed explanation:

1. **Public Key**:
   - The CSR includes the public key corresponding to the private key that you have generated and will use for secure communication.
   - The public key is used by the CA to create the digital certificate that will be issued to you. This certificate will bind the public key to your identity (as specified in the CSR).

2. **Private Key**:
   - The private key is not included in the CSR. It is kept secret and secure on your end. The private key is used to decrypt data that has been encrypted with the corresponding public key and to sign data in a way that can be verified using the public key.

3. **Meta Data**:
   - In addition to the public key, the CSR also includes meta data such as your organization's name, domain name, country, and other identifying information. This meta data is used by the CA to verify your identity and issue the certificate.

### Summary:
- **Public Key**: Included in the CSR to be bound to your identity in the issued certificate.
- **Private Key**: Not included in the CSR; kept secure on your end.
- **Meta Data**: Included in the CSR to provide identifying information to the CA.

The CSR is signed with the private key corresponding to the public key in the CSR, proving that you possess the private key and ensuring the integrity and authenticity of the CSR.