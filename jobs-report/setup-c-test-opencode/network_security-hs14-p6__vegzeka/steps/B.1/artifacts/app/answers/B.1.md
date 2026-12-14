# Question B.1 — Certificate Pinning

## Idea Behind Certificate Pinning

**Certificate pinning** is a security technique that constrains a TLS client to trust only a specific certificate or public key for a given hostname, rather than accepting any certificate signed by a Certificate Authority (CA) in the client's trust store.

## How It Works

In standard TLS, a server presents a certificate that must be signed by any CA trusted by the client. Since most clients trust hundreds of CAs, if **any single CA is compromised** (or acts maliciously), an attacker can obtain a valid certificate for any domain (e.g., `example.com`) and perform a **man-in-the-middle (MITM) attack** — decrypting and inspecting the traffic without the user's knowledge.

Certificate pinning bypasses this by hardcoding a trust anchor:

- The client is configured to accept **only** a specific certificate (by its fingerprint/hash), or a specific public key (by its SubjectPublicKeyInfo DER hash, known as a **public key pin**).
- During the TLS handshake, the client verifies that the server's certificate matches the pinned value. If it does not, the connection is aborted.

Pins can be distributed via:

1. **Hardcoding** in the application source code.
2. **HTTP Public Key Pin (HPKP) headers** in the `Public-Key-Pins` response header (historically supported by browsers, now deprecated).

## Example

A server operator can generate a dedicated key pair and pin the corresponding public key. Even if a CA is compromised and issues a fraudulent certificate for that domain, the pinned client will reject it because the certificate's public key does not match the pin.

## Why It Was Deprecated

Certificate pinning was largely abandoned (e.g., HPKP was removed from Chrome in 2018) for several reasons:

- **Operational risk**: If a pinned certificate expires or is misconfigured, the service becomes completely inaccessible until the pin is updated.
- **CA compromise is rare but possible**: A flawed pin does not address the fundamental problem; it merely shifts trust from the CA ecosystem to a single certificate/key.
- **Recovery is painful**: Incorrectly pinned certificates or lost keys meant permanent loss of service until all clients were updated.

## Modern Alternatives

- **Certificate Transparency (CT)**: A public log of all issued certificates enables rapid detection of fraudulent certificates.
- **Expect-CT headers** and **Certificate Authority Authorization (CAA)** records provide complementary protections.

These mechanisms retain the flexibility of the CA model while adding monitoring and deterrence, avoiding the brittleness of hard-coded pins.
