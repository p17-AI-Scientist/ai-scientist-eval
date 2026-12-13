# Problem E — Attack on Textbook RSA Key Transport Scheme

## Disproof of Security Claim

The developer's claim is **false**. Despite using a large modulus, avoiding small $e$, and hashing with a collision-resistant function, the scheme is **completely insecure**. Textbook RSA is multiplicatively malleable, and the server's truncation-and-hash procedure, combined with the server always processing any ciphertext, turns the server into a **decryption oracle** that can be exploited to recover the session key $K$ efficiently.

---

## The Core Vulnerability

Two properties are exploited:

1. **Multiplicative malleability of textbook RSA:** For any integer $g$, the attacker can compute
   $$
   C_g = (g^e \cdot C^*) \bmod N
   $$
   and when the server decrypts it, the result is
   $$
   R_g' = C_g^d \bmod N = (g^e \cdot R^e)^d \bmod N = g \cdot R \bmod N.
   $$

2. **Bit truncation creates an oracle for low-order bits of $R$:** The server truncates $R_g'$ to its least significant 1024 bits, i.e. computes $R_g' \bmod 2^{1024}$, then derives the key as $K_g = \text{SHA-256}(R_g' \bmod 2^{1024})$. The server then encrypts a known fixed message $M_{\text{fixed}}$ with $K_g$ and sends the result back. The attacker observes this ciphertext on the network and can verify any candidate key by attempting AE decryption.

---

## The Bit-by-Bit Recovery Attack

Since $R$ is a 1024-bit integer written as $R = \sum_{i=0}^{1023} r_i 2^i$ with $r_i \in \{0, 1\}$, the attacker recovers $R$ **bit by bit** by querying the server with suitably chosen values of $t$.

### Step 0: The Target Session

The attacker observes on the network:
- The original ciphertext $C^* = R^e \bmod N$
- The server's AE-encrypted response $Y^* = \text{AE}_{K^*}(M_{\text{fixed}})$ where $K^* = \text{SHA-256}(R)$.

The attacker forwards $C^*$ to the server (to let the legitimate session complete) and also begins a parallel series of queries.

### Step-by-Step Bit Recovery

The attacker queries the server for $t = 1023, 1022, \ldots, 1$ (1023 additional queries; $t=0$ is the original session).

For each $t$, the attacker:

1. **Constructs the malleated ciphertext:**
   $$
   C_t = (2^{et} \cdot C^*) \bmod N.
   $$
   This requires one modular multiplication — trivial.

2. **Sends $C_t$ to the server** (via a separate connection or by modifying a replay).

3. **The server decrypts and responds:**
   Since $R < 2^{1024}$ and $N$ is a 3072-bit modulus:
   $$
   2^t \cdot R < 2^{1023} \cdot 2^{1024} = 2^{2047} < N \quad\text{for all } t \leq 1023,
   $$
   so the modular reduction in decryption does not wrap:
   $$
   R_t' = (2^t \cdot R) \bmod N = 2^t \cdot R \quad\text{(exact, no modular wrap).}
   $$

   The server then truncates to the least significant 1024 bits:
   $$
   T_t = R_t' \bmod 2^{1024} = (2^t \cdot R) \bmod 2^{1024}.
   $$

   The server computes $K_t = \text{SHA-256}(T_t)$ and sends back $Y_t = \text{AE}_{K_t}(M_{\text{fixed}})$.

4. **The attacker observes $Y_t$** on the network.

5. **The attacker determines the unknown bits of $R$:**

   Write $R = \sum_{i=0}^{1023} r_i 2^i$. Then:
   $$
   2^t \cdot R = \sum_{i=0}^{1023} r_i 2^{i+t}.
   $$
   Taking modulo $2^{1024}$, only terms with $i+t < 1024$ survive:
   $$
   T_t = \sum_{i=0}^{1023-t} r_i 2^{i+t} = \sum_{j=t}^{1023} r_{j-t} 2^j \pmod{2^{1024}}.
   $$

   **Key observation:** For $t = 1023$, only the term $i = 0$ survives:
   $$
   T_{1023} = r_0 2^{1023}.
   $$
   There are only **two possible keys**: $\text{SHA-256}(0)$ and $\text{SHA-256}(2^{1023})$.

   For $t = 1022$:
   $$
   T_{1022} = r_0 2^{1022} + r_1 2^{1023}.
   $$
   There are 4 candidate keys, but $r_0$ is already known from the $t=1023$ step, leaving only **2 candidates**.

   For general $t$:
   $$
   T_t = r_0 2^t + r_1 2^{t+1} + \cdots + r_{1023-t} 2^{1023},
   $$
   which depends on bits $r_0, r_1, \ldots, r_{1023-t}$. The attacker already knows bits $r_0, r_1, \ldots, r_{1024-t}$ from previous steps, so there are only **2 candidates** for the key (corresponding to $r_{1024-t} = 0$ or $r_{1024-t} = 1$).

6. **The attacker verifies the correct key:** The attacker AE-decrypts $Y_t$ with each of the 2 candidate keys. Exactly one will successfully decrypt to $M_{\text{fixed}}$ (the correct key will pass AE authentication; the wrong key will produce an authentication failure or garbage). This reveals the next bit of $R$.

### Example for the First Few Bits

| $t$ | Truncated value | Unknown bit(s) | Candidates |
|-----|-----------------|-----------------|------------|
| 1023 | $r_0 \cdot 2^{1023}$ | $r_0$ | 2 ($0$, $2^{1023}$) |
| 1022 | $r_0 \cdot 2^{1022} + r_1 \cdot 2^{1023}$ | $r_1$ | 2 ($r_0 2^{1022}$, $r_0 2^{1022} + 2^{1023}$) |
| 1021 | $r_0 \cdot 2^{1021} + r_1 \cdot 2^{1022} + r_2 \cdot 2^{1023}$ | $r_2$ | 2 (4 candidates minus 2 known) |
| ... | ... | ... | ... |
| 1 | $r_0 \cdot 2 + r_1 \cdot 4 + \cdots + r_{1022} \cdot 2^{1023}$ | $r_{1022}$ | 2 |

After these 1023 queries, the attacker knows bits $r_0, r_1, \ldots, r_{1022}$. The final bit $r_{1023}$ is determined from the original session: with all other bits known, the attacker computes $K$ for both possibilities of $r_{1023}$ and verifies against $Y^*$.

---

## Complete Attack Summary

```
Input: Ciphertext C* = R^e mod N (observed on the network)

For t = 1023, 1022, ..., 1:
    1. Compute C_t = (2^(e*t) * C*) mod N    // modular multiplication
    2. Send C_t to the server
    3. Observe the server's AE response Y_t
    4. Compute the two candidate keys:
         K_0 = SHA-256( (2^t * R_known) mod 2^1024 )
         K_1 = SHA-256( (2^t * R_known + 2^1023) mod 2^1024 )
       where R_known incorporates all bits of R already recovered
    5. AE-decrypt Y_t with both keys; the one producing M_fixed reveals the next bit.

Recover the final bit r_1023 from the original session's AE response Y*.

Compute K = SHA-256(R) and break all subsequent communications.
```

---

## Why the Hash Function Does Not Help

The developer argues that SHA-256 provides security because it is a collision-resistant hash. This is **irrelevant** for two reasons:

1. **Preimage resistance is not what is needed here:** SHA-256 is indeed preimage-resistant (inverting it is infeasible), but the attacker never tries to invert the hash. Instead, the attacker **predicts** the hash input $T_t$ for every query by controlling the malleated ciphertext and using the truncation to narrow the search space to 2 candidates per query.

2. **The attacker never needs to invert SHA-256:** At each step, the attacker already knows $T_t$ up to a single bit. The attacker computes SHA-256 of both candidates and tests which one AE-decrypts the observed ciphertext. This requires zero inversion of the hash function.

---

## Practicality Analysis

### Computational Complexity

| Operation | Count | Cost per operation | Total |
|-----------|-------|-------------------|-------|
| Modular multiplication to create $C_t$ | 1023 | $O((\log N)^2)$ bit operations | Negligible |
| AE decryption attempt | 2048 (2 per query) | $O(1)$ | Negligible |
| SHA-256 computation | 2048 | $O(1)$ | Negligible |
| **Total** | **1024 queries, ~2048 AE decryptions** | | **Trivial** |

### Query Complexity

- **1023 additional queries** to the server, each with a different malleated ciphertext.
- Each query is a single network round-trip (the server processes and responds).
- The server can handle these queries in parallel or sequentially; 1024 queries is trivially feasible even over high-latency networks.

### Network Requirements

- The attacker must be able to observe $C^*$ on the network (passive eavesdropping).
- The attacker must be able to inject ciphertexts to the server (active MITM or replay).
- The attacker must be able to observe the server's AE responses.
- All these are standard assumptions for a network adversary.

### Time Complexity

The entire attack completes in seconds on a modern computer, regardless of the RSA key size. The 3072-bit modulus size is completely irrelevant to the attack — the attack works equally well for any modulus size where $R$ fits in 1024 bits and $N > 2^{1024}$.

---

## Root Cause of the Insecurity

The scheme fails because it combines **textbook RSA** (which is multiplicatively malleable and not IND-CCA secure) with a **truncation-based key derivation** that leaks information about the decrypted value through the oracle behavior. The server's unconditional processing of any ciphertext — including adversarially modified ones — combined with the ability to verify hash outputs via AE decryption, creates a practical bit-by-bit oracle attack.

**Fixes that would work (individually):**
- **Remove truncation** and use the full RSA plaintext (but $R$ is still only 1024 bits in a 3072-bit modulus, so other attacks may apply).
- **Use a randomized padding scheme** like RSA-OAEP before encryption, which prevents multiplicative malleability.
- **Use probabilistic encryption** (not textbook RSA) to prevent deterministic encryption.
