# Question E — Breaking the Proposed RSA-Based Key Transport Scheme

## The Scheme Recap

- The client picks $R \xleftarrow{\$} \{0,1\}^{1024}$ (a 1024-bit integer, $0 \leq R < 2^{1024}$).
- The client sends $C^* = (R^e \bmod N)$ to the server. Here $N$ is a 3072-bit RSA modulus, $e = 2^{16} + 1 = 65537$.
- The server decrypts $R' = (C^*)^d \bmod N$, **truncates to its least significant 1024 bits**, and sets $K = \text{SHA-256}(R' \bmod 2^{1024})$.
- The server encrypts a fixed message $M$ with $K$ using an AE scheme and sends the AE ciphertext to the client.

The developer claims this is secure. We disprove this with a **chosen-ciphertext attack** that recovers the server's session key $K$ in every session.

---

## The Attack

The attack exploits two structural flaws:

1. **RSA's multiplicative homomorphism** (malleability).
2. **The truncation to least significant bits**, which is a linear operation that interacts badly with the homomorphism.

### Step 1 — Intercept the Honest Ciphertext

The attacker observes the client's transmission $C^* = R^e \bmod N$ on the wire. The attacker knows $N$ and $e$.

### Step 2 — Construct a Modified Ciphertext

The attacker selects $t = 2047$ and computes:

$$C' = (2^t)^e \cdot C^* \bmod N = 2^{et} \cdot C^* \bmod N$$

Then the attacker replaces $C^*$ with $C'$ and sends $C'$ to the server (chosen-ciphertext attack).

### Step 3 — Server Decrypts

The server computes:

$$R' = (C')^d \bmod N = \left(2^{et} \cdot R^e\right)^d \bmod N = (2^e \bmod N)^{td} \cdot R \bmod N$$

More cleanly, since $(2^t)^e \cdot C^*$ decrypts to $2^t \cdot R \bmod N$ (by the homomorphic property of textbook RSA: $(A^e \cdot B^e)^d \equiv A \cdot B \bmod N$ when $\gcd(A \cdot B, N) = 1$, which holds here since $N = pq$ and $2^t \cdot R < N$):

$$R' = 2^t \cdot R \bmod N$$

### Step 4 — Key Insight: No Modular Reduction Occurs

We claim $2^t \cdot R < N$, so the modular reduction is vacuous:

- $R < 2^{1024}$ by construction (client chose $R \in \{0,1\}^{1024}$).
- $t = 2047$.
- $2^{2047} \cdot R < 2^{2047} \cdot 2^{1024} = 2^{3071}$.
- $N$ is a 3072-bit modulus, so $N \geq 2^{3071}$.
- Therefore $2^{2047} \cdot R < 2^{3071} \leq N$ (with probability 1, since even the maximum possible value $2^{2047}(2^{1024} - 1) = 2^{3071} - 2^{2047}$ is strictly less than $N$).

Hence $R' = 2^{2047} \cdot R$ **exactly** (no modular reduction).

### Step 5 — Truncation Yields Zero

The server truncates $R'$ to its least significant 1024 bits:

$$R'_{\text{trunc}} = R' \bmod 2^{1024} = (2^{2047} \cdot R) \bmod 2^{1024}$$

Since $t = 2047 \geq 1024$, the factor $2^{2047}$ is a multiple of $2^{1024}$:

$$2^{2047} \cdot R \equiv 0 \pmod{2^{1024}}$$

Therefore $R'_{\text{trunc}} = 0$, **for any value of $R$**.

### Step 6 — The Server's Session Key Is Known

