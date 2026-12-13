# Problem 3, Question E — Attack on the Proposed RSA-Based Session Key Transport Scheme

---

## 1. Analysis of the Scheme

Let us first precisely define what the server computes:

1. Client picks $R \xleftarrow{\$} \{0, 1\}^{1024}$ (so $0 \le R < 2^{1024}$).
2. Client sends $C^* = (R^e \bmod N)$ to the server.
3. Server computes $R' = (C^*)^d \bmod N = R$ (since $R < N$, textbook RSA decryption recovers $R$ exactly).
4. Server truncates $R'$ to its least significant 1024 bits. Since $R < 2^{1024}$, this is just $R$ itself.
5. Session key: $K = \text{SHA-256}(R)$.
6. Server sends back $\text{AE}_K(\text{fixed\_message})$.

The attacker, sitting as a man-in-the-middle, intercepts $C^*$ and the server's response.

---

## 2. The Attack

The attack exploits the **multiplicative homomorphism** of textbook RSA combined with the **truncation to only 1024 bits** of a 1024-bit value. This truncation leaks exactly one bit of information about $R$ per modified ciphertext, which the attacker can extract using the server's AE-decryption response as an oracle.

### The Key Idea

Textbook RSA satisfies the property:

$$
(2^{et} \cdot C^*) \bmod N \;=\; (2^t)^e \cdot R^e \bmod N \;=\; (2^t \cdot R)^e \bmod N
$$

When the server decrypts this modified ciphertext, it recovers:

$$
R'_t \;=\; (2^t \cdot R) \bmod N
$$

For values of $t$ small enough that $2^t \cdot R < N$ (which holds for all $t < 2048$ since $R < 2^{1024}$ and $N \approx 2^{3072}$), the modular reduction by $N$ has no effect, and $R'_t = 2^t \cdot R$ exactly. The server then truncates to 1024 bits, producing:

$$
T_t \;=\; (2^t \cdot R) \bmod 2^{1024}
$$

and computes $K_t = \text{SHA-256}(T_t)$.

### Bit-by-Bit Recovery of $R$

The attacker recovers the bits of $R$ from **least significant to most significant** using 1024 queries to the server. For each $t \in \{1023, 1022, \dots, 0\}$:

**Step:** The attacker computes $C_t = (2^{et} \cdot C^*) \bmod N$ and sends it to the server. The server returns $\text{AE}_{K_t}(\text{fixed\_message})$ where $K_t = \text{SHA-256}(T_t)$ and $T_t = (2^t \cdot R) \bmod 2^{1024}$.

The attacker already knows the $k = 1023 - t$ least significant bits of $R$ (from previous steps). Therefore, the unknown portion is the $(k+1)$-th bit (the bit at position $k$, 0-indexed). The value $T_t$ depends only on the bottom $(k+1)$ bits of $R$:

$$
T_t \;=\; 2^t \cdot (R \bmod 2^{k+1}) \bmod 2^{1024}
$$

Since the attacker knows $R \bmod 2^k$, there are **exactly two** candidate values for $R \bmod 2^{k+1}$: the known value, and that value with the $(k)$-th bit flipped. This gives exactly two candidates for $T_t$:

$$
T_t^{(0)} \;=\; 2^t \cdot (R \bmod 2^{k+1} \text{ with } k\text{-th bit } 0) \bmod 2^{1024}
$$
$$
T_t^{(1)} \;=\; 2^t \cdot (R \bmod 2^{k+1} \text{ with } k\text{-th bit } 1) \bmod 2^{1024}
$$

**Verification:** The attacker computes both candidate keys $K_t^{(0)} = \text{SHA-256}(T_t^{(0)})$ and $K_t^{(1)} = \text{SHA-256}(T_t^{(1)})$, then attempts authenticated decryption of the server's response with each key. Standard AE schemes reveal an authentication failure when the key is incorrect. Exactly one of the two decryptions will succeed, revealing which candidate is correct. This determines the $k$-th bit of $R$.

### Progression of the Attack

