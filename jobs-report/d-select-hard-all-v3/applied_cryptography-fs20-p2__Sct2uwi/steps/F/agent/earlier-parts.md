# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 5

## Question E (5 points)

Show by means of an example involving CBC-mode encryption and CBC-MAC that the EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components. You may consider a restricted message space in your scheme, but you must state clearly what message space your EtM example supports. You should show that your EtM example fails to achieve both confidentiality and integrity, giving details of attacks and adversarial advantages against both notions for your specific EtM example. You do *not* need to establish the security of the symmetric encryption and MAC scheme components, but they should meet appropriate security notions.

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 5

# Problem 2, Question E — EtM with Key Reuse Fails to Provide AE Security

## Problem Setup

We construct an Authenticated Encryption scheme $\mathcal{AE}$ using the **Encrypt-then-MAC (EtM)** composition of CBC-mode symmetric encryption and CBC-MAC, but with a **shared key** $k$ used for both components.

Let $E_k : \{0,1\}^n \to \{0,1\}^n$ be an $n$-bit block cipher (a pseudorandom permutation) keyed by $k \xleftarrow{\$} \{0,1\}^n$, with inverse $D_k$.

### CBC-mode Encryption

For a message $m = (m_1, \ldots, m_\ell)$ of $\ell$ blocks ($m_i \in \{0,1\}^n$):

1. Choose IV $\xleftarrow{\$} \{0,1\}^n$ uniformly at random.
2. $c_1 = E_k(m_1 \oplus \mathit{IV})$
3. $c_i = E_k(m_i \oplus c_{i-1})$ for $i = 2, \ldots, \ell$
4. Output ciphertext $c = (\mathit{IV}, c_1, \ldots, c_\ell)$.

### CBC-MAC (with fixed IV = $0^n$)

For a message $x = (x_1, \ldots, x_r)$ of $r$ blocks:

1. $x_0 = 0^n$ (internal state)
2. $y_1 = E_k(x_1 \oplus x_0) = E_k(x_1)$
3. $y_i = E_k(x_i \oplus y_{i-1})$ for $i = 2, \ldots, r$
4. Output tag $t = y_r$.

### Our EtM Scheme (Same Key)

The key $k$ is shared between encryption and MAC.

- **Message space**: $\mathcal{M} = \{0^n, 1^n\} \cup \{(0^n, 0^n), (0^n, \Delta^n)\}$, where $\Delta^n \in \{0,1\}^n$ is a fixed non-zero block. This space includes both single-block and two-block messages, enabling attacks on both confidentiality and integrity.

- **Encryption** $\mathsf{Enc}_k(m)$ for $m = (m_1, \ldots, m_\ell) \in \mathcal{M}$:
  1. Compute $c = (\mathit{IV}, c_1, \ldots, c_\ell) \leftarrow \text{CBC-Enc}_k(m)$.
  2. Compute $t \leftarrow \text{CBC-MAC}_k(\mathit{IV}, c_1, \ldots, c_\ell)$ (the MAC covers the IV and all ciphertext blocks).
  3. Output authenticated ciphertext $(\mathit{IV}, c_1, \ldots, c_\ell, t)$.

- **Decryption** $\mathsf{Dec}_k(\mathit{IV}, c_1, \ldots, c_\ell, t)$:
  1. Verify $\text{Vfy}_k(\mathit{IV}, c_1, \ldots, c_\ell, t)$.
  2. If verification fails, output $\perp$.
  3. If verification succeeds, decrypt via CBC decryption and output the plaintext.

---

## Attack on IND-CPA (Confidentiality)

### Attack Description

We exploit the fact that for a single-block message $m = 0^n$, the CBC-MAC tag is **independent of the random IV**, because:

- The ciphertext block is $c = E_k(0^n \oplus \mathit{IV}) = E_k(\mathit{IV})$.
- The CBC-MAC of $(\mathit{IV}, c)$ processes two blocks:
  - $y_1 = E_k(\mathit{IV})$
  - $t = E_k(c \oplus y_1) = E_k(E_k(\mathit{IV}) \oplus E_k(\mathit{IV})) = E_k(0^n)$.

Thus, the tag for $m = 0^n$ is always $E_k(0^n)$, a constant value, regardless of the random IV.

### The Adversary's Strategy

