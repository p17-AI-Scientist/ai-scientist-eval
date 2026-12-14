When submitting a Certificate Signing Request (CSR) to a Certificate Authority (CA) like CAsimple, the key material included in the request typically consists of the following types of keys:

1. **Public Key**:
   - The CSR includes the public key corresponding to the private key that you generate and keep secure. The public key is used by the CA to encrypt information that can only be decrypted by the private key, ensuring secure communication.
   - The public key is part of the certificate that the CA issues. It is used by clients to verify the identity of the server and to establish a secure connection using protocols like TLS.

2. **Private Key**:
   - Although the private key is not included in the CSR itself, it is crucial for the CSR generation process. The private key is generated locally and kept secure. It is used to sign the CSR, proving that you possess the private key corresponding to the public key.
   - The private key is never shared with the CA or included in the CSR. It is used to decrypt information encrypted with the corresponding public key and to sign data to prove authenticity.

### Explanation

- **Public Key**: The public key is included in the CSR to allow the CA to verify that you possess the corresponding private key. The CA uses this public key to create the certificate, which clients will use to verify the server's identity.
- **Private Key**: The private key is generated locally and is not part of the CSR. It is used to sign the CSR, ensuring that the CA can verify that you possess the private key. The private key is kept secure and is used to establish secure connections and sign data.

In summary, the key material included in a Certificate Signing Request (CSR) typically consists of the public key. The private key is generated locally and is used to sign the CSR but is not included in the request itself.