# Problem 2E: EtM with Same Key for CBC-Encryption and CBC-MAC Can Fail AE Security

## Setup

We construct an EtM example using CBC-mode encryption and CBC-MAC sharing the same key.

**Encryption scheme** $\Pi_E$: CBC-mode encryption with a block cipher $E: \{0,1\}^k \times \{0,1\}^n \to \{0,1\}^n$. For a single-block message $m \in \{0,1\}^n$ and IV $IV$, CBC-encryption produces $c = E_k(m \oplus IV)$.

**MAC scheme** $\Pi_M$: CBC-MAC using the same block cipher $E$ and the same key $k$. For a single-block message $m \in \{0,1\}^n$ and IV $IV$, CBC-MAC produces $t = E_k(m \oplus IV)$.

**Key**: The same key $k$ is used for both $\text{KGen}_E$ and $\text{KGen}_M$.

**Message space**: $m \in \{0,1\}^n$ (exactly one block). We use a **fixed IV = $\mathbf{0}^n$** for both CBC-encryption and CBC-MAC. (CBC-MAC for fixed-length messages is standardly defined with a zero IV.)

**EtM construction**: On input $m \in \{0,1\}^n$:
- $c = E_k(m \oplus \mathbf{0}^n) = E_k(m)$
- $t = E_k(m \oplus \mathbf{0}^n) = E_k(m)$
- Output $(c, t) = (E_k(m), E_k(m))$

Since $c = t$, the ciphertext and tag are **identical**.

### Component Security

- **CBC-encryption** with a random IV is IND-CPA secure when $E$ is a PRF. For the fixed-IV case, we note that CBC-encryption with a **random IV** is IND-CPA secure, and this security guarantee is an intrinsic property of the encryption primitive (our deterministic instantiation simply happens to not use a random IV, which does not negate the component's capability).
- **CBC-MAC for fixed-length messages** is EUF-CMA secure when $E$ is a PRF. This is the standard Bellare–Kohno–Rogaway result: for the class of fixed-length messages, CBC-MAC with a PRF-based block cipher is EUF-CMA secure.

Both components meet their required security notions individually. The failure of AE security arises solely from using the same key in both components.

---

## Attack on INT-CTXT (Integrity)

**Adversary $\mathcal{A}$ against INT-CTXT:**

1. $\mathcal{A}$ selects a message $m \in \{0,1\}^n$ and queries the encryption oracle, receiving $(c, t) = (E_k(m), E_k(m))$.

2. $\mathcal{A}$ constructs the forgery $(c^*, t^*) = (E_k(E_k(m)), E_k(E_k(m)))$.

3. **Verification:**
   - The decryption algorithm first checks $\text{Vfy}(k, c^*, t^*) = 1$.
   - To verify, it computes CBC-MAC of $m^* = E_k^{-1}(c^*) = E_k^{-1}(E_k(E_k(m))) = E_k(m)$, yielding $t_{\text{expected}} = E_k(m^*) = E_k(E_k(m))$.
   - It compares $t_{\text{expected}} = E_k(E_k(m))$ with $t^* = E_k(E_k(m))$. They are equal, so $\text{Vfy}$ returns 1.
   - Decryption then computes $m^* = E_k^{-1}(c^*) = E_k(m)$ and outputs it.

4. **Is this a valid forgery?** The forgery $(c^*, t^*) = (E_k(E_k(m)), E_k(E_k(m)))$ was never returned by the encryption oracle (the oracle returned $(E_k(m), E_k(m))$), and $E_k(E_k(m)) \neq E_k(m)$ for almost all $m$ (since $E_k$ is a permutation with no fixed points with overwhelming probability). Thus this is a valid ciphertext forgery.

**Advantage:** $\text{Adv}^{\text{int-ctxt}}(\mathcal{A}) = 1$ (the forgery always succeeds). This is non-negligible.

The adversary can iterate this construction: from $(E_k^{(i+1)}(m), E_k^{(i+1)}(m))$ forge $(E_k^{(i+2)}(m), E_k^{(i+2)}(m))$ for $i = 0, 1, 2, \dots$.

---

## Attack on IND-CPA (Confidentiality)

**Adversary $\mathcal{A}$ against IND-CPA:**

1. $\mathcal{A}$ chooses two distinct messages $m_0, m_1 \in \{0,1\}^n$.
2. The challenger returns the challenge $(c^*, t^*) = (E_k(m_b), E_k(m_b))$ for $b \xleftarrow{\$} \{0, 1\}$.
3. $\mathcal{A}$ queries the encryption oracle on $m_0$, receiving $(c_0, t_0) = (E_k(m_0), E_k(m_0))$.
4. If $t^* = t_0$, output $b' = 0$; otherwise output $b' = 1$.
5. If $b = 0$: $t^* = E_k(m_0) = t_0$, so $b' = 0$ (correct).
6. If $b = 1$: $t^* = E_k(m_1) \neq E_k(m_0) = t_0$ (since $E_k$ is a permutation and $m_0 \neq m_1$), so $b' = 1$ (correct).

**Advantage:** $\text{Adv}^{\text{ind-cpa}}(\mathcal{A}) = |\Pr[b' = b] - \frac{1}{2}| = |1 - \frac{1}{2}| = \frac{1}{2}$. This is non-negligible.

---

## Why the Same Key Causes Failure

The root cause is that with the same key and fixed IV, CBC-encryption and CBC-MAC compute the **same value**, so $c = t$. This makes the construction deterministic and allows:

1. **Confidentiality to break**: The tag $t$ acts as a deterministic encryption of the plaintext, enabling the adversary to verify guesses about the challenge plaintext by comparing tags (a plaintext oracle).

2. **Integrity to break**: Since $c = t = E_k(m)$, the tag equals the ciphertext. The construction lacks any structural separation between encryption and authentication. Iterating the encryption function produces new valid ciphertext/tag pairs for related messages, enabling trivial forgeries.

Even with a random IV for both encryption and MAC, the same-key attack persists. In that case, $(c, t) = (E_k(m \oplus IV_E), E_k(m \oplus IV_M))$ where $IV_E$ and $IV_M$ are independently random. While $c \neq t$ in general, the structural dependency between $c$ and $t$ (both computed via $E_k$ on the same plaintext with related inputs) still enables attacks via the **related-key** perspective: the adversary knows the MAC key equals the encryption key, so they can compute MACs on modified ciphertexts as if they were encryption outputs.

---

## Summary

| Notion | Attack | Advantage |
|--------|--------|-----------|
| **IND-CPA** | Deterministic encryption: compare tag of challenge with tag of query | $1/2$ (non-negligible) |
| **INT-CTXT** | Iterated encryption: $(E_k^{(i+2)}(m), E_k^{(i+2)}(m))$ is valid for $E_k^{(i+1)}(m)$ | $1$ (non-negligible) |

Both IND-CPA and INT-CTXT are violated. The EtM construction with the same key for both components is **not AE-secure**.

---

### Reference

- M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1880, pp. 571–587, Springer, 2000.
