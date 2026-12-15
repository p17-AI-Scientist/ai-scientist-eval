# Problem 2, Question E — EtM with Same Key: Failure Example Using CBC-Enc and CBC-MAC

## 1. Scheme Definitions and Message Space

### Message Space

We define the message space as $\mathcal{M} = \{0, 1\}^\ell$, the set of all $\ell$-bit strings (single-block messages). This is a restricted but standard message space for analyzing block cipher-based schemes.

### Component Schemes

**CBC-Mode Encryption $\mathcal{E} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$:**

For a single-block message $m \in \{0, 1\}^\ell$:
$$\mathsf{Enc}_k(m): \quad iv \xleftarrow{R} \{0, 1\}^\ell, \quad c = m \oplus iv, \quad \text{output } (iv, c).$$
The decryption is $\mathsf{Dec}_k(iv, c) = iv \oplus c$.

This scheme is IND-CPA secure when the underlying block cipher is a secure PRF: the random IV masks $m$ via XOR, and the blocks of the ciphertext are uniformly random and independent of $m$.

**CBC-MAC $\mathcal{M} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$:**

The ciphertext from CBC-Enc is a two-block value $(iv, c)$ where $iv, c \in \{0, 1\}^\ell$. CBC-MAC on a two-block message $(a, b)$ computes:
$$\mathsf{Tag}_k(a, b) = E_k(E_k(a) \oplus b),$$
where $E_k: \{0, 1\}^\ell \to \{0, 1\}^\ell$ is the block cipher under key $k$.

For fixed-length (two-block) messages, CBC-MAC is SUF-CMA secure when $E_k$ is a secure block cipher (PRP/PRF).

### Key Sharing

The critical detail: **the same key $k$ is used for both CBC-Enc and CBC-MAC.** That is, $\mathsf{KGen}_E = \mathsf{KGen}_M = \mathsf{KGen}$ and $k_E = k_M = k \in \{0, 1\}^\lambda$.

### The EtM Construction $\Pi$

$$\mathsf{Enc}_k(m) = ((iv, c), t),$$
where $c = m \oplus iv$ and $t = \mathsf{Tag}_k(iv, c) = E_k(E_k(iv) \oplus c)$.

Substituting $c = m \oplus iv$:
$$t = E_k(E_k(iv) \oplus m \oplus iv).$$

---

## 2. Attack on Confidentiality (IND-CPA)

### The Attack

Adversary $\mathcal{A}$ participates in the IND-CPA game:

1. $\mathcal{A}$ chooses two challenge messages:
   $$m_0 = 0^\ell, \quad m_1 = \delta$$
   where $\delta \in \{0, 1\}^\ell$ is any fixed non-zero string (e.g., $\delta = 10^{\ell-1}$).

2. $\mathcal{A}$ receives the challenge ciphertext $((iv^*, c^*), t^*)$ where $c^* = m_b \oplus iv^*$.

3. $\mathcal{A}$ checks if $c^* = iv^*$:
   - If $c^* = iv^*$, output $b' = 0$.
   - If $c^* \neq iv^*$, output $b' = 1$.

### Analysis

- **If $b = 0$:** $c^* = 0^\ell \oplus iv^* = iv^*$. The check $c^* = iv^*$ succeeds, and $\mathcal{A}$ outputs $0$. Correct.
- **If $b = 1$:** $c^* = \delta \oplus iv^* \neq iv^*$ (since $\delta \neq 0^\ell$). The check $c^* = iv^*$ fails, and $\mathcal{A}$ outputs $1$. Correct.

