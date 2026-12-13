# Problem 2E: EtM with CBC-Encryption and CBC-MAC Sharing the Same Key Fails AE Security

## 1. Setup

### Component Schemes

Let $E_k : \{0, 1\}^n \to \{0, 1\}^n$ be a secure block cipher (PRP). We define:

**CBC-Encryption (with random IV):** For a message $m = m_1 \| m_2 \| \dots \| m_\ell$ (each $m_i \in \{0,1\}^n$):

1. Choose $IV \xleftarrow{R} \{0, 1\}^n$.
2. Set $c_0 = IV$.
3. $c_i = E_k(c_{i-1} \oplus m_i)$ for $i = 1, \dots, \ell$.
4. Ciphertext: $(IV, c_1, \dots, c_\ell)$.

CBC-encryption with a random IV is **IND-CPA secure** assuming $E_k$ is a PRP.

**CBC-MAC (for fixed-length messages):** For an input of $\ell$ blocks $B_1 \| B_2 \| \dots \| B_\ell$:

1. Set $t_0 = 0^n$.
2. $t_i = E_k(t_{i-1} \oplus B_i)$ for $i = 1, \dots, \ell$.
3. Tag: $t_\ell$.

For fixed-length inputs, CBC-MAC is **EUF-CMA secure** assuming $E_k$ is a PRP.

### The EtM Construction with Shared Key

The key space is $\{0, 1\}^n$. A single key $k$ is used for both CBC-encryption and CBC-MAC.

The EtM scheme $\Pi_{\mathsf{EtM}} = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ operates as follows:

- **Key generation:** $k \xleftarrow{R} \{0, 1\}^n$. (Only one key, shared by both primitives.)

- **Encryption of $m = m_1 \| \dots \| m_\ell$ ($\ell$ blocks):**
  1. CBC-encrypt: $(IV, c_1, \dots, c_\ell) \leftarrow \mathsf{CBC}_E^k(m)$.
  2. CBC-MAC: $T \leftarrow \mathsf{CBCMAC}_k(IV, c_1, \dots, c_\ell)$.
  3. Output AE ciphertext: $(IV, c_1, \dots, c_\ell, T)$.

- **Decryption of $(IV, c_1, \dots, c_\ell, T)$:**
  1. If $\mathsf{CBCMAC}_k(IV, c_1, \dots, c_\ell) \neq T$, return $\bot$.
  2. Return $\mathsf{CBC}_E^{-k}(IV, c_1, \dots, c_\ell)$.

### Message Space

We consider a **restricted message space** consisting of messages of exactly **one or two blocks**:
$$\mathcal{M} = \{0, 1\}^n \cup \{0, 1\}^{2n}.$$

The block size $n$ is assumed to be at least 64 (so $2^{-n}$ is negligible).

### Security of Components

Both components meet their respective security notions independently:
- **CBC-encryption with random IV** is IND-CPA secure for any PRP $E_k$.
- **CBC-MAC for fixed-length messages** is EUF-CMA secure for any PRP $E_k$.

The failure arises **only** when the same key is shared between the two primitives in the EtM composition.

---

## 2. Failure of Integrity (INT-CTXT Attack — Message Extension)

### The Attack

The adversary $\mathcal{A}$ exploits the **message extension** property of CBC-MAC.

**Step 1: Query the encryption oracle for a one-block message.**

$$\mathcal{A} \text{ queries } \mathsf{Enc}_k(0^n) \text{ and receives } (IV, c_1, T).$$

The components of this ciphertext are:
- $c_1 = E_k(IV \oplus 0^n) = E_k(IV)$ (CBC-encryption of $0^n$).
- $T = \mathsf{CBCMAC}_k(IV, c_1)$, computed as:
  $$t_0 = 0^n, \quad t_1 = E_k(0^n \oplus IV) = E_k(IV), \quad T = E_k(t_1 \oplus c_1) = E_k(E_k(IV) \oplus c_1) = E_k(E_k(IV) \oplus E_k(IV)) = E_k(0^n).$$

Thus **$T = E_k(0^n)$**, a constant that depends only on the key, not on $IV$.

**Step 2: Forge a two-block ciphertext.**

$$\mathcal{A} \text{ constructs the following two-block EtM ciphertext:}$$

$$(IV, c_1, c_2 = T,\; T_{\text{tag}} = T).$$

That is, the adversary takes the original two ciphertext blocks $(IV, c_1)$ from the one-block message and appends $c_2 = T = E_k(0^n)$ as a second ciphertext block, while reusing the same tag $T$.

**Step 3: Verification succeeds.**

The decryption algorithm verifies the tag by computing CBC-MAC of $(IV, c_1, T)$:
- $t_0 = 0^n$
- $t_1 = E_k(0^n \oplus IV) = E_k(IV)$
- $t_2 = E_k(t_1 \oplus c_1) = E_k(E_k(IV) \oplus c_1) = E_k(E_k(IV) \oplus E_k(IV)) = E_k(0^n) = T$
- $T_{\text{computed}} = E_k(t_2 \oplus c_2) = E_k(T \oplus T) = E_k(0^n) = T$

The computed tag equals $T$, so verification succeeds: the decrypted plaintext is $(0^n, m_2)$ for $m_2 = c_1 \oplus 0^n = c_1 = E_k(IV)$.

**Step 4: The forgery is valid.**

The original ciphertext was $(IV, c_1, T)$ (a one-block ciphertext plus tag). The forged ciphertext is $(IV, c_1, T, T)$ (a two-block ciphertext plus tag). These are **distinct ciphertexts** because they contain different numbers of ciphertext blocks. The forgery was never returned by the encryption oracle, satisfying the INT-CTXT condition.

