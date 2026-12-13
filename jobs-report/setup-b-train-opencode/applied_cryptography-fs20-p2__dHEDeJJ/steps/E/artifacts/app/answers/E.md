# Problem 2 — Authenticated Encryption (AE)

## Question E

---

### 1. Construction and Message Space

We construct the following EtM scheme.

**Component schemes:**

- **CBC encryption** $\mathsf{CBC}$ with block cipher $E_k : \{0, 1\}^n \to \{0, 1\}^n$, key $k$, and a random IV $\in \{0,1\}^n$:

  For a two-block message $m = (m_1, m_2) \in \{0,1\}^n \times \{0,1\}^n$:
  $$c_1 = E_k(m_1 \oplus IV), \qquad c_2 = E_k(m_2 \oplus c_1).$$
  Ciphertext output: $(IV, c_1, c_2)$.

- **CBC-MAC** with the **same block cipher** $E_k$ and the **same key** $k$, using zero IV for the MAC, applied to the two ciphertext blocks $(c_1, c_2)$:
  $$T_1 = E_k(c_1), \qquad T_2 = E_k(c_2 \oplus T_1), \qquad \text{tag } t = T_2.$$

**The EtM composition $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$:**

1. $\mathsf{KGen}(1^\lambda)$ outputs a single key $k$.
2. $\mathsf{Enc}_k(m)$ computes $c_1, c_2$ as above, computes $t = E_k(c_2 \oplus E_k(c_1))$, and outputs $\gamma = (IV, c_1, c_2, t)$.
3. $\mathsf{Dec}_k(IV, c_1, c_2, t)$ first verifies $t \stackrel{?}{=} E_k(c_2 \oplus E_k(c_1))$; if valid, outputs $m = (\mathsf{dec}(c_1) \oplus IV, \mathsf{dec}(c_2) \oplus c_1)$ where $\mathsf{dec} = E_k^{-1}$; otherwise outputs $\bot$.

**Message space:** $\mathcal{M} = \{0,1\}^n \times \{0,1\}^n$ (fixed-length, two-block messages).

**Security assumptions on the components (with the key reused):**

- The block cipher $E_k$ is a **pseudorandom permutation (PRP)**, which implies:
  - CBC encryption with random IV is IND-CPA secure (standard result).
  - CBC-MAC on fixed-length inputs is SUF-CMA secure for **fixed-length** inputs (standard result).
- The **only** assumption violated is key separation: the same $k$ is used for both encryption and MAC.

---

### 2. A Critical Structural Property

For any message $m = (m_1, 0^n)$ (second block is all zeros):
$$c_2 = E_k(0^n \oplus c_1) = E_k(c_1).$$
The CBC-MAC tag is therefore:
$$t = E_k(c_2 \oplus E_k(c_1)) = E_k(E_k(c_1) \oplus E_k(c_1)) = E_k(0^n).$$

**Key observation: the tag is always $E_k(0^n)$, independent of $m_1$, $IV$, and $c_1$.**

---

### 3. Attack on Confidentiality (IND-CPA)

We exhibit a PPT adversary $\mathcal{A}$ that distinguishes encryptions of two specific messages with overwhelming advantage.

**Adversary $\mathcal{A}$:**

1. **Learning phase:** Query $\mathsf{Enc}_k(0^n, 0^n)$ to obtain $(IV_0, c_{0,1}, c_{0,2}, t_0)$.
   - By the property above, $t_0 = E_k(0^n)$.
   - The adversary stores $t^* \leftarrow t_0$.

2. **Challenge phase:** Query the $\mathsf{LR}$ oracle with $(m_0, m_1) = \bigl((0^n, 0^n), (0^n, \delta)\bigr)$ where $\delta \in \{0,1\}^n$ is any fixed non-zero $n$-bit string (e.g., $\delta = 0^{n-1}1$).
   - Receive $(IV_b, c_1, c_2, t_b)$ where $b$ is the challenge bit.

3. **Decision:**
   - If $t_b = t^*$, output $b' = 0$.
   - If $t_b \neq t^*$, output $b' = 1$.

**Analysis:**

- **If $b = 0$:** The challenge message is $(0^n, 0^n)$, so $t_b = E_k(0^n) = t^*$. The adversary outputs $b' = 0 = b$. Correct.
- **If $b = 1$:** The challenge message is $(0^n, \delta)$ with $\delta \neq 0^n$. Then:
  $$c_1 = E_k(0^n \oplus IV_1) = E_k(IV_1), \qquad c_2 = E_k(\delta \oplus c_1) = E_k(\delta \oplus E_k(IV_1)),$$
  and
  $$t_b = E_k(c_2 \oplus E_k(c_1)) = E_k\bigl(E_k(\delta \oplus E_k(IV_1)) \oplus E_k(E_k(IV_1))\bigr).$$
  For $t_b$ to equal $E_k(0^n)$, we would need $E_k(\delta \oplus E_k(IV_1)) \oplus E_k(E_k(IV_1)) = 0^n$, which implies $\delta \oplus E_k(IV_1) = E_k(IV_1)$ by injectivity of $E_k$, hence $\delta = 0^n$ — a contradiction.
  
  Therefore $t_b \neq E_k(0^n) = t^*$ with probability 1. The adversary outputs $b' = 1 = b$. Correct.

