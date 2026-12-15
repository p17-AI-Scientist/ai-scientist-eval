In a Certificate Signing Request (CSR), the types of keys that are typically included are:

1. **Public Key**: The CSR contains the public key that corresponds to the private key you will use for your secure communications. This public key is what will be included in the certificate issued by the Certificate Authority (CA). The public key is part of a key pair, typically generated using an asymmetric encryption algorithm such as RSA or Elliptic Curve Cryptography (ECC).

2. **Private Key**: Although the private key itself is not included in the CSR, it is used to generate the CSR. The private key remains securely stored on your system and is never transmitted to the CA. It is crucial for decrypting data and signing certificates or other data.

The CSR also includes other identifying information such as the distinguished name (DN) of the entity requesting the certificate, which may include details like the organization name, common name (CN), and other attributes. However, the primary cryptographic component included in the CSR is the public key.