| Query # | $t$ value | Bits revealed | Candidates to test |
|---------|-----------|---------------|-------------------|
| 1 | $t = 1023$ | LSB of $R$ ($R \bmod 2^1$) | 2 candidates |
| 2 | $t = 1022$ | $R \bmod 2^2$ | 2 candidates |
| 3 | $t = 1021$ | $R \bmod 2^3$ | 2 candidates |
| ... | ... | ... | ... |
| 1024 | $t = 0$ | $R \bmod 2^{1024} = R$ | 2 candidates |

After 1024 queries, the attacker has fully recovered $R$ and can compute $K = \text{SHA-256}(R)$.

---

## 3. Worked Example

### Query 1 ($t = 1023$):

The attacker sends $C_{1023} = (2^{1023e} \cdot C^*) \bmod N$.

The server computes $T_{1023} = (2^{1023} \cdot R) \bmod 2^{1024} = 2^{1023} \cdot (R \bmod 2)$.

- If $R$ is even: $T_{1023} = 0$, $K_{1023} = \text{SHA-256}(0)$.
- If $R$ is odd: $T_{1023} = 2^{1023}$, $K_{1023} = \text{SHA-256}(2^{1023})$.

The attacker tries both candidate keys on the AE response. The one that succeeds reveals the LSB of $R$.

### Query 2 ($t = 1022$):

The attacker sends $C_{1022} = (2^{1022e} \cdot C^*) \bmod N$.

The server computes $T_{1022} = (2^{1022} \cdot R) \bmod 2^{1024} = 2^{1022} \cdot (R \bmod 4)$.

Having learned $R \bmod 2$ from the first query, the attacker knows two of the four possible values for $R \bmod 4$. Only 2 candidates need to be tried. The successful AE decryption reveals $R \bmod 4$.

The process continues similarly until $t = 0$, at which point the attacker knows $R \bmod 2^{1024} = R$.

---

## 4. Practicality and Efficiency

### Network Cost

- **Queries required:** Exactly 1024 (one per bit of $R$).
- **Round-trips:** In the sequential variant, 1024 round-trips. For a network with 1 ms latency, this takes approximately 1 second. The queries can also be sent in parallel, reducing wall-clock time to a single round-trip.

### Local Computation

- **Per query:** 2 SHA-256 hashes + 2 authenticated decryptions.
- **Total:** 2048 SHA-256 hashes + 2048 AE decryptions.
- Each of these operations takes microseconds on modern hardware. The total local computation time is **negligible** (well under a millisecond).

### Overall Complexity

- **Time complexity:** $O(n)$ where $n = 1024$ is the bit-length of $R$. This is polynomial (linear, in fact) in the input size — extremely efficient.
- **Query complexity:** $n$ queries to the server.
- **Space complexity:** $O(n)$ bits to store the recovered value of $R$.

### Assumptions

- The attacker is a man-in-the-middle who can intercept and inject ciphertexts.
- The AE scheme is standard (e.g., AES-GCM) and correctly reveals authentication failures to the sender (this is standard behaviour — decryption either succeeds with the plaintext or fails with an error).
- The server processes an arbitrary number of concurrent sessions (or the attacker can issue queries quickly enough).

### Why the Developer's Safeguards Fail

1. **"Large $e$"** ($e = 2^{16} + 1$) prevents small-exponent attacks over the integers but does **nothing** to defeat the multiplicative homomorphism, which works for **any** value of $e$.
2. **"Collision-resistant hash"** (SHA-256) breaks algebraic relationships between plaintext and key, but does **not** prevent the attacker from testing candidate plaintexts via the AE response oracle.
3. **"Large modulus"** (3072 bits) makes factoring infeasible, but the attack does **not** require factoring. It recovers $R$ directly from the interaction pattern.
4. **"Encrypts random values"** is irrelevant — the attack works for **any** $R$, random or not, by exploiting the malleability of textbook RSA.

---

## 5. Conclusion

This scheme is completely broken because textbook RSA is multiplicatively malleable and the key derivation (truncation + hashing) leaks one bit of $R$ per related ciphertext. An adversary can recover the full session key $K$ with just **1024 chosen ciphertexts** and negligible local computation, rendering the scheme useless for any practical key exchange protocol.

To fix this, the scheme should use a **proper RSA padding scheme** (e.g., OAEP) that eliminates malleability and provides provable IND-CCA security.
