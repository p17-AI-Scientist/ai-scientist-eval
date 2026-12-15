# Question F — Minimally Invasive Fix to the Protocol

## Problem Recap

The developer's scheme is broken because **textbook RSA is multiplicatively homomorphic**, allowing an attacker to craft $C_t = 2^{et} \cdot C^* \bmod N$ and exploit the server's deterministic AE confirmation oracle to recover $R$ bit-by-bit.

The fundamental vulnerability is that textbook RSA is **deterministic** and **malleable** — it does not satisfy even IND-CPA security.

## The Fix: Replace Textbook RSA with RSA-OAEP

The minimally invasive modification is to replace the textbook RSA encryption and decryption with **RSA-OAEP** (Optimal Asymmetric Encryption Padding), a standard randomized encoding scheme that achieves IND-CCA2 security in the random oracle model.

### Modified Protocol

1. **Client:**
   - Selects $R \xleftarrow{\$} \{0, 1\}^{1024}$ uniformly at random.
   - Instead of computing $C = R^e \bmod N$, the client computes $C = \text{RSA-OAEP.Enc}_{(N, e)}(R)$, which internally:
     1. Applies a random padding algorithm (OAEP) to $R$, producing a padded message of length $1024$ bits with random values embedded throughout.
     2. Encrypts the padded message using RSA exponentiation modulo $N$.
   - Sends $C$ to the server over the network.

2. **Server:**
   - Receives ciphertext $C$.
   - Decrypts using $\text{RSA-OAEP.Dec}_{(N, d)}(C)$ to recover $R$ (or outputs $\bot$ if the padding is invalid).
   - Sets $K = \text{SHA-256}(R)$.
   - Proceeds as before: sends $AE.\text{Encrypt}(K, m_{\text{fixed}})$ back to the client.

3. **Client:**
   - Verifies the AE decryption.
   - Uses $K$ for subsequent communication.

No other changes are needed: the hash function, the AE scheme, and the overall structure remain identical.

### Why This Fix Works

The OAEP padding scheme works as follows (informally):

- **Encoding (Encapsulate):** Given $R \in \{0, 1\}^{1024}$ and a random string $r \in \{0, 1\}^{1024}$, compute:

  $$M = R \parallel 0^{\dots} \oplus G(r) \quad \text{and} \quad r \oplus H(R \parallel 0^{\dots} \oplus G(r)),$$

  where $G$ and $H$ are domain-separated hash functions. This produces a padded 1024-bit string that is then treated as an integer modulo $N$ and exponentiated.

- **Decoding (Decapsulate):** Given $M'$, the inverse transform recovers $r$ and then $R$. If the result is not well-formed, output $\bot$.

The critical property: **RSA-OAEP is IND-CCA2-secure in the random oracle model** (Bellare and Rogaway, 1994). This means:

- The encryption is randomized, so the same $R$ produces different ciphertexts each time. The attacker cannot reproduce the challenge ciphertext by re-encrypting a candidate $R$.
- The padding structure prevents the attacker from crafting valid ciphertexts with predictable algebraic structure. In particular, $2^{et} \cdot C^* \bmod N$ decrypts to a **garbled, padded** value under OAEP — not to $2^t \cdot R$ — and the OAEP decoding will fail on the shifted value (or produce a completely unrelated output), preventing the attacker from gaining any information about the bits of $R$.

### Why the Previous Attack No Longer Works

In the original attack, the server's decryption of $C_t = 2^{et} \cdot C^* \bmod N$ yielded $2^t \cdot R$ (without modular reduction) because textbook RSA is homomorphic. Under RSA-OAEP:

1. The ciphertext $C^*$ no longer has a clean multiplicative structure — it is the RSA encryption of a padded, randomized $R$.
2. Even if the attacker computes $C_t = 2^{et} \cdot C^* \bmod N$, the decryption yields $(2^t \cdot M_{\text{padded}}) \bmod N$ where $M_{\text{padded}}$ is the OAEP-encoded $R$. There is no algebraic relationship between $M_{\text{padded}}$ and $R$ that the attacker can exploit.
3. The resulting plaintext, if it decodes at all, will be completely unrelated to $R$ and will not help the attacker recover any bits of $R$.

### Why This Is Minimally Invasive

| Aspect | Original | Modified |
|--------|----------|----------|
| RSA primitive | Textbook RSA ($C = R^e \bmod N$) | RSA-OAEP |
| Modulus size | 3072-bit | 3072-bit (unchanged) |
| Public exponent | $e = 65537$ | $e = 65537$ (unchanged) |
| Random value size | 1024-bit | 1024-bit (unchanged) |
| Hash function | SHA-256 | SHA-256 (unchanged) |
| AE scheme | As before | As before (unchanged) |
| Message confirmation | AE-encrypted fixed message | As before (unchanged) |
| Protocol structure | Client sends RSA ciphertext; server confirms | Client sends RSA-OAEP ciphertext; server confirms (unchanged) |

The only change is the encryption/decoding algorithm. This is the standard, industry-recommended approach (NIST SP 800-56B, PKCS#1 v2.2, IETF RFC 8017).

### Alternative Fix (Equally Valid)

An alternative minimally invasive fix is to replace the RSA scheme entirely with a generic **hybrid encryption** scheme:

1. The client generates a random AES-256 key $K$.
2. The client sends $K$ encrypted under the server's RSA-OAEP public key (or better, uses a KEM like RSA-KEM or a post-quantum KEM).
3. The client sends the rest of the data encrypted with AES-GCM under $K$.

However, since the protocol already hashes $R$ through SHA-256 to derive $K$, the simplest fix is just to use RSA-OAEP for the RSA step, as described above.

---

## Summary

Replace textbook RSA with **RSA-OAEP**. This single change makes the encryption IND-CCA2-secure, prevents the multiplicative homomorphism attack, and invalidates the bit-by-bit key recovery — while leaving all other protocol components (modulus, hash function, AE scheme, message confirmation) unchanged.