1. **Phase 1 (Oracle Queries):** Query $\mathsf{Enc}(0^n)$. Receive $(\mathit{IV}_0, c_0, t_0)$, where:
   - $c_0 = E_k(\mathit{IV}_0)$
   - $t_0 = E_k(0^n)$ (a constant).

2. **Challenge:** Output messages $(m_0, m_1) = (0^n, 1^n)$.

3. **Phase 2 (Distinguishing):** Receive challenge $(\mathit{IV}^*, c^*, t^*)$ where $c^* = E_k(m_b \oplus \mathit{IV}^*)$ and $t^*$ is the corresponding tag.

   - If $b = 0$ ($m_0 = 0^n$): $t^* = E_k(0^n)$ **always**, regardless of $\mathit{IV}^*$.
   - If $b = 1$ ($m_1 = 1^n$): $t^* = E_k(E_k(1^n \oplus \mathit{IV}^*) \oplus E_k(\mathit{IV}^*))$, which is pseudorandom and equals $E_k(0^n)$ only with probability $2^{-n}$.

4. **Decision rule:** If $t^* = t_0$, output $b' = 0$; otherwise output $b' = 1$.

### Advantage Analysis

$$\begin{aligned}
\Pr[b' = b \mid b = 0] &= \Pr[t^* = t_0 \mid b = 0] = 1 \\
\Pr[b' = b \mid b = 1] &= \Pr[t^* \neq t_0 \mid b = 1] \geq 1 - 2^{-n}
\end{aligned}$$

Therefore:

$$\mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| = \left| \frac{1}{2} \cdot 1 + \frac{1}{2} \cdot (1 - 2^{-n}) - \frac{1}{2} \right| = \frac{1}{2} - 2^{-(n+1)} \approx \frac{1}{2}$$

This is a **non-negligible advantage** (constant, approximately $1/2$), which decisively breaks IND-CPA security.

**Intuition:** The CBC-MAC tag for $m = 0^n$ degenerates to a constant because the XOR of the ciphertext block with the first internal state of the CBC-MAC cancels out to $0^n$. This creates an easily distinguishable pattern that the adversary exploits.

---

## Attack on INT-CTXT (Integrity)

### Attack Description

We exploit the structure of CBC-MAC when the same key $k$ is used. The critical observation is that for two-block messages with first block $0^n$, the internal state after the first two blocks of the CBC-MAC (i.e., after processing $(\mathit{IV}, c_1)$) is always $E_k(0^n)$, **independent of $\mathit{IV}$ and the second plaintext block**. This means the CBC-MAC tag of the second block can be "transplanted" from one ciphertext to another.

### Step-by-Step Derivation

For a two-block message $m = (0^n, x)$:

- **CBC-encryption:**
  - $c_1 = E_k(0^n \oplus \mathit{IV}) = E_k(\mathit{IV})$
  - $c_2 = E_k(x \oplus c_1)$

- **CBC-MAC of $(\mathit{IV}, c_1, c_2)$ with fixed IV = $0^n$:**
  - $y_1 = E_k(\mathit{IV} \oplus 0^n) = E_k(\mathit{IV})$
  - $y_2 = E_k(c_1 \oplus y_1) = E_k(E_k(\mathit{IV}) \oplus E_k(\mathit{IV})) = E_k(0^n)$
  - $t = E_k(c_2 \oplus y_2) = E_k(c_2 \oplus E_k(0^n))$

The key property: **$y_2 = E_k(0^n)$ is constant** for all messages in the form $(0^n, x)$, regardless of $\mathit{IV}$ or $x$. The tag is simply $t = E_k(c_2 \oplus E_k(0^n))$.

### The Adversary's Strategy

1. **Query 1:** Request $\mathsf{Enc}(0^n, 0^n)$.
   Receive $(\mathit{IV}_0, c_{1,0}, c_{2,0}, t_0)$:
   - $c_{1,0} = E_k(\mathit{IV}_0)$
   - $c_{2,0} = E_k(0^n \oplus c_{1,0}) = E_k(E_k(\mathit{IV}_0))$
   - $t_0 = E_k(c_{2,0} \oplus E_k(0^n))$

2. **Query 2:** Request $\mathsf{Enc}(0^n, \Delta^n)$.
   Receive $(\mathit{IV}_1, c_{1,1}, c_{2,1}, t_1)$:
   - $c_{1,1} = E_k(\mathit{IV}_1)$
   - $c_{2,1} = E_k(\Delta^n \oplus c_{1,1})$
   - $t_1 = E_k(c_{2,1} \oplus E_k(0^n))$

3. **Forge:** Construct the ciphertext
   $$(\mathit{IV}_0,\; c_{1,0},\; c_{2,1},\; t_1)$$

### Verification of the Forgery

**Decryption succeeds (produces a valid plaintext, not $\perp$):**
- $m_1 = D_k(c_{1,0}) \oplus \mathit{IV}_0 = D_k(E_k(\mathit{IV}_0)) \oplus \mathit{IV}_0 = \mathit{IV}_0 \oplus \mathit{IV}_0 = 0^n$
- $m_2 = D_k(c_{2,1}) \oplus c_{1,0} = D_k(E_k(\Delta^n \oplus c_{1,1})) \oplus c_{1,0} = (\Delta^n \oplus E_k(\mathit{IV}_1)) \oplus E_k(\mathit{IV}_0)$

Thus, $\mathsf{Dec}$ outputs the plaintext $(0^n,\; \Delta^n \oplus E_k(\mathit{IV}_1) \oplus E_k(\mathit{IV}_0))$, which is a valid $n$-bit block string. The decryption does **not** return $\perp$.

**MAC verification passes:**

The CBC-MAC of $(\mathit{IV}_0, c_{1,0}, c_{2,1})$ computes:
- $y_1 = E_k(\mathit{IV}_0)$
- $y_2 = E_k(c_{1,0} \oplus y_1) = E_k(E_k(\mathit{IV}_0) \oplus E_k(\mathit{IV}_0)) = E_k(0^n)$
- $y_3 = E_k(c_{2,1} \oplus y_2) = E_k(c_{2,1} \oplus E_k(0^n))$

From Query 2, we know that $t_1 = E_k(c_{2,1} \oplus E_k(0^n))$ (since $y_2$ was also $E_k(0^n)$ for that message). Therefore:
$$y_3 = E_k(c_{2,1} \oplus E_k(0^n)) = t_1$$

The tag matches! $\mathsf{Vfy}$ returns accept.

**Freshness:**

The forged ciphertext $(\mathit{IV}_0, c_{1,0}, c_{2,1}, t_1)$ was not returned by the encryption oracle:
- It differs from the Query 1 output $(\mathit{IV}_0, c_{1,0}, c_{2,0}, t_0)$ in both $c_2$ and $t$.
- It differs from the Query 2 output $(\mathit{IV}_1, c_{1,1}, c_{2,1}, t_1)$ in $\mathit{IV}$, $c_1$, and the plaintext.
- Since $\mathit{IV}_0 \neq \mathit{IV}_1$ with overwhelming probability (each IV is chosen uniformly at random from $\{0,1\}^n$), the forged ciphertext is fresh.

### Advantage Analysis

The adversary's forgery always succeeds:
$$\mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A}) = \Pr[\mathcal{A}\ \text{wins}] = 1$$

