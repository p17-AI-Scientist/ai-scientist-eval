# Question C.2 — Keys in a Certificate Signing Request (CSR)

## Answer

The **only key** that is part of a Certificate Signing Request (CSR) is the **applicant's public key**.

## Explanation

### What the CSR Contains

A CSR (defined in RFC 2986 / PKCS #10) is a structured message submitted by an applicant to a Certificate Authority (CA) to request a digital certificate. The CSR contains three key components:

1. **The subject's identifying information** (Distinguished Name fields such as Common Name, Organization, Country, etc.).
2. **The subject's public key** — this is the RSA or EC public key that will be bound to the identity in the resulting certificate.
3. **A digital signature over the CSR** — the CSR is signed using the applicant's **corresponding private key**, which proves possession of the private key matching the public key included in the CSR.

### Which Keys Are Included

| Key | Included in CSR? | Reason |
|---|---|---|
| **Public key** | **Yes** | The CSR must convey the public key to the CA, because the resulting certificate will bind the public key to the applicant's identity. |
| **Private key** | **No** | The private key is never transmitted. It is used only to create the CSR's digital signature, proving that the applicant actually possesses the private key corresponding to the public key being submitted. Transmitting the private key would defeat the purpose of asymmetric cryptography. |

### Why Only the Public Key Is Included

The entire security model of public-key infrastructure (PKI) relies on the fact that:

- The **public key** can be freely distributed and forms the basis of identity binding in the certificate.
- The **private key** must remain **secret** with its owner at all times. If the private key were included in the CSR and transmitted to the CA, any party with access to the CA's systems (or any network attacker) could compromise it, rendering the resulting certificate useless.

The CSR's digital signature serves as a **proof of possession**: the CA verifies the signature using the public key included in the CSR. If the signature verifies, the CA can be confident that the applicant legitimately owns the private key corresponding to the submitted public key. This prevents an attacker from claiming someone else's public key in a certificate without possessing the corresponding private key.

### Summary Statement

> A Certificate Signing Request contains **only the public key**. The corresponding private key is used solely to create the CSR's own digital signature (proving key possession) but is never transmitted to the CA. This design ensures that the private key remains secret with the applicant, preserving the fundamental security property of asymmetric cryptography.
