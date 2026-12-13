# Problem 2, Question E: EtM Fails with Shared Key — CBC-Encryption + CBC-MAC

## 1. The EtM Construction with Shared Key

Let $n$ be the block size of the underlying block cipher $E : \{0,1\}^k \times \{0,1\}^n \to \{0,1\}^n$, which we assume is a permutation.

We define the EtM construction $\Pi_{\textsf{EtM}} = (\textsf{KGen}, \textsf{Encrypt}, \textsf{Decrypt})$ using a **single shared key** $K \in \{0,1\}^k$ for both components.

### CBC-Encryption

For a message $m = (m_1, m_2, \ldots, m_\ell)$ where each $m_i \in \{0,1\}^n$:

$$
c_1 = E_K(m_1 \oplus IV), \quad c_i = E_K(m_i \oplus c_{i-1}) \text{ for } i = 2, \ldots, \ell,
$$

where $IV \xleftarrow{\$} \{0,1\}^n$. The ciphertext is $c = (c_1, c_2, \ldots, c_\ell) \in \{0,1\}^{\ell n}$.

### CBC-MAC

For a message $x = (x_1, x_2, \ldots, x_\ell)$ where each $x_i \in \{0,1\}^n$:

$$
T_0 = 0^n, \quad T_i = E_K(x_i \oplus T_{i-1}) \text{ for } i = 1, \ldots, \ell.
$$

The tag is $t = T_\ell \in \{0,1\}^n$.

### EtM Construction

For a message $m \in \{0,1\}^{2n}$ (exactly two blocks — see message space below):

1. Compute the ciphertext: $c = \textsf{CBC-Enc}_K(m) = (c_1, c_2)$.
2. Compute the tag: $t = \textsf{CBC-MAC}_K(c) = T_2$, where $T_2 = E_K(c_2 \oplus E_K(c_1))$.
3. Output: $(c, t) = (c_1, c_2, T_2)$.

Decryption: Verify $\textsf{Vfy}_K(c, t)$, i.e., check $T_2 = E_K(c_2 \oplus E_K(c_1))$. If valid, compute $m_i = c_i \oplus c_{i-1}$ (with $c_0 = IV$).

### Message Space

We restrict the message space to **exactly two blocks**:

$$
\mathcal{M} = \{0,1\}^{2n}.
$$

That is, every message is a concatenation of exactly two $n$-bit blocks: $m = m_1 \| m_2$, where $m_1, m_2 \in \{0,1\}^n$.

### Security Assumptions on Components

We assume $E_K$ is a **secure block cipher** (a pseudorandom permutation). Under this assumption:
- **CBC-Encryption** with a random, fresh $IV$ for each encryption is IND-CPA secure.
- **CBC-MAC** for **fixed-length** messages (all messages have $\ell = 2$ blocks) is UF-CMA (INT-CTXT) secure.

Both are standard results. However, as we show, these guarantees do **not** compose under a shared key.

---

## 2. Confidentiality Attack (Breaking IND-CPA)

### 2.1 Attack Description

The adversary $\mathcal{A}$ exploits the fact that CBC-MAC is a deterministic function of the ciphertext, and for carefully chosen plaintexts, the tag reveals which plaintext was encrypted.

**Adversary $\mathcal{A}$'s strategy:**

**Step 1 — Learning phase.** Before the challenge, $\mathcal{A}$ queries the encryption oracle with message

$$
m_{\text{learn}} = (0^n, 0^n).
$$

The encryption oracle returns:

$$
\begin{aligned}
c_1 &= E_K(0^n \oplus IV) = E_K(IV), \\
c_2 &= E_K(0^n \oplus c_1) = E_K(c_1),
\end{aligned}
$$

and the CBC-MAC tag is:

$$
\begin{aligned}
T_1 &= E_K(c_1 \oplus 0^n) = E_K(c_1) = c_2, \\
T_2 &= E_K(c_2 \oplus T_1) = E_K(c_2 \oplus c_2) = E_K(0^n).
\end{aligned}
$$

$\mathcal{A}$ learns the value $V_{\text{zero}} = E_K(0^n)$ from this oracle response (the second component of the tag).

