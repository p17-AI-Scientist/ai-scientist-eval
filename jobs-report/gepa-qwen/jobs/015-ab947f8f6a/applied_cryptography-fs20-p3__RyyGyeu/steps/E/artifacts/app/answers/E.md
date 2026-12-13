# Problem 3E — Chosen-Ciphertext Attack on Textbook RSA Key Transport

## The Vulnerability

The developer's scheme is **completely broken** by a trivial multiplicative malleability attack on textbook RSA. The attack recovers the session key $K$ for *every* session without any secret knowledge, and with negligible computation.

---

## 1. Attack Description

The attacker (acting as a man-in-the-middle on the network) intercepts the RSA ciphertext $C^*$ sent by the client in a target session:

\[
C^* \;=\; (R^*)^{\,e} \bmod N,
\]

where $R^* \in \{0, 1\}^{1024}$ is the client's random value.

The attacker then:

1. **Crafts a modified ciphertext:** Choose $t = 1024$ and compute

   \[
   C' \;=\; (2^t)^{\,e} \cdot C^* \bmod N \;=\; 2^{\,et} \cdot C^* \bmod N.
   \]

   Since textbook RSA is multiplicatively homomorphic, this is equivalent to:

   \[
   C' \;=\; \big(2^t\big)^{\,e} \cdot \big(R^*\big)^{\,e} \bmod N \;=\; \big(2^t \cdot R^*\big)^{\,e} \bmod N \;=\; \mathsf{Enc}(2^t \cdot R^*).
   \]

2. **Sends $C'$ to the server** (replacing $C^*$).

3. The server decrypts using textbook RSA:

   \[
   R'' \;=\; (C')^{\,d} \bmod N \;=\; 2^t \cdot R^* \bmod N.
   \]

4. The server truncates $R''$ to its least significant 1024 bits and computes the session key:

   \[
   K' \;=\; \text{SHA-256}\big(R'' \bmod 2^{1024}\big).
   \]

5. The server sends back the AE-encrypted fixed message using key $K'$. The attacker **computes $K' = \text{SHA-256}(0)$ independently** and uses it to decrypt the confirmation message and all subsequent AE-protected traffic.

---

## 2. Why the Attack Works

The critical mathematical observation is that for $t = 1024$:

- $R^*$ is a 1024-bit integer, so $0 \leq R^* < 2^{1024}$.
- Therefore, $2^{1024} \cdot R^* < 2^{1024} \cdot 2^{1024} = 2^{2048}$.
- The RSA modulus $N$ is a **3072-bit** number, so $N \geq 2^{3071}$.
- Since $2^{2048} < 2^{3071} \leq N$, we have $2^{1024} \cdot R^* < N$.

This means the modular reduction in the decryption step is **ineffective**:

\[
R'' \;=\; 2^{1024} \cdot R^* \bmod N \;=\; 2^{1024} \cdot R^* \quad\text{(no wrap-around occurs)}.
\]

Now, $R'' = 2^{1024} \cdot R^*$ is a multiple of $2^{1024}$. When the server truncates to the least significant 1024 bits:

\[
R'' \bmod 2^{1024} \;=\; 0.
\]

Therefore, the server's computed session key is:

\[
K' \;=\; \text{SHA-256}(0),
\]

which is a **fixed, publicly computable constant** that the attacker knows without any interaction with the server. The attacker computes it once:

\[
K_{\text{attacker}} \;=\; \text{SHA-256}\big(0^{1024}\big) \;=\; \text{SHA-256}\big(0\big).
\]

This key $K_{\text{attacker}}$ is identical to the server's key $K'$ for **every** possible value of $R^*$, every session, and every $t = 1024$.

---

## 3. Efficiency Analysis

The attack is **extremely efficient**:

| Step | Operation | Complexity |
|---|---|---|
| Compute $(2^{1024})^e \bmod N$ | Modular exponentiation with exponent $e = 65537 = 2^{16} + 1$ | 16 modular squarings + 1 modular multiplication; $O(16 \cdot 3072^{\log_2 3})$ bit operations |
| Compute $C' = (2^{et} \bmod N) \cdot C^* \bmod N$ | One modular multiplication | $O(3072^{\log_2 3})$ bit operations |
| Compute $K_{\text{attacker}} = \text{SHA-256}(0)$ | SHA-256 on 128-byte input | Negligible |
| Decrypt server's response | AE decryption with known key | $O(\text{message length})$ |

**Total computational cost:** Approximately 17 modular squarings and 2 modular multiplications on 3072-bit integers. On a modern CPU, this takes **microseconds** — essentially instant.

No oracle queries are required, and the attack succeeds for **every session** after a one-time precomputation of $(2^{1024})^e \bmod N$.

---

## 4. Why the Developer's Defenses Fail

Each of the developer's stated justifications is irrelevant to this attack:

| Developer's Defense | Why It Fails |
|---|---|
| **"Avoids small $e$"** | The attack does not exploit a small $e$; it exploits the multiplicative homomorphism, which holds for **any** $e$. Even $e = 65537$ is fully vulnerable. |
| **"Uses a hash function to break up algebraic relationships"** | The hash is applied **after** RSA decryption and truncation. The attacker manipulates the RSA plaintext (multiplying $R^*$ by $2^{1024}$), not the hash output. The hash receives the truncated zero value and produces a predictable output. |
| **"Encrypts random values"** | The random value $R^*$ is precisely what gets manipulated. The attack works regardless of $R^*$'s value or distribution. |
| **"Large modulus (3072-bit)"** | The 3072-bit modulus ensures that $2^{1024} \cdot R^* < N$ (since $R^* < 2^{1024}$), which is essential for the attack. A smaller modulus where $2^{1024} \cdot R^* \geq N$ would actually *weaken* the attack. The modulus size is **not** the bottleneck here. |

---

## 5. The Root Cause

The fundamental flaw is using **textbook RSA without any padding or encoding scheme**. Textbook RSA is multiplicatively homomorphic:

\[
\mathsf{Enc}(m_1) \cdot \mathsf{Enc}(m_2) \bmod N \;=\; \mathsf{Enc}(m_1 \cdot m_2) \bmod N.
\]

This allows an attacker to transform any ciphertext $C^* = \mathsf{Enc}(R^*)$ into $\mathsf{Enc}(2^t \cdot R^*)$ for any chosen $t$. Combined with the server's practice of truncating the decrypted value and hashing only the low-order bits, the attacker can force the truncated result to be all zeros (or any other value of their choosing) by selecting an appropriate $t$.

This is exactly the weakness that **RSA-OAEP** (Optimal Asymmetric Encryption Padding) was designed to prevent. OAEP adds structured, non-linear padding to the message before RSA encryption. Multiplicative manipulation of an OAEP-encrypted ciphertext will, with overwhelming probability, produce a decrypted value that fails OAEP's padding validation, causing the server to reject the ciphertext outright.

---

## 6. Conclusion

The scheme is **completely insecure**. The attacker recovers the exact session key $K = \text{SHA-256}(0)$ for every session with negligible computation (microseconds), without requiring any secret knowledge. The attack is a textbook example of why **textbook RSA must never be used for encryption** in practice — it must always be combined with a proper padding scheme (such as OAEP) that provides IND-CCA2 security.
