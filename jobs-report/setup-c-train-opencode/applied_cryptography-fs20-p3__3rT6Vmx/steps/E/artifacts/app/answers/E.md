# Problem 3E — Attack on Textbook RSA Session Key Transport Scheme

## The Flaw in the Developer's Scheme

The developer's scheme is fundamentally broken because **textbook RSA is multiplicatively homomorphic**. This property allows an adversary who intercepts a ciphertext $C^* = R^e \bmod N$ to craft new ciphertexts whose decrypted plaintexts have a predictable multiplicative relationship with $R$. Combined with the server's **truncation to 1024 bits**, the attacker can recover all 1024 bits of $R$ — and therefore $K = \text{SHA-256}(R)$ — through a systematic chosen-ciphertext attack.

---

## Attack Overview

The attacker (a network adversary who can both eavesdrop and inject messages to the server) performs the following:

1. **Intercepts** $C^* = R^e \bmod N$ from a target session.
2. **Sends 1023 crafted ciphertexts** to the server, one per bit position of $R$, each revealing one bit of $R$ when the server's AE response is checked.
3. **Recovers all 1024 bits of $R$** by trying just **2 candidate keys per query** against the server's AE-encrypted responses.
4. **Computes $K = \text{SHA-256}(R)$** directly.

---

## Detailed Attack

### Step 0: Prerequisites

The attacker intercepts $C^* = R^e \bmod N$, where $R \in \{0, 1\}^{1024}$ is unknown. The attacker also knows $N$ (3072-bit modulus) and $e = 2^{16} + 1 = 65537$.

### Step 1: Crafting Multiplicative Blinds

For each $t \in \{1, 2, \ldots, 1023\}$, the attacker computes:

$$
C'_t \;=\; 2^{e \cdot t} \cdot C^* \bmod N.
$$

Since $2^{et} = (2^t)^e$, we have:

$$
C'_t \;=\; (2^t)^e \cdot R^e \bmod N \;=\; (2^t \cdot R)^e \bmod N.
$$

### Step 2: Server's Decryption

The server decrypts $C'_t$ using textbook RSA:

$$
R'_t \;=\; (C'_t)^d \bmod N \;=\; (2^t \cdot R)^e{}^d \bmod N \;=\; (2^t \cdot R)^{ed} \bmod N.
$$

Since $ed \equiv 1 \pmod{\phi(N)}$, we have $ed = 1 + k\phi(N)$ for some integer $k$. By Euler's theorem (note $\gcd(2^t, N) = 1$ since $N$ is odd):

$$
R'_t \;\equiv\; 2^t \cdot R \cdot (2^t)^{k\phi(N)} \;\equiv\; 2^t \cdot R \cdot 1^k \;\equiv\; 2^t \cdot R \pmod N.
$$

**Crucially**, since $R < 2^{1024}$ and $t \leq 1023$:

$$
2^t \cdot R \;<\; 2^{1023} \cdot 2^{1024} \;=\; 2^{2047} \;<\; 2^{3071} \;\leq\; N.
$$

Therefore, the modular reduction with $N$ is vacuous:

$$
R'_t \;=\; 2^t \cdot R \quad \text{(exact integer, no modular wrap-around)}.
$$

### Step 3: Server's Truncation and Key Derivation

The server truncates $R'_t$ to its least significant 1024 bits:

$$
T_t \;=\; R'_t \bmod 2^{1024} \;=\; (2^t \cdot R) \bmod 2^{1024}.
$$

and derives:

$$
K_t \;=\; \text{SHA-256}(T_t).
$$

The server then sends back:

$$
\text{AE}(K_t, \text{fixed\_message}).
$$

### Step 4: Analyzing What $T_t$ Reveals

Let $R = \sum_{i=0}^{1023} r_i 2^i$ in binary, where $r_0$ is the LSB and $r_{1023}$ is the MSB.

$$
2^t \cdot R \;=\; \sum_{i=0}^{1023} r_i 2^{i+t}.
$$

$$
T_t \;=\; (2^t \cdot R) \bmod 2^{1024} \;=\; \sum_{i=0}^{1023-t} r_i 2^{i+t} \;=\; 2^t \cdot \sum_{j=0}^{1023-t} r_j 2^j.
$$

In other words, $T_t$ encodes the **lower $1024 - t$ bits** of $R$ ($r_0, r_1, \ldots, r_{1023-t}$), shifted left by $t$ positions.

**Key observation:** For each $t$, $T_t$ depends only on bits $r_0$ through $r_{1023-t}$ of $R$. As $t$ decreases from 1023 to 1, the revealed bit range grows by exactly one bit each time:

| $t$ | Bits of $R$ revealed by $T_t$ |
|-----|-------|
| $1023$ | $r_0$ (1 bit) |
| $1022$ | $r_0, r_1$ (2 bits) |
| $1021$ | $r_0, r_1, r_2$ (3 bits) |
| $\vdots$ | $\vdots$ |
| $1$ | $r_0, \ldots, r_{1022}$ (1023 bits) |
| $0$ | $r_0, \ldots, r_{1023}$ (all 1024 bits) |

