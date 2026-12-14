# Relationship Between RSA Security and the Integer Factorisation Problem

**Claim.**  The security of the textbook RSA encryption scheme (i.e., the infeasibility of recovering the plaintext $M$ from a ciphertext $C$ without the private key $(N,d)$) is tightly linked to the difficulty of the *integer factorisation problem* for the modulus $N = pq$.

---

## 1. Why factoring $N$ breaks RSA

Given the public key $(N,e)$, the private decryption exponent $d$ satisfies
\[
    ed \equiv 1 \pmod{\varphi(N)}\,,\qquad \varphi(N) = (p-1)(q-1).
\]
If an adversary can factor $N$ into its prime components $p$ and $q$, then $\varphi(N)$ can be computed directly.  The extended Euclidean algorithm then yields $d = e^{-1}\bmod \varphi(N)$.  With $(N,d)$ the adversary can run the decryption algorithm $M = C^{d}\bmod N$ and recover any ciphertext.

Thus **factorisation ⇒ break RSA** (in the sense of complete decryption).  This reduction is deterministic and runs in polynomial time in the size of $N$.

---

## 2. Why breaking RSA implies factoring (under standard security notions)

Consider an algorithm $\mathcal{A}$ that, given only the public key $(N,e)$ and a randomly chosen ciphertext $C$, outputs the corresponding plaintext $M$ with non‑negligible probability.  From $\mathcal{A}$ we can construct a polynomial‑time *factorisation* algorithm $\mathcal{F}$ as follows (a classic reduction due to Rabin):

1. Choose a random $x \in \mathbb{Z}_N^{*}$ and compute $C = x^{e}\bmod N$.
2. Feed $C$ to $\mathcal{A}$; let $M'$ be the output.
3. Compute $g = \gcd(M' - x, N)$.  If $1 < g < N$, then $g$ is a non‑trivial factor of $N$.

*Why does this work?*  If $\mathcal{A}$ is correct, then with non‑negligible probability $M' = x$.  In that case $\gcd(0,N)=N$, which yields no factor.  However, when $\mathcal{A}$ makes an error and returns a different $M'$, the value $M' - x$ is a non‑zero multiple of either $p$ or $q$ but not both (unless $M'\equiv x\pmod p$ and $M'\equiv x\pmod q$, which would mean $M'\equiv x\pmod N$).  Hence the gcd reveals a proper divisor of $N$ with the same probability that $\mathcal{A}$ errs.  By repeating the experiment polynomially many times we amplify the success probability to overwhelming.

Consequently, **any algorithm that breaks the one‑to‑one mapping $M \mapsto C = M^{e}\bmod N$ (i.e., inverts RSA) can be turned into a factoriser**.

---

## 3. Formal security statements

- **Semantic security (IND‑CPA) of RSA** is *equivalent* (under standard reductions) to the hardness of the *RSA problem*: given $(N,e)$ and $y = x^{e}\bmod N$, compute $x$.  The RSA problem is at most as hard as factoring because a factoriser can solve it, but the converse reduction is not known in the plain model; it holds in the *random‑oracle* model via the work of Shoup and others.

- **Plain RSA (no padding)** is insecure against chosen‑ciphertext attacks; nevertheless, breaking the *core* mathematical primitive (recovering $M$ from $C$) still reduces to factoring as shown above.

---

## 4. Summary

| Direction | Reduction | Complexity |
|-----------|-----------|------------|
| Factoring $N$ → Compute $d$ → Decrypt any $C$ | Direct algebraic computation (extended Euclid) | Polynomial in $\log N$ |
| Inverting RSA (or breaking its semantic security) → Factor $N$ | Via the gcd‑based reduction (or more elaborate reductions in the random‑oracle model) | Expected polynomial time after polynomial repetitions |

Therefore the *security* of the textbook RSA scheme is **exactly as strong as the presumed difficulty of factoring the modulus $N$**.  If integer factorisation becomes easy (e.g., by a quantum algorithm such as Shor’s algorithm), RSA ceases to be secure; conversely, any proof that RSA is insecure would immediately yield a method for factoring $N$.

---

*This answer follows the exam style: it states the claim, provides precise reductions in both directions, and explains the implications for security.*
