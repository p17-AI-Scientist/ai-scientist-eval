# Question C.2: Keys in a Certificate Signing Request (CSR)

## Answer: Only the Public Key Is Included

When you submit a Certificate Signing Request (CSR) to a Certificate Authority (CA) such as CAsimple, the CSR contains **only your public key**. The corresponding **private key is never transmitted** to the CA and remains exclusively on your machine.

---

## Structure of the CSR

A CSR (defined in RFC 2986, also known as PKCS #10) is a structured data block that contains the following:

1. **Subject (Distinguished Name)** — Your identity information, including:
   - Common Name (CN): typically the domain name (e.g., `www.x.com`)
   - Organization (O), Organizational Unit (OU), Country (C), State (ST), Locality (L)

2. **Subject Public Key Info** — This field contains:
   - The **public key** itself (e.g., an RSA 2048-bit public key or an ECDSA P-256 public key)
   - The key algorithm identifier and any relevant parameters (e.g., the RSA modulus and public exponent, or the ECDSA curve)

3. **Signature** — The entire CSR is **digitally signed** using the requester's **private key**. The CA uses the public key embedded within the CSR to verify this signature, thereby confirming that the requester **possesses the corresponding private key**. This is known as **proof of possession**.

4. **Optional extensions** — Additional fields such as:
   - Subject Alternative Names (SANs)
   - Key usage constraints
   - Extended key usage

---

## Why Only the Public Key?

The fundamental principle of asymmetric cryptography is that the **private key must remain secret** and must never be transmitted to any third party. The CSR is designed precisely around this principle:

- The **public key** can safely be shared — it is used by others to verify signatures and encrypt data for you.
- The **private key** must stay with you — it is used to decrypt data and prove your identity. If the private key were included in the CSR, you would be sending your private key to the CA, defeating the entire purpose of asymmetric cryptography. The CA would then be able to impersonate you and decrypt any messages intended for your server.

After the CA issues the certificate containing your public key, your server uses the private key for two critical TLS operations:

1. **Decrypting the premaster secret** (in RSA key transport) or **signing the key exchange** (in DHE/ECDHE), and
2. **Proving possession of the private key** during the TLS handshake (via the `CertificateVerify` message in TLS 1.2 and TLS 1.3).

If the private key had been in the CSR, none of these operations would be secure, since the CA (or anyone who accessed the CSR) would be able to impersonate the server.

---

## Summary

| Key Type | Included in CSR? | Reason |
|---|---|---|
| Public key | Yes | Needed in the certificate so the CA and anyone else can verify your identity and communicate securely with you |
| Private key | No | Must remain secret. Its exclusive possession by you is what proves your identity and enables secure communication |

**The only key included in the CSR is the public key.** The CSR's cryptographic signature (computed using the private key) serves as proof of possession but does not itself contain the private key.
