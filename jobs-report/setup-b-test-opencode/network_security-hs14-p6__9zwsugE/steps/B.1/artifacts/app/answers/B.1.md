# Question B.1 — Certificate Pinning

## Idea

**Certificate pinning** is a security mechanism that restricts a client's trust in a server's TLS certificate to a **specific, hardcoded set of certificate authorities (CAs)** or even to the server's **exact public key or certificate**, thereby bypassing the general Web PKI trust model.

## Problem It Addresses

In the standard TLS model, a client trusts any certificate issued by any of the hundreds of CAs pre-installed in the operating system and browser trust stores. This broad trust introduces several risks:

- **CA compromise**: If any CA is compromised, an attacker can forge a valid certificate for any domain (e.g., `google.com`), enabling man-in-the-middle (MITM) attacks without detection.
- **CA misissuance**: A CA may inadvertently or maliciously issue a certificate for a domain it should not control.
- **Legal coercion**: Governments may compel a CA to issue a fraudulent certificate for surveillance purposes (as has been documented in several countries).

Certificate pinning mitigates these risks by narrowing the set of trusted CAs (or trusted public keys) to only those the application explicitly expects.

## How It Works

There are two main approaches to certificate pinning:

### CA Pinning

The application specifies a list of expected root or intermediate CA certificates (by fingerprint or subject identifier). During the TLS handshake, the client validates that the server's certificate chain anchors to one of the pinned CAs. Certificates from any other CA — even if valid and trusted by the browser — are rejected.

### Public Key / Certificate Pinning (HPKP)

The application pins the **exact public key** (or full certificate) of the server. During the handshake, the client checks that the presented certificate's public key matches the pinned value. This approach was implemented via the HTTP Public Key Pinning (HPKP) response header:

```
Public-Key-Pins: pin-sha256="base64+SHA256OfPublicKey1="; max-age=5184000; includeSubDomains
```

With HPKP, a single forged certificate from a trusted CA would be rejected if its public key did not match the pinned one.

## Trade-offs and Limitations

Certificate pinning introduces significant operational challenges:

1. **Revocation difficulty**: If the pinned key or CA needs to be rotated (e.g., due to key compromise or certificate expiration), clients must be updated — typically requiring a new app release. Unlike the Web PKI, there is no centralized revocation mechanism for pinned keys.
2. **Reduced resilience**: If the pinned CA is compromised or the pinned key is lost, the application becomes permanently unable to connect to the server until a client update is deployed.
3. **Interoperability issues**: Pinning can break legitimate intermediaries such as corporate proxies, mobile carrier MITM for analytics, or transparent proxies used by ISPs.
4. **False sense of security**: An attacker who can compromise or coerce the client's device (e.g., through malware) can also modify the pinned trust material.

## Current Status

HPKP was **deprecated and removed** from all major browsers (starting with Chrome in 2018) due to the high risk of self-inflicted outages and the complexity of safe deployment. In modern practice, **CA pinning** is still used — for example, in Android Network Security Configuration and in mobile apps — but it is typically applied as an additional check rather than a replacement for the system trust store.

## Summary

Certificate pinning strengthens TLS by limiting trust to a narrowly defined set of CAs or a specific server public key, reducing the attack surface posed by the broad Web PKI. However, its operational inflexibility and risk of lockout have led to its diminished use, with CA-level pinning remaining as the more practical (if still limited) approach in modern applications.
