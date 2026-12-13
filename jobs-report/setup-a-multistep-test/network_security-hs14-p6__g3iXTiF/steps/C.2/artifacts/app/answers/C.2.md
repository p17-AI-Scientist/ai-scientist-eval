When submitting a Certificate Signing Request (CSR) to a Certificate Authority (CA) like CAsimple, the key material included in the CSR typically consists of the following:

1. **Public Key**:
   - The CSR contains the public key that corresponds to the private key you will use for the certificate.
   - This public key is generated as part of a key pair (public key and private key) using an asymmetric encryption algorithm such as RSA or Elliptic Curve Cryptography (ECC).
   - The public key is included in the CSR so that the CA can create a certificate that binds this public key to your identity information.

2. **Private Key (Not Included)**:
   - It is important to note that the private key is **not** part of the CSR. The private key must be kept secure and confidential on your system.
   - The private key is used to decrypt data that was encrypted with the corresponding public key and to create digital signatures.

### Types of Keys in the CSR

The CSR includes the following types of keys:

- **RSA Key Pair**: If you are using RSA, the CSR will include the RSA public key. The RSA algorithm is widely used and provides strong security for key exchange and digital signatures.
- **Elliptic Curve Cryptography (ECC) Key Pair**: If you are using ECC, the CSR will include the ECC public key. ECC provides equivalent security with smaller key sizes compared to RSA, making it more efficient for certain applications.

### Summary

In summary, the key material included in your Certificate Signing Request (CSR) is the public key of the key pair you generated. This public key is used by the CA to create a certificate that binds your identity information to the public key. The private key, which is crucial for decrypting data and creating digital signatures, is not included in the CSR and must be kept secure on your system.