This is a **perfect forgery** with advantage 1, decisively breaking INT-CTXT security.

**Intuition:** The CBC-MAC's internal state after the first two blocks is the same for both queried messages (equal to $E_k(0^n)$), because the first block of the plaintext is always $0^n$, causing a cancellation. This allows the adversary to swap the second ciphertext block from one encryption into another while reusing the corresponding tag, producing a valid but fresh authenticated ciphertext.

---

## Summary

| Notion | Attack | Advantage |
|---|---|---|
| IND-CPA (Confidentiality) | The tag for $m = 0^n$ is always $E_k(0^n)$, creating a distinguishable constant. | $\approx 1/2$ |
| INT-CTXT (Integrity) | CBC-MAC internal state $y_2 = E_k(0^n)$ is identical for all messages with first block $0^n$, enabling block-swapping forgery. | $1$ |

**Root cause of the failure:** CBC-MAC is essentially CBC encryption with IV = $0^n$. When the same key $k$ is shared between CBC encryption (with random IV) and CBC-MAC (with fixed IV = $0^n$), the encryption's ciphertext blocks and the MAC's internal states become mathematically related. The key cancellation at $y_2 = E_k(0^n)$ and the tag constancy for $m = 0^n$ are direct algebraic consequences of this key reuse, which would not exist if independent keys were used for encryption and MAC.
