# Problem D.2 — Relationship Between RSA Security and Integer Factorisation

## The Core Relationship

The security of the textbook RSA encryption scheme is **based on the assumed computational hardness of the integer factorisation problem (IFP)**, but the precise relationship is one-directional and not fully proven.

---

### 1. Factoring Breaks RSA

If an adversary can efficiently factor the RSA modulus $N = pq$ into its prime factors $p$ and $q$, then the adversary can completely break RSA and decrypt **any** ciphertext. The steps are:

1. **Factor $N$:** Given $N$, compute the two primes $p$ and $q$ such that $N = pq$.

2. **Compute Euler's totient:** Calculate $\varphi(N) = (p - 1)(q - 1)$.

3. **Recover the private exponent:** Since $e$ is publicly known and $\gcd(e, \varphi(N)) = 1$ by construction, compute:
   $$
   d \equiv e^{-1} \pmod{\varphi(N)}
   $$
   using the extended Euclidean algorithm.

4. **Decrypt any ciphertext:** With $(N, d)$, decrypt any ciphertext $C$ via $M = C^d \bmod N$.

**Conclusion:** There is an efficient (polynomial-time) reduction from factoring to RSA key recovery:
$$
\text{Factoring } N \implies \text{Recovering } d \implies \text{Breaking RSA}
$$
Thus, **if integer factorisation can be solved efficiently, then RSA is insecure.** This is the most important direction of the relationship and is the basis for calling RSA's security "based on factoring."

---

### 2. The Converse Is Not Known to Hold

It is **not known** whether breaking RSA (i.e., recovering plaintexts from ciphertexts, or computing the private key $d$, or computing $e$-th roots modulo $N$) is *equivalent* to factoring $N$. In other words:

- **We do not know** whether there exists an efficient algorithm that can decrypt RSA ciphertexts **without** factoring $N$.
- **We do not know** whether RSA is *as hard as* factoring, in the sense that there is a polynomial-time reduction from factoring to the RSA problem in the opposite direction.

The RSA **decryption** problem is: given $(N, e, C)$, compute $M = C^{1/e} \bmod N$. If we can solve this for arbitrary $C$, we can recover private keys. However, no polynomial-time reduction from the RSA problem to integer factorisation is currently known.

---

### 3. Summary of the Reduction Landscape

| Direction | Status | Description |
|-----------|:------:|-------------|
| **Factoring → RSA** | **Proven** | Given an algorithm that factors $N$, we can compute $d$ in polynomial time. |
| **RSA → Factoring** | **Unknown** | It is not known whether an algorithm that solves RSA (deciphers arbitrary ciphertexts) implies an algorithm for factoring. |

This asymmetry means that calling RSA's security "based on factoring" is a **heuristic assumption** rather than a proven equivalence. There could theoretically exist a vulnerability in RSA that does not require factoring.

---

### 4. Practical Implications

1. **The assumption is widely accepted:** Despite the lack of a full equivalence proof, factoring large semiprimes with hundreds or thousands of bits is believed to be computationally infeasible with current (classical) algorithms. The best-known classical factoring algorithm, the **general number field sieve (GNFS)**, runs in sub-exponential time:
   $$
   L_N\left[\tfrac{1}{3}, \sqrt[3]{\tfrac{64}{9}}\right] = \exp\left(\left(\sqrt[3]{\tfrac{64}{9}} + o(1)\right) (\ln N)^{1/3} (\ln \ln N)^{2/3}\right)
   $$
   This makes factoring large RSA moduli (e.g., 2048 bits) infeasible with today's technology.

2. **Quantum threat:** Shor's algorithm can factor integers in **polynomial time** on a quantum computer, which would completely break textbook RSA. This is a major motivation for developing post-quantum cryptography.

3. **Textbook RSA is not IND-CCA secure** (as shown in Question D.1's companion, Question 3C), regardless of the hardness of factoring. Even if factoring is hard, deterministic encryption allows a trivial distinguishing attack. Practical RSA deployments use randomized padding schemes (e.g., OAEP) to achieve IND-CCA security.

---

### 5. Formal Statement

Let:
- $\textsf{Fact}$ be the problem of factoring a random RSA modulus $N = pq$.
- $\textsf{RSA}$ be the problem of computing $e$-th roots modulo $N$ (the RSA problem).
- $\textsf{RSA-Rev}$ be the problem of recovering the private key $d$ given $(N, e)$.

Then:
$$
\textsf{Fact} \leq_P \textsf{RSA-Rev} \leq_P \textsf{RSA}
$$
The first reduction is proven; the second is trivial (if you can compute arbitrary $e$-th roots, you can recover $d$ by encrypting known values). But the reduction $\textsf{RSA} \leq_P \textsf{Fact}$ remains unproven.
