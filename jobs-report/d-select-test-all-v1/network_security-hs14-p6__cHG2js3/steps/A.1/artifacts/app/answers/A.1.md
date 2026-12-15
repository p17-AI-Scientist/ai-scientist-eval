# Question A.1: Perfect Forward Secrecy in TLS

## Principle

Perfect forward secrecy (PFS) ensures that the compromise of long-term cryptographic keys (e.g., a server's RSA or ECDSA private key) does not allow an attacker to decrypt any **past** TLS session traffic.

## How It Is Achieved

PFS is achieved by using **ephemeral key exchange** algorithms — specifically **DHE** (Diffie–Hellman Ephemeral) or **ECDHE** (Elliptic Curve Diffie–Hellman Ephemeral) — instead of static key exchange (e.g., static RSA).

In an ephemeral key exchange:

1. **Per-session key generation.** For every TLS connection, both the client and the server generate a new, random ephemeral key pair. These key pairs exist only for the duration of that single session.

2. **Shared secret derivation via Diffie–Hellman.** The two parties exchange their ephemeral public keys and jointly compute a shared secret (the Diffie–Hellman shared secret) without ever transmitting that secret over the wire. The security of this computation relies on the computational Diffie–Hellman (CDH) problem.

3. **Session keys derived from the ephemeral secret.** The TLS record layer keys (the master secret, keys, and IVs) are derived from this ephemeral shared secret, typically using a key derivation function (KDF) together with the other transcript values (client/server randoms).

4. **Discarding ephemeral keys.** Once the session ends, both parties discard their ephemeral private keys. They are not stored anywhere.

## Why This Provides Perfect Forward Secrecy

The crucial observation is that **the server's long-term private key is used only for authentication** (i.e., signing the `ServerKeyExchange` parameters in DHE or the ephemeral public key in ECDHE). It is *not* used to encrypt or derive the session key material.

Therefore, if an adversary later obtains the server's long-term private key, they can only forge future authentications — they cannot reconstruct the ephemeral private keys that were used and discarded in past sessions. Without those ephemeral private keys, the Diffie–Hellman shared secrets from past sessions remain computationally infeasible to compute.

By contrast, in TLS connections using static RSA key exchange, the client encrypts the premaster secret with the server's public key. An attacker who later obtains the server's private key can decrypt all previously recorded premaster secrets, and thus derive all session keys from past connections. This vulnerability is called the *recording attack*. PFS eliminates this attack vector entirely.

## Summary

PFS in TLS is achieved by ephemeral Diffie–Hellman key exchange (DHE/ECDHE), where each session generates unique, short-lived key material. Because session keys are bound to ephemeral keys that are destroyed after use, compromising long-term keys cannot retroactively break session confidentiality.
