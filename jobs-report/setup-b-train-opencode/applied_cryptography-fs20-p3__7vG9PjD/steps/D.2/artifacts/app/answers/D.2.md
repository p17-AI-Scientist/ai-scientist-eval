# Question D.2 — RSA Security and the Integer Factorisation Problem

## The Relationship Between RSA Security and Integer Factorisation

The security of the textbook RSA encryption scheme is directly linked to the hardness of the **integer factorisation problem** (IFP). This relationship is two-fold:

1. **If integer factorisation is easy, then RSA is broken.**
2. **Whether breaking RSA is *equivalent* to integer factorisation is an open question.**

We discuss each direction below.

---

### 1. Factoring Implies Breaking RSA (Reduction from RSA to Factoring)

This direction is straightforward and goes by a **polynomial-time reduction** from factoring to breaking RSA.

**Reduction algorithm:**

Let $\mathcal{A}$ be an adversary that, given a public RSA key $(N, e)$, can recover plaintexts from ciphertexts (i.e., break RSA). We construct an adversary $\mathcal{F}$ that factors $N$ using $\mathcal{A}$ as a subroutine:

1. $\mathcal{F}$ receives $N = pq$ as input, where $p$ and $q$ are large primes.
2. $\mathcal{F}$ chooses a random exponent $e$ coprime to $\lambda(N)$ (or equivalently to $\phi(N)$) and computes $d \equiv e^{-1} \pmod{\lambda(N)}$ **only if** $\mathcal{F}$ can compute $\lambda(N)$.
3. To obtain $\lambda(N)$ or $\phi(N)$, $\mathcal{F}$ factors $N$ — but that is precisely what $\mathcal{F}$ is trying to do. So instead, the argument runs in the other direction:

**Correct direction of the reduction:** If an adversary $\mathcal{F}$ can **factor $N$**, then $\mathcal{F}$ can compute $\phi(N) = (p-1)(q-1)$ or $\lambda(N) = \text{lcm}(p-1, q-1)$, and from there compute the private exponent $d \equiv e^{-1} \pmod{\lambda(N)}$ via the extended Euclidean algorithm. With $d$ in hand, $\mathcal{F}$ can decrypt *any* ciphertext $C$ by computing $C^{\,d} \bmod N$.

**Conclusion:** Factoring $N$ is *sufficient* to break RSA. Formally, there is a polynomial-time reduction:

$$\text{Factoring}(N) \;\Rightarrow\; \text{Recovering } d \;\Rightarrow\; \text{Breaking RSA}$$

Therefore, if the integer factorisation problem is easy (i.e., if efficient factoring algorithms exist), then RSA is completely insecure.

**Quantitative relationship:** If the best known factoring algorithm runs in time $L_N[1/3, c] = \exp\big((c + o(1))(\ln N)^{1/3}(\ln\ln N)^{2/3}\big)$ (the general number field sieve, the state-of-the-art), then breaking RSA would take time proportional to the factoring time. There is no polynomial-time factoring algorithm known on either classical or quantum computers (though Shor's algorithm on a sufficiently powerful quantum computer would solve factoring in polynomial time $O((\log N)^3)$).

---

### 2. Is Breaking RSA *Equivalent* to Factoring?

The converse direction — that **breaking RSA is as hard as factoring** — is much more subtle. That is, we would like to show that *any* efficient algorithm that breaks RSA (even one that only recovers *some* information about the plaintext, not necessarily the full private key) can be used to factor $N$ efficiently.

**This equivalence has not been proven.** In cryptographic terminology, we say that "RSA is *not known* to be provably as hard as factoring."

Here is what is known:

- **RSA key recovery is equivalent to factoring:** If an adversary can compute $d$ from $(N, e)$ for *all* or a *randomly chosen* $e$, then that adversary can be used to factor $N$ with high probability. This was shown by Miller (1976) and later strengthened by others. Specifically, given $(N, e, d)$ where $ed \equiv 1 \pmod{\lambda(N)}$, one can factor $N$ with non-negligible probability in polynomial time by exploiting the fact that $ed - 1$ is a multiple of $\lambda(N)$, and a multiple of $\lambda(N)$ is a multiple of both $p-1$ and $q-1$. One can then use this to find a non-trivial square root of unity modulo $N$, which yields the factors.

- **RSA *decryption* is *not known* to be equivalent to factoring:** It is not known whether an adversary who can decrypt *arbitrary* ciphertexts (even with high probability) can always be converted into a factoring algorithm. There could exist a polynomial-time algorithm that decrypts RSA ciphertexts without ever computing $d$ or factoring $N$.

- **Partial information about the plaintext is *not known* to be as hard as factoring:** Even weaker notions — such as recovering the least significant bit of a plaintext, or recovering any single bit of the plaintext — are **not known** to be as hard as factoring. While there are results showing that for *textbook RSA*, recovering certain bits (e.g., most significant bits) is hard if factoring is hard, the general case for *all* bit positions remains open.

- **For randomized RSA (e.g., with padding), the situation differs:** Real-world RSA implementations use randomized padding schemes (RSAES-OAEP, RSAES-PKCS1-v1_5) that provide IND-CCA2 security. In the **random oracle model**, RSAES-OAEP can be proven secure under the RSA assumption (that inverting $x \mapsto x^e \bmod N$ is hard), but this is still a *weaker* assumption than factoring.

---

### 3. The RSA Assumption

In modern cryptographic practice, the security of RSA-based schemes is typically formalised via the **RSA assumption**, which is strictly weaker than the factoring assumption:

> **RSA assumption:** Given $(N, e)$ and a uniformly random ciphertext $C = M^{\,e} \bmod N$ for a uniformly random message $M \in \mathbb{Z}_N^*$, it is computationally infeasible to compute $M$.

The factoring assumption implies the RSA assumption (since factoring lets you compute $d$ and invert the map), but the converse is not known. Therefore, the RSA assumption is a **weaker, more minimal** hardness assumption on which to base RSA-based protocols.

---

### Summary

| Direction | Status |
|---|---|
| Factoring $\Rightarrow$ Breaking RSA | **Proven** — polynomial-time reduction |
| Breaking RSA $\Rightarrow$ Factoring (key recovery) | **Proven** — given $d$, can factor with high probability |
| Breaking RSA (decryption) $\Rightarrow$ Factoring | **Open** — not known to hold |
| Partial information $\Rightarrow$ Factoring | **Open** — not known to hold in general |

The bottom line: the security of textbook RSA is **at least as strong as** the integer factorisation problem (since factoring breaks it), but it is **not known to be exactly as strong as** factoring (since no proof exists that breaking RSA implies factoring). This leaves open the possibility that RSA could be broken by an algorithm that does not factor $N$ — a possibility that remains a major open question in cryptography.
