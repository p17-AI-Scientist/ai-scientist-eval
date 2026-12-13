# Problem 2E: EtM Fails with Shared Key — CBC-Encryption and CBC-MAC

## Setup and Message Space

We consider two-block messages with the following schemes, both using the **same key** $k$:

- Let $E: \{0,1\}^k \times \{0,1\}^n \to \{0,1\}^n$ be a secure block cipher (modeled as a PRP).
- Let the **message space** be:
  $$\mathcal{M} = \{(m_1, m_2) \mid m_1, m_2 \in \{0,1\}^n\}$$
  The set of all $n$-bit strings concatenated as two $n$-bit blocks.

### CBC-Mode Encryption $\mathcal{SE}$ (with random IV)

- Key: $k \in \{0,1\}^k$.
- For message $m = (m_1, m_2) \in \mathcal{M}$:
  1. Choose IV $\in_R \{0,1\}^n$ uniformly at random.
  2. $c_1 = E_k(m_1 \oplus IV)$.
  3. $c_2 = E_k(c_1 \oplus m_2)$.
  4. Output ciphertext $(IV, c_1, c_2)$.
- Decryption: $m_1 = E_k^{-1}(c_1) \oplus IV$, $m_2 = E_k^{-1}(c_2) \oplus c_1$.

CBC encryption with random IV is **IND-CPA secure** (standard result, assuming $E_k$ is a PRP).

### CBC-MAC $\mathcal{M}$ (with IV = $0^n$)

The CBC-MAC is computed over the ciphertext blocks $(c_1, c_2)$ only (not the IV, which is sent in the clear).

- Key: $k$ (same as the encryption key).
- For input $(x_1, x_2) \in \{0,1\}^{2n}$:
  1. $t_1 = E_k(x_1 \oplus 0^n) = E_k(x_1)$.
  2. $t_2 = E_k(t_1 \oplus x_2)$.
  3. Output tag $\tau = t_2$.
- Verification: $\mathcal{V}_k(x_1, x_2, \tau) = 1$ iff $\tau = E_k(E_k(x_1) \oplus x_2)$.

For **fixed-length** (two-block) messages, CBC-MAC is **SUF-CMA secure** (standard result, assuming $E_k$ is a PRP).

### EtM Composition $\mathcal{AE}$

For a message $(m_1, m_2) \in \mathcal{M}$:

1. CBC encrypt: obtain $(IV, c_1, c_2)$.
2. Compute MAC tag on ciphertext blocks: $\tau = E_k(E_k(c_1) \oplus c_2)$.
3. Output $(IV, c_1, c_2, \tau)$.

