# Problem 3 — Question E: Practical Attack on the Proposed Key-Transport Scheme

## Summary of the Scheme

- The client picks $R \xleftarrow{\$} \{0, 1\}^{1024}$ (a 1024-bit random integer).
- The client computes the RSA ciphertext $C^* = (R^e \bmod N)$ where $N$ is a 3072-bit modulus and $e = 2^{16} + 1 = 65537$.
- The client sends $C^*$ to the server.
- The server computes $R' = (C^*)^d \bmod N = R$ (since $R < 2^{1024} \ll N$), truncates $R'$ to its least significant 1024 bits (which is $R$ itself), and derives $K = \mathsf{SHA\text{-}256}(R)$.
- The server then sends $\mathsf{AE}_{K}(M_{\mathsf{fixed}})$ back to the client, where $\mathsf{AE}$ is an authenticated encryption scheme (such as AES-GCM). The nonce is transmitted in the clear as part of the ciphertext.
- The key $K$ is also used to protect all subsequent client–server communications.

The developer claims the scheme is secure because it uses "random values," a "hash function," a "large modulus," and "avoids small $e$."

## The Attack

### Overview

The attack exploits two fundamental vulnerabilities:
1. **Malleability of textbook RSA**: Given $C^* = R^e \bmod N$, an adversary can compute related valid ciphertexts without knowing $R$.
2. **Information leakage via the truncation-then-hash construction**: The server's response $\mathsf{AE}_{K'}(M_{\mathsf{fixed}})$ acts as an oracle that allows the attacker to verify candidate values of $K' = \mathsf{SHA\text{-}256}(\text{truncated}(R'))$, enabling bit-by-bit recovery of $R$ from $R$.

### Step 1: Malleability of the RSA Ciphertext

Because textbook RSA is homomorphic, the attacker can modify $C^*$ by multiplying it by any $s^e \bmod N$. Given $C^* = R^e \bmod N$, the attacker constructs:

$$C' = s^e \cdot C^* \bmod N = (sR)^e \bmod N$$

for any chosen integer $s$. The server will decrypt this to $R' = (C')^d \bmod N = sR \bmod N$.

### Step 2: The Key Observation — Truncation Depends on Bit Patterns

The server truncates $R'$ to its least significant 1024 bits before hashing. This truncation creates a **side channel**: for suitably chosen $s$, the truncated value depends only on a small number of low-order bits of $R$, and the attacker can **verify** candidate keys using the AE oracle.

The attacker chooses $s = 2^t$ for various values of $t$. Then:

$$R' = 2^t \cdot R \bmod N$$

For $t \leq 1023$, we have $2^t \cdot R < 2^t \cdot 2^{1024} = 2^{t+1024} \leq 2^{2047} < N$ (since $N \approx 2^{3071}$). Therefore, no modular reduction occurs during decryption, and:

$$R' = 2^t \cdot R \quad \text{(exactly, as an integer).}$$

The truncation to 1024 bits then gives:

$$R' \bmod 2^{1024} = (2^t \cdot R) \bmod 2^{1024} = 2^t \cdot (R \bmod 2^{1024 - t}).$$

Equivalently, setting $b = 1024 - t$ (so $1 \leq b \leq 1023$), the truncated value is:

$$2^{1024-b} \cdot (R \bmod 2^b).$$

There are exactly $2^b$ possible values of this truncated result, one for each possible value of $R \bmod 2^b$. Since $\mathsf{SHA\text{-}256}$ is assumed to produce distinct outputs for distinct inputs, each possible value of $R \bmod 2^b$ yields a distinct session key candidate.

### Step 3: The AE Oracle Enables Verification

The attacker does **not** directly observe the truncated value or $K'$. However, the server sends $\mathsf{AE}_{K'}(M_{\mathsf{fixed}})$, which (in standard AE schemes like AES-GCM or ChaCha20-Poly1305) includes the nonce in the clear as part of the transmitted ciphertext. The attacker knows:

- The fixed message $M_{\mathsf{fixed}}$.
- The nonce from the server's response.
- A candidate key $K'_{\mathsf{cand}}$.

Therefore, the attacker can encrypt $\mathsf{AE}(K'_{\mathsf{cand}}, M_{\mathsf{fixed}})$ with the same nonce and compare the resulting ciphertext and authentication tag with the server's response. A match confirms $K' = K'_{\mathsf{cand}}$.

This turns the server's AE response into a **verification oracle**: for the ciphertext $C'$ sent by the attacker, the server implicitly "answers" which of the attacker's candidate keys is correct.

### Step 4: Bit-by-Bit Recovery of $R$

The attacker proceeds in $1023$ rounds, recovering the bits of $R$ from least significant to most significant. In round $b$ (for $b = 1, 2, \dots, 1023$):

1. The attacker sets $t = 1024 - b$ and computes the modified ciphertext:
   $$C' = (2^t)^e \cdot C^* \bmod N = 2^{et} \cdot C^* \bmod N.$$
   (This is exactly the form hinted at in the problem.)

2. The attacker sends $C'$ to the server and receives $\mathsf{AE}(K', M_{\mathsf{fixed}})$.

