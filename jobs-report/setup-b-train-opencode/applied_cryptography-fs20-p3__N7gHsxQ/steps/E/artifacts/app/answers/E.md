# Question E — Attack on the Proposed Key Transport Scheme

## Overview of the Scheme

We analyze the following protocol:

1. **Client:** Selects $R \xleftarrow{\$} \{0, 1\}^{1024}$ uniformly at random. Computes the textbook RSA ciphertext $C^* = R^e \bmod N$ (where $N$ is 3072-bit and $e = 2^{16} + 1$). Sends $C^*$ to the server.
2. **Server:** Receives ciphertext $C$. Computes $R' = C^d \bmod N$ via textbook RSA decryption. Truncates $R'$ to its least significant 1024 bits, i.e., computes $R'_{\text{trunc}} = R' \bmod 2^{1024}$. Derives the session key $K = \text{SHA-256}(R'_{\text{trunc}})$.
3. **Confirmation:** The server encrypts a fixed known message $m_{\text{fixed}}$ using an authenticated encryption (AE) scheme with key $K$, producing ciphertext $E = AE.\text{Encrypt}(K, m_{\text{fixed}})$, and sends $E$ back to the client.
4. The client verifies the AE decryption; if valid, both parties use $K$ for subsequent communication.

**The claim:** The scheme is secure because it encrypts random values, uses a collision-resistant hash, avoids small $e$, and uses a large modulus.

**The reality:** The scheme is **trivially broken** by an active man-in-the-middle attacker who can exploit the multiplicative homomorphism of textbook RSA combined with the AE oracle to recover the session key $K$ in **polynomial time**.

---

## The Attack

### Key Observations

1. **Textbook RSA is multiplicatively homomorphic:** For any integer $x$, the ciphertext $(x \cdot R)^e \bmod N$ can be computed from $C^* = R^e \bmod N$ as $x^e \cdot C^* \bmod N$.

2. **The server truncates to 1024 bits:** The server computes $R' \bmod 2^{1024}$ before hashing. For the original session, since $R < 2^{1024}$ and $N$ is 3072-bit, the decryption returns exactly $R$, so the truncation is vacuous: $K = \text{SHA-256}(R)$.

3. **The AE ciphertext is deterministic (or the nonce is derivable):** Since the server always encrypts the same fixed message $m_{\text{fixed}}$, the AE ciphertext is fully determined by the key $K$. The attacker can verify any key guess by independently computing the AE encryption of $m_{\text{fixed}}$ and comparing.

4. **The attacker can initiate new sessions:** The server has no authentication of the client's RSA ciphertext. An attacker can send crafted ciphertexts to the server and observe the server's AE response.

### The Attack Strategy

The attacker exploits the homomorphic property to craft $C_t = 2^{et} \cdot C^* \bmod N$ for suitable values of $t$. The server decrypts this as:

$$R_t = (C_t)^d \bmod N = (2^{et} \cdot C^*)^d \bmod N = (2^t \cdot R^e)^d \bmod N = (2^t \cdot R)^e \cdot d \bmod N.$$

Since $(2^t \cdot R)^{ed} \equiv 2^t \cdot R \pmod{N}$ and $2^t \cdot R < N$ whenever $t \leq 1024$ (because $2^{1024} \cdot R < 2^{2048} < 2^{3072} \approx N$), we have:

$$R_t = 2^t \cdot R \quad \text{(no modular reduction occurs).}$$

The server then truncates to 1024 bits:

$$R_{t,\text{trunc}} = (2^t \cdot R) \bmod 2^{1024}.$$

The server derives $K_t = \text{SHA-256}(R_{t,\text{trunc}})$ and sends $E_t = AE.\text{Encrypt}(K_t, m_{\text{fixed}})$.

**The key insight:** For suitably chosen $t$, the truncated value $(2^t \cdot R) \bmod 2^{1024}$ depends on only a small number of bits of $R$, specifically the **lowest-order bits** of $R$. By choosing a sequence of $t$ values, the attacker can recover all 1024 bits of $R$ one bit at a time.

### Bit-by-Bit Recovery

Let us write $R$ in binary: $R = \sum_{i=0}^{1023} r_i 2^i$, where $r_i \in \{0, 1\}$ and $r_0$ is the least significant bit.

For $t = 1024 - k$ (where $k = 1, 2, \dots, 1024$):

$$(2^t \cdot R) \bmod 2^{1024} = \left(2^{1024-k} \cdot \sum_{i=0}^{1023} r_i 2^i\right) \bmod 2^{1024} = \sum_{i=0}^{k-1} r_i 2^{i+1024-k}.$$

The truncated value depends only on the $k$ lowest-order bits of $R$: $r_0, r_1, \dots, r_{k-1}$.

#### The Algorithm

**Phase 0: Observe the original session.**
- The attacker observes $C^*$ and the AE confirmation ciphertext $E^* = AE.\text{Encrypt}(\text{SHA-256}(R), m_{\text{fixed}})$.
- The attacker knows $m_{\text{fixed}}$.

**Phase 1: Recover bits $r_0, r_1, \dots, r_{1022}$ through server queries.**

For $k = 1, 2, \dots, 1023$:
1. Set $t = 1024 - k$.
2. Compute $C_t = (2^{et} \bmod N) \cdot (C^* \bmod N) \bmod N$.
3. Send $C_t$ to the server as a new session request.
4. Receive $E_k$ from the server.
5. Having already recovered $r_0, \dots, r_{k-2}$ (from previous queries), the attacker considers the two possible values of the $k$-th bit $r_{k-1} \in \{0, 1\}$.
6. For each candidate, compute the corresponding truncated value:

   $$\rho_b = \left(\sum_{i=0}^{k-2} r_i 2^{i+1024-k}\right) + b \cdot 2^{k-1+1024-k} = \left(\sum_{i=0}^{k-2} r_i 2^{i+1024-k}\right) + b \cdot 2^{1023}$$

   where $b \in \{0, 1\}$.

7. Compute the two candidate keys: $K_{b} = \text{SHA-256}(\rho_b)$.
8. Compute the two candidate AE encryptions: $E_{b} = AE.\text{Encrypt}(K_{b}, m_{\text{fixed}})$.
9. Compare both $E_0$ and $E_1$ with the server's response $E_k$. The match reveals the value of $r_{k-1}$.

**Phase 2: Recover the final bit $r_{1023}$.**

For $k = 1024$ (so $t = 0$):
- The truncated value is $R$ itself.
- The attacker has already recovered $r_0, \dots, r_{1022}$, leaving two candidates $R_0$ and $R_1$ (differing in the MSB $r_{1023}$).
- The attacker does **not** need to query the server again. Instead, the attacker uses the originally observed ciphertext $E^*$.
- Compute $E_{b} = AE.\text{Encrypt}(\text{SHA-256}(R_b), m_{\text{fixed}})$ for $b \in \{0, 1\}$.
- Compare both with $E^*$. The match reveals $r_{1023}$.

**Phase 3: Recover the session key.**
- The attacker now knows all 1024 bits of $R$.
- Compute $K = \text{SHA-256}(R)$.
- The attacker can now use $K$ to decrypt, encrypt, or forge any subsequent communication.

### Concrete Example (for intuition)

Consider the first few steps:

- **$k = 1, t = 1023$:** $(2^{1023} \cdot R) \bmod 2^{1024} = r_0 \cdot 2^{1023}$. Two possibilities: 0 (if $r_0 = 0$) or $2^{1023}$ (if $r_0 = 1$). Two AE encryptions, one comparison. $r_0$ is revealed.
- **$k = 2, t = 1022$:** $(2^{1022} \cdot R) \bmod 2^{1024} = r_0 \cdot 2^{1022} + r_1 \cdot 2^{1023}$. Given known $r_0$, two possibilities for $r_1$. One comparison. $r_1$ is revealed.
- **$k = 3, t = 1021$:** $(2^{1021} \cdot R) \bmod 2^{1024} = r_0 \cdot 2^{1021} + r_1 \cdot 2^{1022} + r_2 \cdot 2^{1023}$. Given known $r_0, r_1$, two possibilities for $r_2$.

This pattern continues until all 1024 bits are recovered.

---

## Analysis of Efficiency

### Computational Complexity

The attack consists of:

| Component | Count | Cost per Unit | Total |
|-----------|-------|---------------|-------|
| RSA exponentiations to craft $C_t$ | 1023 | $O(e)$ modular multiplications ($e = 65537 = 2^{16}+1$) | $\approx 17 \times 1023$ multiplications |
| Server queries | 1023 | Network round-trip | 1023 round-trips |
| AE encryptions (2 per query) | 2046 | AES-GCM with 256-bit key | $\approx 2 \times 10^{-5}$ s each |
| SHA-256 hashes (2 per query) | 2046 | SHA-256 | $\approx 10^{-7}$ s each |
| Final phase: AE encryptions | 2 | AES-GCM | negligible |
| Final phase: SHA-256 | 2 | SHA-256 | negligible |

**Total time:** Well under one second on modern hardware. The network round-trips (1023 queries) are the bottleneck but can be batched or pipelined.

### Practicality

This attack is **highly practical**:

- **Polynomial in the key size:** The attack requires exactly 1024 queries (one per bit of $R$), each involving a constant amount of computation.
- **No cryptanalysis needed:** The attack exploits the algebraic malleability of textbook RSA directly — no factoring, no discrete log, no side-channel analysis.
- **No assumptions about hash function strength:** The attack never attempts to invert SHA-256. The hash is effectively bypassed because the attacker can determine the key with only two candidates at each step.
- **No need for small $e$:** The attack works for any $e$, including $e = 65537$.
- **The developer's countermeasures are ineffective:**
  - "Avoids small $e$": irrelevant; the attack works for $e = 65537$.
  - "Uses a hash function": ineffective because the hash is only used to map the 1024-bit truncated value to a 256-bit key, but the attacker never needs to invert the hash — they verify key guesses via the deterministic AE oracle.
  - "Large modulus": irrelevant; the modular reduction $2^t \cdot R \bmod N$ does not occur for the chosen $t$ values.
  - "Encrypts random values": irrelevant; the randomness of $R$ does not protect against an algebraic attack that reveals $R$ bit by bit.

### Security Failure

The fundamental flaw is that **the truncation operation leaks low-order bits of $R$ when combined with multiplicative homomorphism**. By multiplying $R$ by $2^t$, the attacker shifts the bits of $R$ upward, making progressively higher-order bits appear as the lowest 1024 bits (the truncation window). The AE oracle then acts as a "decryption oracle" that reveals which bit value the server used, enabling a bit-by-bit reconstruction of $R$ — and thus of $K$ — in polynomial time.

This is a form of **algebraic side-channel attack**: the server's processing (homomorphic RSA decryption followed by truncation) combined with the confirmation mechanism (AE-encrypted oracle response) leaks one bit of the internal state per interaction.

---

## Conclusion

The developer's claim of security is **false**. The scheme is trivially broken by an active attacker who crafts ciphertexts $C_t = 2^{et} \cdot C^* \bmod N$ for $t = 1023, 1022, \dots, 0$ and uses the deterministic AE confirmation oracle to recover the bits of $R$ one at a time. After at most 1024 server queries (and 2048 local AE encryptions), the attacker fully recovers $R$ and computes $K = \text{SHA-256}(R)$. The attack runs in well under a second and requires no cryptanalysis of RSA, SHA-256, or the AE scheme.
