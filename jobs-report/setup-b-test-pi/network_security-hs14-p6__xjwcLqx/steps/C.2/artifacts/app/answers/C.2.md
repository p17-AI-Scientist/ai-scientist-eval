# Question C.2: Keys in a Certificate Signing Request (CSR)

## Answer

The only key that is part of a Certificate Signing Request is the **asymmetric public key**.

## Detailed Explanation

When a domain owner (the certificate applicant) obtains a certificate from a CA, the process works as follows:

### 1. Local Key Pair Generation

The applicant first generates an **asymmetric key pair** locally on their own machine:

- **Private key** ($d$) — kept secret, never leaves the applicant's system.
- **Public key** ($e, N$ for RSA, or $Q$ for ECDSA) — to be included in the CSR.

$$\text{Key pair} = (k_{priv}, k_{pub}) \text{ generated locally.}$$

### 2. Contents of the CSR

The Certificate Signing Request (CSR), standardized as PKCS #10 / RFC 2986, contains:

| Field | Description |
|---|---|
| **Subject** (Distinguished Name) | Identity of the applicant (e.g., `CN=www.x.com, O=Bank X, C=DE`) |
| **Public Key** ($k_{pub}$) | The asymmetric public key to be embedded in the certificate |
| **CSR Signature** | A digital signature made over the CSR contents using $k_{priv}$, which serves as **proof of possession** of the corresponding private key |

### 3. What is NOT Included

The **private key** ($k_{priv}$) is **never** transmitted to the CA. Including it would completely defeat the purpose of asymmetric cryptography. The applicant retains sole control of the private key and uses it to:

- Perform the TLS handshake (decrypt pre-master secrets, sign handshake messages).
- Sign outgoing data (in mutual TLS or code signing scenarios).

### 4. CA's Role

Upon receiving the CSR, the CA:
1. Validates the applicant's identity (per the certificate's validation level — DV, OV, or EV).
2. Verifies the CSR signature to confirm the applicant possesses the private key corresponding to the submitted public key (proof of possession).
3. Issues a certificate that binds the validated identity to the **public key** submitted in the CSR, and signs it with the CA's own private key.

## Summary

| Key Type | In CSR? | Sent to CA? |
|---|---|---|
| **Public key** | ✅ Yes | ✅ Yes |
| **Private key** | ❌ No | ❌ No (kept local) |

The CSR contains only the **asymmetric public key** of the key pair to be embedded in the certificate. The private key remains solely with the certificate holder.