**Step 2 — Challenge.** $\mathcal{A}$ submits the following two challenge messages:

$$
m_0 = (0^n, 0^n), \qquad m_1 = (0^n, x^n),
$$

where $x^n \in \{0,1\}^n$ is any non-zero block (e.g., $x^n = 10^{n-1}$).

**Step 3 — Distinguishing.** The challenger picks $b \xleftarrow{\$} \{0,1\}$ and returns $(c^*, t^*)$, where:

- If $b = 0$ ($m_0$):
  $$
  c_1^* = E_K(IV), \quad c_2^* = E_K(c_1^*), \quad t^* = E_K(0^n) = V_{\text{zero}}.
  $$

- If $b = 1$ ($m_1$):
  $$
  c_1^* = E_K(IV), \quad c_2^* = E_K(x^n \oplus c_1^*), \quad t^* = E_K(c_2^* \oplus E_K(c_1^*)) = E_K(E_K(x^n \oplus c_1^*) \oplus E_K(c_1^*)).
  $$

  Since $E_K$ is a bijection and $x^n \neq 0^n$:
  - $E_K(x^n \oplus c_1^*) \neq E_K(c_1^*)$, so $c_2^* \oplus E_K(c_1^*) \neq 0^n$,
  - Therefore $t^* = E_K(\text{non-zero}) \neq E_K(0^n) = V_{\text{zero}}$.

$\mathcal{A}$ checks:
- If $t^* = V_{\text{zero}}$, output $b' = 0$.
- If $t^* \neq V_{\text{zero}}$, output $b' = 1$.

### 2.2 Adversarial Advantage

$$
\begin{aligned}
\Pr[\mathcal{A} \text{ outputs } 1 \mid b = 1] &= 1, \quad \text{(since } t^* \neq V_{\text{zero}} \text{ always for } m_1), \\
\Pr[\mathcal{A} \text{ outputs } 1 \mid b = 0] &= 0, \quad \text{(since } t^* = V_{\text{zero}} \text{ always for } m_0).
\end{aligned}
$$

Therefore, the IND-CPA advantage is:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi_{\textsf{EtM}}}(\mathcal{A}) = \frac{1}{2} \Bigl| 1 - 0 \Bigr| = \frac{1}{2}.
$$

This is a **constant** advantage — far from negligible. The adversary always correctly identifies which message was encrypted.

**Intuition.** The CBC-MAC tag $T_2 = E_K(c_2 \oplus E_K(c_1))$ for the message $m_0 = (0^n, 0^n)$ always simplifies to $E_K(0^n)$ because $c_2 = E_K(c_1)$. This is a **fixed constant** that the adversary can learn from one oracle query. For any other message, the tag differs. Thus the tag leaks complete information about the plaintext, even though the ciphertext itself is IND-CPA secure.

---

## 3. Integrity Attack (Breaking INT-CTXT)

### 3.1 Attack Description

The adversary $\mathcal{A}$ exploits the **CBC-MAC length-extension property**: given a valid tag $t$ for a message $x$, the value $E_K(y \oplus t)$ is a valid tag for the extended message $x \, \| \, y$ (for any block $y$).

This property exists because CBC-MAC is defined recursively:

$$
T_i = E_K(x_i \oplus T_{i-1}),
$$

so appending a new block $y$ simply means computing $T_{\ell+1} = E_K(y \oplus T_\ell) = E_K(y \oplus t)$.

### 3.2 The Attack

**Step 1 — Query.** $\mathcal{A}$ queries the encryption oracle with any two-block message $m = (m_1, m_2) \in \mathcal{M}$, and receives:

$$
(c, t) = (c_1, c_2, T_2),
$$

where:

$$
T_2 = E_K(c_2 \oplus E_K(c_1)).
$$

**Step 2 — Forge.** $\mathcal{A}$ constructs a **three-block** ciphertext and a new tag:

- Choose any block $y \in \{0,1\}^n$. For concreteness, set $y = c_2$.
- Form the forged ciphertext: $c' = (c_1, c_2, y)$ (appending one block).
- Compute the forged tag: $t' = E_K(y \oplus T_2)$.