### Step 5: Bit-by-Bit Recovery of $R$

The attacker proceeds iteratively from $t = 1023$ downward:

**For $t = 1023$:**
$$
T_{1023} \;=\; r_0 \cdot 2^{1023}.
$$
Only 2 candidates: $0$ or $2^{1023}$. The attacker tries both:
- $K_0 = \text{SHA-256}(0)$
- $K_1 = \text{SHA-256}(2^{1023})$

The attacker decrypts the server's AE response with both candidates. Exactly one succeeds (validating against the known fixed message). The correct one reveals $r_0$.

**For $t = 1022$:**
$$
T_{1022} \;=\; (r_0 + 2r_1) \cdot 2^{1022}.
$$
Since $r_0$ is known from the previous step, there are only **2 candidates** for $r_1$:
- $K_0 = \text{SHA-256}(r_0 \cdot 2^{1022})$ (if $r_1 = 0$)
- $K_1 = \text{SHA-256}((r_0 + 2) \cdot 2^{1022})$ (if $r_1 = 1$)

One AE decryption succeeds, revealing $r_1$.

**For general $t = 1023 - k$ (where $k = 0, 1, \ldots, 1022$):**

The value $T_t$ depends on bits $r_0, \ldots, r_k$. Since $r_0, \ldots, r_{k-1}$ were already determined, there are exactly **2 candidates** for $r_k$. The attacker tries both and uses AE decryption to identify the correct one.

This process is repeated for $t = 1023, 1022, \ldots, 1$. After 1023 queries, the attacker has recovered bits $r_0$ through $r_{1022}$.

**For the original session ($t = 0$):**

The attacker already knows $r_0$ through $r_{1022}$. The remaining unknown is $r_{1023}$ (the MSB). The attacker tries 2 candidates for $R$ (with MSB 0 or 1), computes SHA-256 for each, and decrypts the server's AE response from the target session. The successful decryption reveals the session key $K$.

---

## Summary of the Attack

| Step | Action | Cost |
|------|--------|------|
| Intercept | Eavesdrop $C^*$ | Passive, 0 cost |
| Craft | For each $t \in \{1, \ldots, 1023\}$: compute $C'_t = 2^{et} \cdot C^* \bmod N$ | 1023 modular multiplications |
| Query | Send $C'_t$ to server for each $t$ | 1023 round-trips |
| Decrypt | Try 2 AE decryption candidates per query | 2046 AE decryption attempts |
| Compute | Compute $K = \text{SHA-256}(R)$ from recovered $R$ | 1 SHA-256 |

**Total:** 1024 queries to the server, 2046 AE decryption attempts, 1023 modular multiplications. **Computationally trivial.**

---

## Why the Developer's Assumptions Are Insufficient

1. **"Encrypts random values"**: True, but the randomness of $R$ does not protect against the homomorphic property. The attacker doesn't need to guess $R$ — the server's own truncation behavior leaks bits of $R$ one at a time.

2. **"Collision-resistant hash function"**: SHA-256 is indeed collision-resistant. But collision resistance is irrelevant here — the attacker is not trying to find collisions. The attacker is using the server as an oracle to verify candidate keys via AE decryption.

3. **"Avoids small $e$"**: $e = 65537$ is standard and avoids small-exponent attacks (like the cube root attack). But this has no bearing on the multiplicative homomorphism, which holds for **any** exponent $e$.

4. **"Uses a large modulus"**: A 3072-bit modulus prevents direct factorisation, but the attack never requires factoring. It exploits the protocol design, not the modulus size.

The fundamental flaw is that **textbook RSA is multiplicatively homomorphic** and the protocol provides no mechanism (such as RSA-OAEP padding or a cryptographic signature) to bind the ciphertext to the intended message semantics. The server's truncation after decryption acts as a bit-leaking oracle, and the AE-encrypted response with a known plaintext serves as a verification oracle.

---

## Practicality Analysis

- **1024 network round-trips**: Very practical. Even over a high-latency network, this takes seconds to minutes.
- **2046 AE decryptions**: Negligible computation — microseconds.
- **No prior knowledge needed**: The attack works for any session, as long as the attacker can eavesdrop and inject messages.
- **No assumptions about factorisation**: The attack completely bypasses the hardness of integer factorisation.
- **No computational shortcuts broken**: All operations (modular multiplication, SHA-256, AE decryption) are standard and efficient.

The attack breaks the scheme with essentially **zero computational cost** beyond a few thousand simple network operations. The scheme offers no protection against a chosen-ciphertext attack, which is especially notable since the very purpose of the protocol (transmitting a session key) inherently creates a decryption oracle at the server.
