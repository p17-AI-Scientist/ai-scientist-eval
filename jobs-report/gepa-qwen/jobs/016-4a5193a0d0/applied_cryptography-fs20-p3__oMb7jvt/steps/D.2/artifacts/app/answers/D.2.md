# Problem 3 — Question D.2: Security of Textbook RSA and the Integer Factorisation Problem

## Relationship Between RSA Security and Integer Factorisation

The security of textbook RSA rests on the assumption that factoring the modulus $N = pq$ is computationally infeasible. The relationship between RSA security and the integer factorisation problem (IFP) is best understood by considering two directions:

---

### 1. Factorisation Is **Sufficient** to Break RSA

If an adversary can factor $N$ into its prime components $p$ and $q$, then the adversary can break the scheme **completely** by computing the secret key $d$. The steps are:

1. **Factor $N$:** Given $N$, compute $p$ and $q$ such that $N = pq$.
2. **Compute Euler's totient:** Calculate $\varphi(N) = (p-1)(q-1)$.
3. **Recover the private exponent:** Compute $d = e^{-1} \bmod{\varphi(N)}$ using the extended Euclidean algorithm.

Once $d$ is known, the adversary possesses the complete private key and can decrypt **any** ciphertext. Therefore, an efficient algorithm for integer factorisation would yield an efficient algorithm for breaking textbook RSA. In formal terms:

$$\text{If IFP is easy} \;\Rightarrow\; \text{RSA is broken.}$$

This shows that factoring is **at least as hard as** (or potentially harder than) breaking RSA: if you can factor, you can certainly recover the private key.

---

### 2. Breaking RSA Does **Not** Necessarily Imply Factorisation (Open Problem)

The converse — whether being able to break RSA (i.e., recover plaintexts from ciphertexts, or recover the private key) is **equivalent** in difficulty to factoring — is a major open problem in cryptography. Specifically:

- It is **not known** whether there exists an efficient algorithm that can compute $d$ (or equivalently, that can decrypt arbitrary RSA ciphertexts) **without** knowing $p$ and $q$.
- A **randomised reduction** from RSA to factoring is known: given an efficient algorithm for computing the RSA function $C^d \bmod N$, one can construct a probabilistic polynomial-time algorithm that factors $N$. This result, due to Miller (1976), shows that if RSA can be broken with non-negligible probability, then factoring can be done in expected polynomial time.
- However, a **deterministic** reduction from arbitrary RSA attacks to factoring remains unknown. It is possible (though widely believed not to be the case) that RSA could be broken without factoring being easy.

In summary, the equivalence between RSA security and integer factorisation is **not proven** but is **widely conjectured** to hold.

---

### 3. The RSA Problem and Its Independence from Factorisation

There is a distinct computational problem called the **RSA problem**, which is: given $(N, e)$ and a ciphertext $C = M^e \bmod N$, recover the plaintext $M$ for an arbitrary $C$. The relationships among these problems can be summarised as:

| Problem | Description | Status |
|---|---|---|
| **Integer Factorisation** | Given $N = pq$, recover $p$ and $q$ | No known polynomial-time classical algorithm |
| **RSA Problem** | Given $(N, e, M^e \bmod N)$, recover $M$ | Not known to be reducible to or from IFP deterministically |
| **RSA Key Recovery** | Given $(N, e)$, compute $d$ | Polynomial-time reducible to factoring; no known inverse reduction |

The hierarchy of known reductions is:

$$\text{Factorisation} \;\longrightarrow\; \text{Key Recovery} \;\longrightarrow\; \text{Plaintext Recovery (RSA Problem)}$$

That is, factoring implies key recovery, which implies being able to solve the RSA problem (recover the plaintext). The reverse implications are not known to hold.

---

### Summary

The security of textbook RSA is **based on** the hardness of integer factorisation because:

1. **Factorising $N$ directly yields the secret key $d$**, completely breaking the scheme.
2. **No better attack is known:** All practical attacks against RSA reduce to factoring.
3. **The equivalence is conjectured, not proven:** It is not known whether RSA can be broken without factoring, but the absence of any alternative attacks gives strong empirical confidence that factoring is the core difficulty underlying RSA security.

This dependence on factorisation is why RSA key sizes must grow as factoring algorithms (such as the General Number Field Sieve) improve, keeping the problem computationally infeasible.
