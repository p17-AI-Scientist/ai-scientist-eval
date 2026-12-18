# Answer to Question B.1: Certificate Pinning

## Idea Behind Certificate Pinning

**Certificate pinning** is a security mechanism that restricts which certificate authorities (CAs) — or which specific certificates — a client will accept when establishing a TLS connection. Instead of trusting the entire public CA ecosystem, the client is configured (or the application is coded) to accept **only a pre-specified certificate or a limited set of certificates/CA public keys** for a given host.

### How It Works

In a traditional TLS setup, the client trusts any certificate issued by any CA in its trust store. If an attacker manages to obtain a fraudulent certificate from any trusted CA (e.g., through CA compromise, coercion, or operational error), the client will accept it without raising an alert.

With certificate pinning, the client:

1. **Stores one or more "pins"** — typically the public key hash or the full DER certificate — for each domain it connects to.
2. **During the TLS handshake**, validates that the server's presented certificate contains a public key whose hash matches at least one stored pin:

   $$\mathit{pin} = \mathit{Base64}(\mathit{SHA}{-}256(\mathit{subject\text{-}public\text{-}key}))$$

3. **Rejects the connection** if the presented certificate does not match any pin, even if the certificate is validly signed by a trusted CA.

### Motivation

The primary motivation is to **mitigate the risk of CA compromise or misissuance**:

- If a CA is compromised, an attacker could issue arbitrary valid certificates for any domain. Certificate pinning prevents such certificates from being accepted because they would not match the pinned public key.
- It also reduces the **attack surface** of the entire CA ecosystem, which can be large and difficult to audit.

### Implementation in Practice

Certificate pinning has been implemented in browsers and applications via:

- **HTTP Public Key Pinning (HPKP)** — a response header (`Public-Key-Pins`) that instructs browsers which pins to enforce for future connections. (Note: HPKP was **deprecated and removed** from all major browsers after a 2018 incident where misconfiguration locked users out of sites.)
- **Application-level pinning** — hardcoding pins directly in the application (e.g., Android's `CertificatePinner`, Apple's ATS with custom trust anchors, OkHttp's pinning).

### Trade-offs

| Advantage | Disadvantage |
|---|---|
| Protects against CA misissuance | Key rotation requires updating pins everywhere |
| Reduces reliance on broad CA trust | Misconfiguration can cause complete service unavailability |
| Stronger guarantee of server identity | Increases complexity and maintenance burden |

### Summary

Certificate pinning works by binding a specific client or application to the public key (or certificate) of a server, bypassing the general PKI trust model. The core idea is **reducing trust from "any valid CA-signed certificate" to "only this specific key or certificate"**, thereby raising the bar for an attacker who needs to compromise not just the server but also the pinned key material itself.