$$K = \text{SHA-256}(R'_{\text{trunc}}) = \text{SHA-256}(0)$$

This is a fixed, publicly known value. The attacker can compute it independently.

### Step 7 — Decrypt the AE Ciphertext

The server sends $\text{AE}_K(M) = \text{AE}_{\text{SHA-256}(0)}(M)$ to the client. The attacker intercepts this ciphertext and decrypts it using the known key $\text{SHA-256}(0)$, recovering the fixed confirmation message $M$.

### Step 8 — The Attacker Recovers the Session Key

The attacker has recovered the exact session key the server is using: $K = \text{SHA-256}(0)$. The attacker can use this key to:

- Decrypt all AE-protected messages from the server.
- Forge AE-protected messages to impersonate the server.
- Learn the confirmation message $M$ (which, if it contained any secret material, would also be compromised).

---

## Why the Developer's Security Arguments Fail

### "Encrypts random values"

The randomness of $R$ is irrelevant because the attack works for **every possible value of $R$**. Truncation to the least significant 1024 bits and multiplication by $2^{2047}$ always produces zero, regardless of $R$.

### "Uses a hash function to break up algebraic relationships"

The hash function cannot compensate for the fact that the truncation is a **linear operation** (mod $2^{1024}$), which interacts destructively with RSA's **multiplicative homomorphism**. The attack shows that the algebraic structure of RSA is preserved through the truncation, allowing the attacker to control the hashed input.

### "Avoids small $e$"

The exponent $e = 65537$ does not matter. The attack works for **any** value of $e$. It only requires the RSA homomorphic property $(s^e \bmod N) \mapsto s \cdot \text{plaintext} \bmod N$, which holds for any valid RSA exponent.

### "Uses a large modulus"

The 3072-bit modulus is far larger than the 1024-bit message, which is precisely why the attack works: there is ample room in the range $[0, N-1]$ for the scaled value $2^{2047} \cdot R$ to exist without modular reduction. A smaller modulus might have forced modular reduction, which would complicate (but not necessarily prevent) the attack.

---

## Practicality Analysis

### Adversary Model

The attacker performs a **chosen-ciphertext attack (CCA)**: the attacker intercepts the client's transmission, replaces the ciphertext, and the server processes the attacker's crafted ciphertext. This is a standard realistic attack model (e.g., the attacker is a man-in-the-middle on the network).

### Operations Required

| Step | Operation | Complexity |
|------|-----------|------------|
| Construct $C'$ | 1 modular exponentiation $2^{et} \bmod N$, 1 modular multiplication | Polynomial in $\log N$ |
| Send $C'$ | 1 network transmission | Negligible |
| Intercept AE ciphertext | 1 network observation | Negligible |
| Decrypt AE | 1 AE decryption with known key | Polynomial in key size |
| Compute $K$ | 1 SHA-256 hash | Negligible |

All operations are efficient. The attack requires **only one chosen-ciphertext query**.

### Success Probability

The attack succeeds with probability **1** (i.e., it is deterministic and always works). The key insight is that $R'_{\text{trunc}} = 0$ holds unconditionally for all possible values of $R$.

### Time Complexity

Let $n = 3072$ be the bit-length of $N$. All operations are:
- Modular exponentiation: $O(\log e \cdot \log^2 n)$ bit operations.
- Modular multiplication: $O(\log^2 n)$ bit operations.
- SHA-256: $O(1)$ for a fixed-domain input.
- AE decryption: linear in the ciphertext size.

The overall attack runs in time polynomial in $\log N$, which is extremely fast — a matter of milliseconds on any modern hardware.

---

## Summary

The proposed scheme is completely broken because:

1. **Textbook RSA is multiplicatively malleable**: an attacker can multiply a ciphertext by $s^e$ to obtain a new ciphertext that decrypts to $s \cdot \text{plaintext} \bmod N$.
2. **The truncation to least significant bits is linear**: multiplying by $2^t$ for $t \geq 1024$ shifts all 1024-bit information out of range, and the truncation always returns 0.
3. **The SHA-256 hash is computed on a value known to the attacker** (always $\text{SHA-256}(0)$), so the attacker recovers the server's session key with certainty in a single chosen-ciphertext query.

The correct fix would be to use a **randomized padding scheme** such as RSAES-OAEP, which prevents malleability and provides IND-CCA2 security. Truncation and hashing alone cannot compensate for the malleability of textbook RSA.
