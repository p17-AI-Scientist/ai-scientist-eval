

No, this is not a security risk.

### Justification

1.  **Asymmetric Cryptography**: Code signing relies on asymmetric cryptographic algorithms (such as RSA or ECC), which involve a pair of mathematically linked keys: a **private key** and a **public key**.
2.  **Role of the Keys**:
    *   The **private key** is used by the software developer to create (sign) the digital signature. This key must be kept strictly secret. If an attacker obtains the private key, they can sign malicious software and make it appear legitimate.
    *   The **public key** is used by the recipient (or the operating system) to verify the digital signature. It allows anyone to confirm that the code is authentic and unmodified.
3.  **Public Nature of Verification Keys**: By definition, the public key is intended to be widely distributed. Systems check code signatures using the public key; therefore, the keys used for **checking** are the public keys. Storing public keys in publicly readable files is standard practice and necessary for the verification process to function across different systems.
4.  **Security Conclusion**: Since the keys stored in the publicly readable files are the **public keys** used only for verification, making them accessible to the public does not compromise security. An attacker reading these files cannot forge signatures or alter the code without also possessing the secret **private key**.