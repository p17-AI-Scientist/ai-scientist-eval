# Question A.1: Perfect Forward Secrecy in TLS

## Principle

Perfect Forward Secrecy (PFS) ensures that the compromise of a server's long-term cryptographic key (e.g., its RSA or ECDSA private key used for authentication) does not allow an adversary to decrypt any past or future TLS sessions established by that server.

## Mechanism

PFS is achieved by using **ephemeral key exchange** in the TLS handshake. Specifically:

1. **Ephemeral Diffie–Hellman (DHE or ECDHE):** Instead of using the server's long-term key to directly encrypt the premaster secret (as in static RSA key exchange), both parties contribute a fresh, one-time-use (ephemeral) key pair to a Diffie–Hellman key agreement. The server's long-term key is used solely for *signing* the ephemeral DH parameters (in DHE) or the ECDH public value (in ECDHE), thereby authenticating the exchange without encrypting the key exchange material.

2. **Key independence:** Each TLS session generates a new ephemeral key pair. The resulting premaster secret (and consequently all derived session keys) is computed independently per session and is never transmitted over the wire. After the session concludes, the ephemeral private key is discarded and cannot be recovered.

## Why This Yields PFS

Formally, let:

- $K_{\text{long}}$ be the server's long-term private key.
- $(d_i, D_i)$ be the ephemeral private/public key pair generated for session $i$.
- The premaster secret for session $i$ be $P_i = \text{DH}(d_i, D_{\text{client}})$, derived from the ephemeral DH computation.

The security guarantee is that even if an adversary obtains $K_{\text{long}}$ at some arbitrary time $t$, they can compute $P_j$ for any session $j$ established *after* $t$ only if the adversary also observed and stored all of that session's transcript *and* can solve the underlying hard problem (Computational Diffie–Hellman for DHE, or Elliptic Curve Diffie–Hellman for ECDHE). For sessions established *before* $t$, the adversary lacks $d_j$ (the ephemeral private key), which has already been securely erased. Since $P_j$ is never transmitted and cannot be recomputed from $D_j$ alone without $d_j$, the session keys derived from $P_j$ remain secure.

In contrast, in a non-PFS key exchange (e.g., static RSA key transport), the premaster secret is encrypted under the server's long-term public key and transmitted directly. An adversary who later obtains $K_{\text{long}}$ can decrypt all recorded session transcripts retroactively. PFS eliminates this vulnerability entirely.

## Conclusion

Perfect forward secrecy is achieved in TLS by performing an ephemeral Diffie–Hellman key exchange (DHE or ECDHE) in which each session uses freshly generated, short-lived key material, and the server's long-term key is used only for authentication via digital signature. This decouples key agreement from key authentication, ensuring that the disclosure of long-term keys compromises neither past nor future session secrecy.