Decryption of $(IV', c'_1, c'_2, \tau')$:
1. Verify $\tau' = E_k(E_k(c'_1) \oplus c'_2)$. If not, return $\bot$.
2. Decrypt: $m'_1 = E_k^{-1}(c'_1) \oplus IV'$, $m'_2 = E_k^{-1}(c'_2) \oplus c'_1$.
3. Return $(m'_1, m'_2)$.

---

## The Critical Observation

Consider encrypting a message of the form $(m_1, 0^n)$:

- $c_1 = E_k(m_1 \oplus IV)$, and $c_2 = E_k(c_1 \oplus 0^n) = E_k(c_1)$.
- The EtM tag is $\tau = E_k(E_k(c_1) \oplus c_2) = E_k(c_2 \oplus c_2) = E_k(0^n)$.

**For every message $(m_1, 0^n)$, regardless of $m_1$ and regardless of the random IV, the tag is always $\tau = E_k(0^n)$.**

This is the vulnerability: the tag for all messages ending in $0^n$ is a **fixed, constant value** equal to $E_k(0^n)$. This allows the adversary to learn a useful value from the encryption oracle and use it to break both confidentiality and integrity.

---

## Attack 1: Breaking Confidentiality (IND-CPA)

### The Attack

Let $\mathcal{A}$ be the following adversary against the IND-CPA security of $\mathcal{AE}$:

**Phase 1 — Oracle query:**
- $\mathcal{A}$ queries the encryption oracle with the message $(x, 0^n)$ for any chosen $x \in \{0,1\}^n$.
- The oracle returns $(IV_0, c_{01}, c_{02}, \tau_0)$.
- From the analysis above, $\tau_0 = E_k(0^n)$.
- $\mathcal{A}$ records $\tau_0$ as the constant tag value for any message ending in $0^n$.

**Phase 2 — Challenge:**
- $\mathcal{A}$ chooses the two challenge messages:
  - $m_0 = (x, 0^n)$
  - $m_1 = (x, \Delta)$
  where $\Delta \in \{0,1\}^n$ is a non-zero string ($\Delta \neq 0^n$).
- $\mathcal{A}$ receives the challenge ciphertext $(IV^*, c^*_1, c^*_2, \tau^*)$.

**Phase 3 — Guess:**
- $\mathcal{A}$ checks whether $\tau^* = \tau_0$.
- If $\tau^* = \tau_0$, output $b' = 0$ (guess $m_0$).
- If $\tau^* \neq \tau_0$, output $b' = 1$ (guess $m_1$).

### Analysis

We compute the adversary's winning probability:

- **Case $b = 0$:** The challenge message is $(x, 0^n)$. As shown above, the tag is $\tau^* = E_k(0^n) = \tau_0$. Therefore $\mathcal{A}$ always outputs $b' = 0 = b$.
  $$\Pr[b' = b \mid b = 0] = 1$$

- **Case $b = 1$:** The challenge message is $(x, \Delta)$. The ciphertext blocks are:
  $$c^*_1 = E_k(x \oplus IV^*), \quad c^*_2 = E_k(c^*_1 \oplus \Delta) = E_k(E_k(x \oplus IV^*) \oplus \Delta)$$
  The tag is:
  $$\tau^* = E_k(E_k(c^*_1) \oplus c^*_2) = E_k(E_k(E_k(x \oplus IV^*)) \oplus E_k(E_k(x \oplus IV^*) \oplus \Delta))$$
  
  For $\mathcal{A}$ to incorrectly guess $b' = 0$, we need $\tau^* = \tau_0 = E_k(0^n)$, which means:
  $$E_k(E_k(c^*_1) \oplus c^*_2) = E_k(0^n) \implies E_k(c^*_1) \oplus c^*_2 = 0^n \implies c^*_2 = E_k(c^*_1)$$
  
  Substituting $c^*_2 = E_k(c^*_1 \oplus \Delta)$, this requires $E_k(c^*_1) = E_k(c^*_1 \oplus \Delta)$. Since $E_k$ is a permutation, this implies $c^*_1 = c^*_1 \oplus \Delta$, which implies $\Delta = 0^n$ — a contradiction.
  
  Therefore, with probability $1 - \text{negl}(\lambda)$ (where the negligible term accounts for the block cipher not being a perfect random permutation), $\tau^* \neq \tau_0$ and $\mathcal{A}$ correctly outputs $b' = 1 = b$:
  $$\Pr[b' = b \mid b = 1] = 1 - \text{negl}(\lambda)$$

**Adversarial Advantage:**

$$\begin{aligned}
\mathsf{Adv}^{\mathsf{ind-cpa}}_{\mathcal{AE}, \mathcal{A}}(\lambda) &= \left| \Pr[b' = b] - \tfrac{1}{2} \right| \\
&= \left| \tfrac{1}{2} \cdot 1 + \tfrac{1}{2} \cdot (1 - \text{negl}(\lambda)) - \tfrac{1}{2} \right| \\
&= \left| \tfrac{1}{2} - \tfrac{\text{negl}(\lambda)}{2} \right| \\
&= \tfrac{1}{2} - \text{negl}(\lambda)
\end{aligned}$$

This advantage is **non-negligible** (approximately $1/2$). Thus, EtM with shared key fails IND-CPA security.

### Why the Attack Works

The fundamental issue is that by querying the oracle with a message ending in $0^n$, the adversary learns that **all such messages share the same tag** $\tau = E_k(0^n)$. Since the adversary knows the tag for $m_0 = (x, 0^n)$ before the challenge, and the challenge message is one of $m_0$ or $m_1 = (x, \Delta)$, checking whether the challenge tag matches the known constant reveals the answer.

This leakage occurs because CBC-MAC with IV = $0^n$, applied to a ciphertext where $c_2 = E_k(c_1)$, always produces $\tau = E_k(c_1 \oplus c_1) = E_k(0^n)$ — a value independent of the message. The same key is being used for both operations, so the encryption output structure directly determines the MAC output structure.

---

## Attack 2: Breaking Integrity (INT-CTXT)

### The Attack

Let $\mathcal{A}_{\mathsf{forge}}$ be the following adversary against the INT-CTXT security of $\mathcal{AE}$:

**Phase 1 — Oracle query:**
- $\mathcal{A}_{\mathsf{forge}}$ queries the encryption oracle with $(x, 0^n)$.
- Receives $(IV, c_1, c_2, \tau)$ where $c_2 = E_k(c_1)$ and $\tau = E_k(0^n)$.

**Phase 2 — Forge:**
- $\mathcal{A}_{\mathsf{forge}}$ constructs a new ciphertext by modifying only the IV:
  $$C^* = (IV \oplus \delta, c_1, c_2, \tau)$$
  where $\delta \in \{0,1\}^n$ is any non-zero string ($\delta \neq 0^n$).
- $\mathcal{A}_{\mathsf{forge}}$ outputs $C^*$ as the forgery.

### Analysis

- **The tag is valid:** The CBC-MAC tag $\tau$ depends only on $(c_1, c_2)$, not on the IV. Since $\tau$ was valid for $(c_1, c_2)$ before, it remains valid after the IV is modified. The verification checks $\tau = E_k(E_k(c_1) \oplus c_2)$, which is still satisfied.

- **The decryption is valid:** The decrypted message is:
  $$m'_1 = E_k^{-1}(c_1) \oplus (IV \oplus \delta) = m_1 \oplus IV \oplus IV \oplus \delta = x \oplus \delta$$
  $$m'_2 = E_k^{-1}(c_2) \oplus c_1 = c_1 \oplus c_1 = 0^n$$
  So the decrypted message is $(x \oplus \delta, 0^n) \ne \bot$.

- **The ciphertext is new:** $C^*$ differs from the oracle output in the IV (since $\delta \neq 0^n$), so $C^*$ was never returned by the encryption oracle.

**Adversarial Advantage:**

$$\mathsf{Adv}^{\mathsf{int-ctxt}}_{\mathcal{AE}, \mathcal{A}_{\mathsf{forge}}}(\lambda) = \Pr[\mathcal{A}_{\mathsf{forge}} \text{ wins}] = 1$$

The adversary forges with probability 1. This is the maximum possible advantage.

### Why the Attack Works

The IV is included in the ciphertext but is **not protected** by the MAC (since CBC-MAC operates only on the ciphertext blocks, not the IV). The adversary can modify the IV at will without affecting the tag's validity. This is possible precisely because the same key is used: the encryption scheme and MAC scheme are not independent, and the MAC does not cover the IV.

More fundamentally, by modifying the IV, the adversary can decrypt to a **different message** than the one originally encrypted, yet the verification still passes. The MAC tag is effectively computed on the *wrong input* (the ciphertext blocks alone, without the IV), while the encryption operates on $m_i \oplus \text{IV}$. The mismatch between what the MAC authenticates and what the encryption authenticates allows the adversary to manipulate the plaintext without detection.

---

## Summary

| Property | Attack | Advantage |
|----------|--------|-----------|
| **IND-CPA (confidentiality)** | Learn $\tau = E_k(0^n)$ from oracle; use it to distinguish $(x,0^n)$ from $(x,\Delta)$ in challenge | $\approx 1/2$ (non-negligible) |
| **INT-CTXT (integrity)** | Modify IV in a valid ciphertext; tag remains valid, plaintext changes | $1$ (perfect forgery) |

The root cause is the **key reuse**: CBC-MAC is applied to ciphertext blocks that are structurally related to the plaintext through the same key $E_k$. This cross-key relationship creates exploitable algebraic properties (e.g., $c_2 = E_k(c_1)$ for messages ending in $0^n$) that allow the adversary to distinguish and forge. When the encryption and MAC use independent keys, no such algebraic relationship exists between their outputs, and EtM is generically secure.
