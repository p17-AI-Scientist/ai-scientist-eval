# Question C.2 — Key Material in a Certificate Signing Request (CSR)

## Answer

A Certificate Signing Request (CSR) contains the **public key** and the **applicant's distinguished name (DN)** metadata. It does **not** contain the private key.

## Detailed Explanation

When applying for a certificate from a CA (such as CAsimple), the applicant follows these steps:

1. **Key pair generation.** The applicant generates a fresh asymmetric key pair locally (e.g., an RSA or ECDSA key pair). This is done on the applicant's machine before any communication with the CA.

2. **CSR construction.** The CSR is built in a standardized format (typically PKCS#10) and includes:
   - **The applicant's public key** — This is the key that will be embedded in the final certificate issued by the CA.
   - **The distinguished name (DN)** — Metadata such as the Common Name (CN, i.e., the domain name), Organization (O), Organizational Unit (OU), Country (C), State (ST), and Locality (L).
   - **Extension data (optional)** — Additional fields such as Subject Alternative Names (SANs), Key Usage, Extended Key Usage, etc.

3. **CSR signature.** The CSR itself is digitally signed using the **applicant's private key**. This signature proves **key possession** — i.e., it demonstrates that the applicant actually controls the private key corresponding to the public key being submitted. This prevents an attacker from submitting someone else's public key and receiving a certificate for it.

4. **Transmission.** The CSR is sent to the CA (CAsimple) for validation and certificate issuance.

## What Is NOT in the CSR

- **The private key** — This must remain strictly secret on the applicant's system. It is never transmitted to the CA or any third party. The CA only needs the public key to embed in the certificate; the private key is needed only by the applicant (and later by the server) for cryptographic operations (e.g., TLS handshake signatures, decryption).
- **The CA's keys** — The CA's own keys are not part of the applicant's CSR. They are used later when the CA signs the certificate, not when the CSR is created.

## Summary

| Key Type | In CSR? | Reason |
|---|---|---|
| **Public key** | Yes | Must be included so the CA can embed it in the certificate |
| **Private key** | No | Must remain secret; never transmitted |
| **CA public/private keys** | No | Not part of the applicant's request |