The adversary makes 2 queries and wins with probability 1:
$$\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{A}) \;=\; \Bigl| \Pr[b' = b] - \tfrac{1}{2} \Bigr| \cdot 2 \;=\; 1.$$

The advantage is maximal (not negligible). Hence $\Pi$ is **not IND-CPA secure**.

---

### 4. Attack on Integrity (INT-CTXT)

We now exhibit a PPT adversary $\mathcal{B}$ that produces a valid forgery with overwhelming probability.

**Adversary $\mathcal{B}$:**

1. **Query phase:** Query $\mathsf{Enc}_k(m_1, 0^n)$ for an arbitrary $m_1 \in \{0,1\}^n$.
   - Receive $(IV, c_1, c_2, t)$ where $c_2 = E_k(c_1)$ and $t = E_k(0^n)$.

2. **Forgery:** Choose any IV' $\in \{0,1\}^n$ with IV' $\neq$ IV (the probability that IV' = IV is $1/2^n$, negligible for large $n$; the adversary can simply flip the last bit of $IV$).
   - Construct the ciphertext $\gamma^* = (IV', c_1, c_2, t)$.
   - Output $\gamma^*$ as the forgery.

**Analysis of validity:**

The decryption algorithm first verifies the tag:
$$\mathsf{Vfy}_k(c_1, c_2, t) \;\text{checks}\; t \stackrel{?}{=} E_k(c_2 \oplus E_k(c_1)).$$
Since $c_2 = E_k(c_1)$, we have $E_k(c_2 \oplus E_k(c_1)) = E_k(E_k(c_1) \oplus E_k(c_1)) = E_k(0^n) = t$. The tag **verifies successfully**.

The decryption algorithm then outputs the plaintext:
$$m_1^* = \mathsf{dec}(c_1) \oplus IV' = (m_1 \oplus IV) \oplus IV' = m_1 \oplus IV \oplus IV',$$
$$m_2^* = \mathsf{dec}(c_2) \oplus c_1 = (0^n \oplus c_1) \oplus c_1 = 0^n.$$
The decrypted message is $(m_1 \oplus IV \oplus IV', 0^n)$, which is well-defined.

**Analysis of freshness:**

The forgery $(IV', c_1, c_2, t)$ was **not** produced by the encryption oracle:
- The oracle outputs a fresh random IV with each query.
- The original ciphertext used IV; the forgery uses IV' $\neq$ IV.
- Since $c_1 = E_k(m_1 \oplus IV)$ and $c_2 = E_k(c_1)$ are determined by the oracle's output and $IV \neq IV'$, the full ciphertext $(IV', c_1, c_2, t)$ differs from the oracle's output on the IV component.

Hence $\gamma^*$ is a valid, fresh ciphertext. The adversary wins the INT-CTXT game.

The adversary makes 1 encryption query, performs only XOR operations and one comparison, and succeeds with probability $1 - 1/2^n$:
$$\mathsf{Adv}_{\Pi}^{\mathsf{int\text{-}ctxt}}(\mathcal{B}) \;=\; \Pr[\text{forge}] \;=\; 1 - \frac{1}{2^n}.$$

This advantage is non-negligible (essentially 1). Hence $\Pi$ is **not INT-CTXT secure**.

---

### 5. Why the Attacks Work — Root Cause

Both attacks exploit the same structural flaw: using the **same key** for CBC encryption and CBC-MAC causes the tag computation to be algebraically related to the encryption, creating correlations that the adversary can exploit.

- **Confidentiality break:** The tag for messages of the form $(m, 0^n)$ is constant ($E_k(0^n)$) regardless of $m$ or the IV, because the CBC encryption and CBC-MAC operations on the second block cancel out. A single reference encryption reveals the "universal" tag, allowing immediate distinction.

- **Integrity break:** The tag depends only on the ciphertext blocks $(c_1, c_2)$, not on the IV. An adversary can reuse a valid $(c_1, c_2, t)$ triple with a fresh IV to create a new valid ciphertext that decrypts to a different (but valid) message. This works because the tag verifies independently of the IV, and $(c_1, c_2)$ remains a valid encryption of some message under any IV.

Both attacks require the key reuse. With independent keys $k_E$ and $k_M$, the tag $E_{k_M}(c_2 \oplus E_{k_M}(c_1))$ would be computed under a different key than the encryption, breaking the algebraic relationship that enables both attacks.
