# Answer to Question C.2: Keys in a Certificate Signing Request (CSR)

## Types of Keys in a CSR

When you submit a Certificate Signing Request (CSR) to a CA (such as CAsimple), the CSR contains the following keys:

### 1. Your **Public Key**

The CSR includes your **asymmetric public key** — for example, an RSA public key $(n, e)$ or an ECC public key point $Q = dG$. This is the key that will be embedded in the certificate issued by the CA. Anyone who receives the certificate will be able to use this public key to verify signatures made by the corresponding private key or to encrypt data for you.

### 2. A Digital Signature Created with Your **Private Key** (not sent in the clear)

The CSR itself contains a **digital signature** over the CSR contents (including your public key and identity information), computed using your **private key**. However, the **private key itself is never transmitted** — it remains on your machine.

This signature serves a critical security purpose: it proves **proof of possession** — that the requester actually controls the private key corresponding to the public key being submitted. The CA can verify this signature by first extracting the public key from the CSR and then using it to verify the signature on the CSR body. If the signature verifies, the CA knows the requester holds the matching private key and has not simply submitted a public key they do not control.

## What Is NOT Sent

The **private key** is never part of the CSR or transmitted to the CA under any circumstances. Keeping the private key local is fundamental to the security of public-key cryptography — if the private key were sent to the CA, the entire security model would collapse, as the CA (or any attacker who compromises the CA) could impersonate you.

## Summary

| Key Type | Included in CSR? | Purpose |
|---|---|---|
| **Public key** | ✅ Yes | Will be embedded in the certificate issued by the CA |
| **Digital signature** | ✅ Yes | Created with the private key; proves possession of the private key (Proof of Possession) |
| **Private key** | ❌ No | Remains local; never transmitted |

The CSR is typically encoded in **PKCS#10** format (a CSRInfo structure signed with the applicant's private key), though modern practices also use ACME protocols (e.g., Let's Encrypt) which transmit a public key via JSON Web Token (JWS) signed with a separate account key. In all cases, the principle is the same: only the public key is submitted; the private key stays local.