3. The truncated value is $2^{1024-b} \cdot (R \bmod 2^b)$. There are $2^b$ possible values of $R \bmod 2^b$. However, the attacker already knows $R \bmod 2^{b-1}$ from the previous round. Of the $2^b$ candidates for $R \bmod 2^b$, exactly **two** are consistent with the previously known lower $b-1$ bits.

4. The attacker tries both candidates:
   - Compute $K'_{\mathsf{cand}, 0} = \mathsf{SHA\text{-}256}(2^{1024-b} \cdot r)$ where $r$ is the lower candidate.
   - Compute $K'_{\mathsf{cand}, 1} = \mathsf{SHA\text{-}256}(2^{1024-b} \cdot (r + 2^{b-1}))$ where $r + 2^{b-1}$ is the upper candidate.
   - Encrypt $\mathsf{AE}(K'_{\mathsf{cand}, 0}, M_{\mathsf{fixed}})$ and $\mathsf{AE}(K'_{\mathsf{cand}, 1}, M_{\mathsf{fixed}})$ with the server's nonce.
   - The matching AE ciphertext reveals which candidate is correct.

5. The attacker now knows $R \bmod 2^b$, i.e., one additional bit of $R$.

After $1023$ rounds, the attacker knows $R \bmod 2^{1023}$, i.e., the 1023 least significant bits of $R$.

### Step 5: Recovering the Final Bit Using the Original Session

The attacker still needs the most significant bit of $R$ (bit 1023). However, the attacker **already** has the original session's AE ciphertext $\mathsf{AE}(K, M_{\mathsf{fixed}})$ (which the server sent after the client's original $C^*$). The attacker now has two candidates for $R$:
- $R_0 = r$ (where $r = R \bmod 2^{1023}$, the lower candidate).
- $R_1 = r + 2^{1023}$ (the upper candidate, with MSB = 1).

The attacker computes:
- $\mathsf{AE}(\mathsf{SHA\text{-}256}(R_0), M_{\mathsf{fixed}})$ using the original session's nonce.
- $\mathsf{AE}(\mathsf{SHA\text{-}256}(R_1), M_{\mathsf{fixed}})$ using the same nonce.

The matching one reveals the correct $R$. The attacker then computes:

$$K = \mathsf{SHA\text{-}256}(R)$$

and knows the session key completely. The attacker can decrypt **all** subsequent client–server communications protected by $K$.

## Attack Summary

| Parameter | Value |
|---|---|
| Number of server queries | 1023 |
| AE encryptions per query | 2 |
| Total AE encryptions | 2048 |
| Total AE encryptions (final step) | 2 |
| Total computational work | Negligible |
| Time complexity | $O(1024 \cdot 2) = O(2048)$ rounds |

## Why the Attack Works

1. **Textbook RSA is deterministic and malleable**: The attacker can compute $2^{et} \cdot C^* \bmod N$ without knowing $R$. This is a fundamental property of the RSA trapdoor permutation.

2. **The truncation is a leaky side channel**: The truncation to 1024 bits makes the key depend only on $R \bmod 2^{1024-t}$ for the modified ciphertext with shift $t$. The attacker exploits this by choosing $t$ values that make the truncated value depend on progressively more bits of $R$.

3. **The AE response is a verification oracle**: Even though the session key is hashed and the message is authenticated, the attacker can verify candidate keys against the AE ciphertext+tag, as long as the nonce is transmitted in the clear (standard practice in AE schemes).

4. **The hash function does not help**: The developer believes the hash function "breaks up algebraic relationships." But the hash is applied *after* truncation, and the attacker works around the hash by trying candidate keys (only 2 per round) rather than trying to compute the hash directly. The hash is a **one-way function**, not a shield against chosen-ciphertext attacks.

5. **IND-CCA violation**: This attack is an adaptive chosen-ciphertext attack. The adversary queries a decryption oracle (the server) on ciphertexts related to $C^*$, and the responses reveal enough information to recover the plaintext and the session key. A scheme that is IND-CCA secure would not leak any such information from modified ciphertexts.

## Practicality

This attack is **highly practical**:
- **Only 1023 round-trips** to the server are needed.
- Each round involves a single modular multiplication ($2^{et} \cdot C^* \bmod N$) and a modular exponentiation (to compute $2^{et}$ if not precomputed).
- Each round requires **2 authenticated encryptions** for key verification, which is computationally trivial.
- The total wall-clock time depends only on network latency, not on the key size or factoring difficulty.
- Even on a slow network, the attack can be completed in seconds to minutes.

## Conclusion

The developer's scheme is **not secure**. Textbook RSA's malleability, combined with the truncation-then-hash construction and the server's AE verification oracle, allows an attacker to recover the full 1024-bit value of $R$ (and hence the 256-bit session key $K$) with just 1023 chosen-ciphertext queries. The use of SHA-256, a large modulus, and $e = 65537$ do not provide any protection against this attack. The fundamental fix would be to use a properly randomized, IND-CCA-secure encryption scheme (such as RSA-OAEP) instead of textbook RSA, and to never construct keys from decrypted plaintexts in a protocol that exposes an AE oracle.