**Step 3 — Submit.** $\mathcal{A}$ outputs the forgery $(c', t')$.

### 3.3 Verification

The receiver verifies by recomputing CBC-MAC of $c' = (c_1, c_2, y)$:

$$
\begin{aligned}
T'_1 &= E_K(c_1 \oplus 0^n) = E_K(c_1), \\
T'_2 &= E_K(c_2 \oplus T'_1) = E_K(c_2 \oplus E_K(c_1)) = T_2 = t, \\
T'_3 &= E_K(y \oplus T'_2) = E_K(y \oplus t) = t'.
\end{aligned}
$$

Thus $\textsf{Vfy}_K(c', t') = 1$: the verification **succeeds**.

The ciphertext $c' = (c_1, c_2, y)$ is a **fresh** ciphertext (never previously returned by the encryption oracle), because:
- The encryption oracle only ever produces **two-block** ciphertexts.
- $c'$ is a **three-block** ciphertext.

Therefore, $c'$ is not in the set of previously returned ciphertexts.

### 3.4 Adversarial Advantage

The forgery always succeeds:

$$
\text{Adv}^{\text{int-ctxt}}_{\Pi_{\textsf{EtM}}}(\mathcal{A}) = \Pr[\textsf{Vfy}_K(c', t') = 1 \wedge c' \notin S] = 1.
$$

The advantage is **1**, meaning the adversary wins with certainty.

**Intuition.** CBC-MAC is inherently malleable under extension: the tag for any message encodes the running CBC state, and this state can be continued with any new block by an adversary who sees the original tag. Since EtM applies CBC-MAC to the ciphertext as a fixed-length input but does not prevent length extension (the verification treats $c'$ as a valid CBC-encryption of *some* message), the adversary can forge a valid tag for a longer ciphertext that decrypts to a valid message.

---

## 4. Summary of Attacks

| Attack Notion | Adversary | Advantage | Root Cause |
|---|---|---|---|
| **IND-CPA (Confidentiality)** | Tag for $m = (0^n, 0^n)$ is always $E_K(0^n)$ — a constant learnable from one query. Distinguish from any $m$ where the tag differs. | $\frac{1}{2}$ (constant, non-negligible) | CBC-MAC is deterministic and applied to the ciphertext; for special plaintexts, the tag collapses to a fixed constant. |
| **INT-CTXT (Integrity)** | Length-extension: append any block $y$ to the ciphertext and compute $t' = E_K(y \oplus t)$. | $1$ (always succeeds) | CBC-MAC is length-extendable; the tag exposes the CBC state for further computation. |

---

## 5. Why This Fails but EtM with Separate Keys Succeeds

The core problem is **key reuse** combined with the structural properties of CBC:

1. **Confidentiality failure:** When the key is shared, the MAC tag $t = \textsf{CBC-MAC}_K(c)$ is computed with the same key used for encryption. For specific messages, the internal CBC chaining cancels out (e.g., $c_2 = E_K(c_1)$ when $m_2 = 0^n$), producing a tag that depends only on fixed constants ($E_K(0^n)$) and not on the randomness of $IV$. The tag thus leaks deterministic information about the plaintext.

2. **Integrity failure:** The CBC-MAC tag exposes the internal CBC chaining state ($T_\ell$), which can be extended by any adversary who sees the original tag. When the key is shared, the encryption oracle can be queried to obtain valid $(c, t)$ pairs, enabling the length-extension forgery.

With **separate keys** ($K_E$ for encryption, $K_M$ for MAC):
- The confidentiality attack fails because the adversary cannot compute $E_{K_M}(0^n)$ from the encryption oracle (the tag uses $K_M$, not $K_E$).
- The integrity attack still applies to CBC-MAC itself, but in the security game for EtM, the adversary cannot produce a valid tag for a modified ciphertext without knowing $K_M$. In the formal proof (Question D), the adversary would need to forge a CBC-MAC tag, which is infeasible under UF-CMA of the MAC component.

The shared-key scenario demonstrates that EtM is only generically secure when the component schemes use **independent keys**.
