# Question C.2 — Keys in a Certificate Signing Request (CSR)

## Overview

When applying for a TLS certificate from a CA (in this case, **CAsimple**), you generate a **Certificate Signing Request (CSR)**, typically in **PKCS#10** format. The CSR contains the following key material:

## Keys Included in the CSR

### 1. Your Asymmetric **Public Key**

The CSR **must contain your public key**. This is the key that will be embedded in the certificate issued by the CA. The CA does not generate this key — you generate the entire key pair locally on your own machine, and only the public key is submitted.

The public key is placed in the `subjectPublicKeyInfo` field of the PKCS#10 CSR structure, which encodes:
- The public key algorithm (e.g., RSA, ECDSA, Ed25519)
- The algorithm parameters (e.g., key size, curve name)
- The public key value itself (e.g., the RSA modulus and exponent, or the elliptic-curve point)

### 2. A Digital Signature Using Your **Private Key**

The CSR is **digitally signed with your private key**. This signature is not a separate key, but rather it proves **possession** of the private key that corresponds to the public key in the CSR. The signature serves two purposes:

- **Authentication**: It verifies that the entity submitting the CSR actually controls the private key corresponding to the public key it is claiming.
- **Integrity**: It ensures that the CSR's contents (public key, identity information, extensions) have not been altered by anyone in transit.

The CA verifies this signature before issuing the certificate. If the signature does not validate against the public key inside the CSR, the CA rejects the request.

## Key NOT Included in the CSR

Your **private key** is **never** part of the CSR. It remains on your machine and is never transmitted to the CA or any other party. The entire security model of asymmetric cryptography depends on the private key staying secret. If the private key were included in the CSR, there would be no security benefit over symmetric authentication, and the certificate would be useless.

## What the CA Does After Receiving the CSR

1. The CA verifies the CSR signature using the embedded public key.
2. The CA validates your identity (depending on the certificate type: Domain Validation, Organization Validation, or Extended Validation).
3. The CA creates a new certificate that binds your identity to the public key from the CSR.
4. The CA signs this certificate with **its own private key**, issuing the final TLS certificate.

## Summary

| Key | Part of the CSR? | Purpose |
|---|---|---|
| Applicant's **public key** | **Yes** | To be embedded in the issued certificate |
| Applicant's **private key** | **No** | Kept secret locally; used only to sign the CSR |
| Signature over CSR (using applicant's private key) | **Yes** | Proves key possession and ensures integrity |
| CA's public/private key | **No** | The CA's keys are managed separately and are not part of the CSR |
