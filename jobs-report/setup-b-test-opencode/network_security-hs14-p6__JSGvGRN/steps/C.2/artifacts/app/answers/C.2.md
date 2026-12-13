# Certificate Signing Request (CSR) – Keys Involved

When you request a certificate from **CAsimple**, you generate a **key pair** locally (usually RSA or ECDSA).  The CSR you submit contains the following key‑related components:

1. **Public key** – The CSR includes the *public portion* of the key pair (e.g., `SubjectPublicKeyInfo` with the algorithm identifier and the modulus/curve point).  This is the key that will be bound to your identity in the issued certificate.
2. **Signature‑making private key** – The CSR is **signed** with the *private key* that corresponds to the public key placed in the request.  The signature proves to the CA that you are the holder of the private key and therefore authorized to obtain a certificate for that public key.  The private key itself never leaves your machine; it is only used locally to compute the signature.

Therefore, the CSR contains **one key pair**: the public key is transmitted as part of the request, while the private key remains secret and is used only to sign the CSR.  No additional keys (such as the CA’s signing key) are part of your request.
