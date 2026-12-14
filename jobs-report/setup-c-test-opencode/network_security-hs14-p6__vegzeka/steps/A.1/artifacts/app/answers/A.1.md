# Question A.1 — Perfect Forward Secrecy in TLS

## Principle

**Perfect Forward Secrecy (PFS)** is a security property of key-exchange protocols according to which the compromise of a party's long-term secret key does **not** allow an attacker to recover the session keys used in past communications. In other words, each TLS session derives an independent, ephemeral secret so that even if the server's (or client's) long-term private key (e.g., the RSA or ECDSA private key used for certificate authentication) is later stolen, all previously recorded sessions remain confidential.

## How PFS is Achieved in TLS

In traditional TLS key exchange (e.g., RSA key transport in TLS 1.2 and earlier), the client generates a premaster secret, encrypts it with the server's long-term public key, and sends it to the server. The server decrypts it with its long-term private key. If that private key is later compromised, **every recorded session** can be decrypted because the attacker can recover the premaster secret from the traffic and derive the session keys.

PFS breaks this chain of compromise by ensuring the long-term key is used **only for authentication** and **not for key transport**. This is done in practice by employing an **ephemeral Diffie–Hellman** key exchange:

1. **Ephemeral Diffie–Hellman (DHE or ECDHE).** Both parties generate fresh, random ephemeral key pairs for each session:
   - The server generates ephemeral private key $d_s$ and computes the ephemeral public key $Y_s = g^{d_s} \pmod{p}$ (or $Y_s = d_s \cdot G$ for ECDHE over an elliptic curve).
   - The client generates ephemeral private key $d_c$ and computes $Y_c = g^{d_c} \pmod{p}$.

2. **Shared secret derivation.** Each side computes the shared premaster secret as:

   $$S = Y_c^{d_s} = Y_s^{d_c} = g^{d_s d_c} \pmod{p}$$

   Both sides arrive at the same value without transmitting it.

3. **Authentication via signature.** The server (and optionally the client) signs the ephemeral public value(s) with their long-term private key, proving their identity. The long-term key is thus only used to sign, not to encrypt or derive the session keys.

4. **Discarding ephemeral keys.** After the session completes, the ephemeral private keys $d_s$ and $d_c$ are destroyed. Since the shared secret $S = g^{d_s d_c}$ depends on both ephemeral values, an attacker who later learns the server's long-term private key cannot reconstruct $S$ — doing so would require solving the **Diffie–Hellman problem** (or the **elliptic-curve Diffie–Hellman problem**) for the specific session, which is assumed to be computationally infeasible.

## Formal Intuition

Suppose a passive adversary records all ciphertexts and later obtains the server's long-term private key $K_{priv}$. In a PFS-enabled session:

- The adversary observes only the ephemeral public keys $Y_s$ and $Y_c$ and the ciphertext encrypted under the session key derived from $S$.
- Without knowledge of $d_s$ or $d_c$, recovering $S$ requires computing $g^{d_s d_c}$ from $g^{d_s}$ and $g^{d_c}$ — the **computational Diffie–Hellman (CDH) problem**.
- Under the standard cryptographic assumption that CDH is intractable, the adversary gains **no information** about past session keys from the long-term key alone.

## Common TLS Cipher Suites Supporting PFS

- `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256`
- `TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384`
- `TLS_DHE_RSA_WITH_AES_128_GCM_SHA256`
- `TLS_AES_128_GCM_SHA256` (TLS 1.3 default, always uses ephemeral key exchange)

In **TLS 1.3**, all key exchange mechanisms are inherently ephemeral (PFS is mandatory), and RSA key transport is removed entirely.