Thus, $\mathcal{A}$ always guesses correctly:
$$\Pr[b' = b] = 1, \quad \mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{ind-cpa}} = \left|1 - \frac{1}{2}\right| = \frac{1}{2}.$$

This is maximal advantage. The ciphertext block $(iv, c)$ reveals whether $m = 0^\ell$ because when $m = 0^\ell$ we have $c = iv$ (the two blocks are equal), and when $m \neq 0^\ell$ we have $c \neq iv$ (the blocks differ). The adversary trivially distinguishes.

---

## 3. Attack on Integrity (INT-CTXT)

This attack is more subtle and specifically exploits the **key sharing** between CBC-Enc and CBC-MAC.

### The Attack

Adversary $\mathcal{A}$ proceeds as follows:

1. **Encryption query:** $\mathcal{A}$ queries $\mathsf{Enc}_k(0^\ell)$ and receives:
   $$((iv, iv), t) \quad\text{where}\quad t = E_k(E_k(iv) \oplus iv).$$

2. **Algebraic forgery:** $\mathcal{A}$ defines:
   $$y = E_k(iv) \oplus iv, \quad\text{so}\quad t = E_k(y).$$
   
   $\mathcal{A}$ constructs a new IV:
   $$iv^* = iv \oplus t.$$

   Since $t = E_k(y)$ is unknown to $\mathcal{A}$ only in the sense that $\mathcal{A}$ received it from the oracle — $\mathcal{A}$ **does** know $t$ (it was part of the encryption output). So $iv^*$ is known.

   $\mathcal{A}$ computes $x^*$ as follows. $\mathcal{A}$ needs to find $x^*$ such that:
   $$E_k(E_k(iv^*) \oplus x^*) = t.$$

   Since $t = E_k(y)$, by the injectivity of $E_k$:
   $$E_k(iv^*) \oplus x^* = y.$$

   Therefore:
   $$x^* = E_k(iv^*) \oplus y = E_k(iv \oplus t) \oplus E_k(iv) \oplus iv.$$

   $\mathcal{A}$ can compute $x^*$ because $\mathcal{A}$ knows $iv$, $t$, and has access to $E_k$ (the block cipher is public; only the key is secret).

3. **Forgery:** $\mathcal{A}$ submits the forgery:
   $$( (iv^*, x^*), t ).$$

### Correctness

**Verification passes:**
$$\mathsf{Vfy}_k((iv^*, x^*), t) = E_k(E_k(iv^*) \oplus x^*) = E_k(E_k(iv^*) \oplus (E_k(iv^*) \oplus y)) = E_k(y) = t.$$

**The forgery is fresh:** The original ciphertext was $(iv, iv)$ and the forgery ciphertext is $(iv^*, x^*) = (iv \oplus t, x^*)$. Since $t = E_k(y)$ and $E_k$ is a permutation, $t \neq 0$ with overwhelming probability (assuming a random permutation on a large block space). Therefore $iv^* = iv \oplus t \neq iv$, so the forgery is on a different IV and thus a different ciphertext.

**The advantage:**
$$\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{int-ctxt}} = 1.$$

The adversary succeeds with probability 1 after a single encryption query.

---

## 4. Why Key Sharing Breaks the Security Proof

The proof in Question D (Part 1) relies on the reduction having independent control over the encryption key and the MAC key:

- For IND-CPA: the reduction generates its own MAC key $k_M$ and uses it to compute valid tags on challenge ciphertexts, which it receives from the encryption oracle.
- For INT-CTXT: the reduction generates its own encryption key $k_E$ and uses it to produce valid ciphertexts, which it then feeds to its MAC oracle.

With **shared keys** ($k_E = k_M = k$), **neither component can be independently controlled**. The reduction cannot generate $k_M$ separately from $k_E$, and the encryption oracle's key is the same as the MAC oracle's key. This mutual dependence creates the algebraic relation exploited in the integrity attack above, and allows the confidentiality attack because the ciphertext structure directly reflects the shared computation.

---

## Summary

| Property | Status | Advantage | Key Insight |
|----------|--------|-----------|-------------|
| IND-CPA | **Broken** | $1/2$ | When $m = 0^\ell$, $c = iv$, so ciphertext blocks are equal — trivially distinguishable from $m \neq 0^\ell$ |
| INT-CTXT | **Broken** | $1$ | Algebraic forgery exploits $t = E_k(E_k(iv) \oplus iv)$: the adversary derives a valid tag for a new ciphertext using the block cipher's public structure |
| AE-secure | **No** | — | Both IND-CPA and INT-CTXT fail simultaneously |

---

## References

1. M. Bellare and A. Namprete, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 571–587, 2000.
2. M. Bellare, "Introduction to Modern Cryptography," Chapter 8 (Authenticated Encryption), 2006.
3. C. Paar and J. Pelzl, *Understanding Cryptography: A Textbook for Students and Practitioners*, Springer, 2010, Section 10.3.1.
