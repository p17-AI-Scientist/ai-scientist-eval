# Relationship Between RSA Security and Integer Factorisation

## Definitions

- **Integer factorisation problem**: Given a composite integer $N = pq$ (where $p, q$ are distinct large primes), recover the prime factors $p$ and $q$.
- **RSA inversion problem**: Given $(N, e, C)$ where $C \equiv M^e \pmod{N}$, recover the plaintext $M$ (without knowledge of $p, q$ or $d$).
- **Reducing factoring to RSA inversion**: Showing that if we have an algorithm (oracle) that inverts RSA, we can use it to factor $N$.

## Main Result

The security of textbook RSA is **at least as hard** as integer factorisation, and in a quantitative sense these problems are tightly related — but they are **not known to be provably equivalent**.

---

### 1. Factoring allows RSA to be broken (factoring $\Rightarrow$ RSA inversion)

This direction is straightforward. Given $N = pq$ and the public exponent $e$:

1. Factor $N$ to obtain $p$ and $q$.
2. Compute $\phi(N) = (p-1)(q-1)$.
3. Compute the private exponent $d$ such that $ed \equiv 1 \pmod{\phi(N)}$ (using the extended Euclidean algorithm, since $\gcd(e, \phi(N)) = 1$).
4. For any ciphertext $C$, recover $M \equiv C^d \pmod{N}$.

Thus, if integer factorisation is easy, RSA is completely broken.

---

### 2. Breaking RSA is at least as hard as factoring

This direction is subtler. It is **not known** whether an efficient algorithm for general RSA inversion would yield an efficient algorithm for factoring. That is, no proof exists that RSA $\leq_{P}^{\text{red}}$ factoring.

However, the following important result holds (Goldwasser, Micali, and Rivest, 1988):

> **Theorem (GMR).** Let $N = pq$ be an RSA modulus. If there exists an algorithm that, on a non-negligible fraction of random inputs $C$, computes an $e$-th root of $C$ modulo $N$, then there exists a probabilistic polynomial-time algorithm that factors $N$.

More precisely, if one can inverts RSA on a non-negligible fraction of messages (i.e., with non-negligible probability over the choice of message), one can factor $N$ in expected polynomial time. This means that a *worst-case* efficient factoring algorithm can be built from a *average-case* RSA inverter.

The proof proceeds as follows:

- Suppose there is an inverter $\mathcal{A}$ that, given a random $C$, outputs $M$ with $M^e \equiv C \pmod{N}$ with non-negligible probability $\varepsilon$.
- Given $N$ and $e$, the reduction picks a random $r \in \mathbb{Z}_N^*$, computes $C \equiv r^e \pmod{N}$, and feeds $C$ to $\mathcal{A}$.
- With non-negligible probability, $\mathcal{A}$ returns some $M'$ such that $M'^e \equiv r^e \pmod{N}$ but $M' \not\equiv \pm r \pmod{N}$.
- Then $\gcd(M' - r, N)$ yields a non-trivial factor of $N$ with probability at least $1/2$ (since $M' \equiv r \pmod{p}$ but $M' \not\equiv r \pmod{q}$, or vice versa).
- Repeating this process yields $N$'s factorisation in expected polynomial time.

Thus, breaking RSA on a non-negligible fraction of inputs **implies** an efficient factoring algorithm.

---

### 3. What is not known

Despite the strong connection, it remains an **open question** whether RSA inversion and integer factorisation are polynomially equivalent in both directions. Specifically:

- **RSA $\leq_{P}^{\text{red}}}$ factoring** (in the worst case): No proof is known. An algorithm that inverts RSA on *every* input might not help factor $N$, because it could always return the "correct" root by a method unrelated to factoring. No reduction from worst-case factoring to worst-case RSA inversion has been found.
- The GMR result only handles RSA inverting on a *non-negligible fraction* of inputs and reduces that to factoring. It does not rule out the possibility of a specialized RSA inverter that works on all inputs without revealing a factoring method.

---

### 4. Practical implication

Practically, **the best known attack on textbook RSA is integer factorisation of $N$**. No fundamentally faster attack (one that avoids factoring) is known for general RSA instances. Therefore:

- RSA's security is **based on** the assumed hardness of integer factorisation.
- Any improvement in factoring algorithms (e.g., the Number Field Sieve, with sub-exponential complexity $L_N(1/3, \sqrt[3]{64/9})$) directly compromises RSA.
- The security of RSA is therefore **tied to** — but not provably equivalent to — integer factorisation.

---

### Summary

| Direction | Status |
|---|---|
| Factoring $\Rightarrow$ breaking RSA | **Proven** — easy to compute $\phi(N)$ and $d$ from $p, q$. |
| Breaking RSA $\Rightarrow$ factoring | **Proven** for average-case RSA inverting (GMR theorem). Not proven for worst-case. |
| RSA $\leq_{P}^{\text{red}}$ factoring (worst-case) | **Open** — no known reduction. |

In conclusion, the security of textbook RSA is **at least as strong as** the integer factorisation problem, and under the GMR result, breaking RSA on a non-negligible fraction of inputs is polynomial-time reducible to factoring. However, a full equivalence (even up to polynomial-time reductions) remains unproven.