### Adversarial Advantage

The adversary succeeds with probability **1**:

$$\mathbf{Adv}_{\Pi_{\mathsf{EtM}}}^{\mathsf{int-ctxt}}(\mathcal{A}) = 1.$$

This is the maximum possible advantage, clearly non-negligible.

---

## 3. Failure of Confidentiality (IND-CPA Attack)

### The Attack

The adversary exploits the fact that the **CBC-MAC tag for $m = 0^n$ is constant** (independent of the random IV), while tags for other messages are pseudorandom.

**Step 1: Pre-query to learn the special tag value.**

$$\mathcal{A} \text{ queries } \mathsf{Enc}_k(0^n) \text{ and receives } (IV, c_1, T_{\text{known}}).$$

As shown above, $T_{\text{known}} = E_k(0^n)$.

**Step 2: Choose challenge messages.**

$$\mathcal{A} \text{ outputs the challenge pair: } (m_0 = 0^n,\; m_1 = \Delta),$$

where $\Delta \in \{0, 1\}^n$ is any non-zero block (e.g., $\Delta = 10^{n-1}$).

**Step 3: Process the challenge ciphertext.**

The adversary receives $(IV^*, c^*, T^*)$ from the challenger:

- **If $b = 0$ (message is $0^n$):**
  $$T^* = E_k(0^n) = T_{\text{known}}.$$

- **If $b = 1$ (message is $\Delta$):**
  $$T^* = E_k(E_k(IV^*) \oplus c^*) = E_k(E_k(IV^*) \oplus E_k(IV^* \oplus \Delta)).$$
  Since $E_k$ is a permutation and $\Delta \neq 0$, we have $IV^* \neq IV^* \oplus \Delta$, so $E_k(IV^*) \neq E_k(IV^* \oplus \Delta)$, and thus $E_k(IV^*) \oplus E_k(IV^* \oplus \Delta) \neq 0$. Therefore:
  $$T^* = E_k(\text{non-zero}) \neq E_k(0^n) = T_{\text{known}}.$$
  (This holds with probability 1 because $E_k$ is a permutation: $E_k(x) = E_k(0^n)$ implies $x = 0^n$.)

**Step 4: Guess.**

- If $T^* = T_{\text{known}}$, output $0$.
- If $T^* \neq T_{\text{known}}$, output $1$.

### Analysis

$$\Pr[\mathcal{A} \text{ wins}] = \frac{1}{2} \cdot \Pr[b' = b \mid b = 0] + \frac{1}{2} \cdot \Pr[b' = b \mid b = 1] = \frac{1}{2} \cdot 1 + \frac{1}{2} \cdot 1 = 1.$$

The adversary's advantage is:

$$\mathbf{Adv}_{\Pi_{\mathsf{EtM}}}^{\mathsf{ind-cpa}}(\mathcal{A}) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}.$$

This is a **constant non-negligible advantage** (exactly $1/2$), which means the EtM construction with CBC-encryption and CBC-MAC sharing the same key is not IND-CPA secure.

### Why This Works

The core issue is that the CBC-MAC tag $T = E_k(E_k(IV) \oplus E_k(IV \oplus m))$ for a one-block message evaluates to the constant $E_k(0^n)$ when $m = 0^n$, regardless of the random IV. This is because the inner XOR cancels perfectly: $E_k(IV) \oplus E_k(IV \oplus 0^n) = E_k(IV) \oplus E_k(IV) = 0$. For any $m \neq 0^n$, the XOR $E_k(IV) \oplus E_k(IV \oplus m)$ is always non-zero, so the tag never equals $E_k(0^n)$. The tag thus **reveals whether the plaintext is the all-zero block**.

---

## 4. Summary

| Notion | Attack | Key Idea | Advantage |
|---|---|---|---|
| **INT-CTXT (Integrity)** | Message extension: append $c_2 = T = E_k(0^n)$ to $(IV, c_1)$ and reuse tag $T$ | CBC-MAC tag for $(IV, E_k(IV))$ is $E_k(0^n)$, and CBC-MAC of $(IV, E_k(IV), E_k(0^n))$ also yields $E_k(0^n)$ | **1** |
| **IND-CPA (Confidentiality)** | Compare challenge tag to $E_k(0^n)$ (learned from pre-query on $0^n$) | Tag for $m = 0^n$ is always $E_k(0^n)$; tag for $m \neq 0^n$ is never $E_k(0^n)$ | **1/2** |

### Root Cause

The failure stems from **key reuse** between CBC-encryption and CBC-MAC. When the same key is used, the block cipher operations in the CBC-MAC tag computation operate on the same ciphertext blocks that CBC-encryption produced, creating algebraic relationships between the tag and the plaintext that an adversary can exploit. Specifically:

1. The CBC-MAC tag involves the same $E_k$ operations as the CBC-encryption, and when $m = 0^n$, the XOR in the CBC-MAC computation cancels the $E_k$ output from the encryption, producing a tag that reveals nothing about the IV but is fully determined by the key.
2. The deterministic nature of CBC-MAC, combined with the known structure of CBC-encryption, allows the adversary to forge valid tags through message extension (for integrity) and to distinguish messages based on their tags (for confidentiality).

This demonstrates that **generic composition requires domain separation** — in particular, the encryption and MAC components must use **independent keys** and, ideally, domain-separated tag formats. The EtM construction with separate keys and a secure MAC is generically secure (as shown in Question D); the key reuse is what breaks the security.
