# Problem 3, Question D.2 — Security of Textbook RSA and the Integer Factorisation Problem

---

## 1. The Integer Factorisation Problem

The **integer factorisation problem** is the problem of factoring a given composite integer $N$ into its prime factors $p$ and $q$, where $N = pq$ and $p, q$ are large primes of roughly equal size. No classical polynomial-time algorithm is known for this problem; the best-known algorithms (such as the General Number Field Sieve) run in sub-exponential time:

$$
\exp\left( \left( \textstyle\frac{64}{9} \right)^{1/3} (\ln N)^{1/3} (\ln\ln N)^{2/3} \right)
$$

---

## 2. How Factoring Breaks RSA (Reduction: Factoring $\Rightarrow$ Breaking RSA)

Factoring $N$ **directly and completely** breaks RSA. The reduction is constructive and efficient:

If an adversary can factor $N = pq$, they can compute:

$$
\lambda(N) = \text{lcm}(p-1, q-1)
$$

and then compute the **private exponent**:

$$
d \;=\; e^{-1} \bmod{\lambda(N)}
$$

This takes polynomial time in $\log N$. With $d$ in hand, the adversary can decrypt any ciphertext $C$ by computing $C^d \bmod N$, which recovers the original message $M$. Thus:

$$
\text{Factoring } N \;\text{ in polynomial time} \;\Longrightarrow\; \text{Breaking RSA in polynomial time.}
$$

In other words, the security of RSA is **at least as hard as** the integer factorisation problem — breaking RSA is no easier than factoring $N$, at least in the sense that factoring trivially solves RSA.

---

## 3. Is RSA Breaking Equivalent to Factoring? (The Converse)

The converse question — **can one break RSA (i.e., recover $M$ from $C = M^e \bmod N$) without factoring $N$?** — is far subtler and remains an **open problem**.

### Known partial results

- It has been proven that **recovering the private exponent $d$** is polynomial-time equivalent to factoring $N$ (Watt, 1993; May, 2001): an adversary who can compute $d$ from $N$ and $e$ can be used as a subroutine to factor $N$ in randomised polynomial time.
- For the **plaintext-recovery** problem (given $C$, recover $M$), the best known reduction is weaker: if one can invert RSA on a **non-negligible fraction** of inputs (a *randomized* inversion algorithm), then one can factor $N$ in randomised polynomial time. This was shown by Odlyzko (1982) and later refined by Maurer and Stern (1998).
- However, it is **not known** whether inverting RSA on *every* ciphertext implies factoring. In other words, it is not proven that a deterministic RSA inverter yields a factoring algorithm.

### Implication

While the best attacks on textbook RSA are essentially factoring attacks, there is a theoretical gap: **we do not know that breaking RSA is *equivalent* to factoring**. It is possible (though widely believed unlikely) that there exists an efficient algorithm that can decrypt RSA ciphertexts without factoring $N$.

---

## 4. Summary

| Direction | Status |
|-----------|--------|
| Factoring $\Rightarrow$ Decrypting (knowing $d$) | **Proven reduction** (efficient, polynomial-time) |
| Decrypting (recovering $d$) $\Rightarrow$ Factoring | **Proven reduction** (randomised polynomial-time) |
| Decrypting (recovering $M$) $\Rightarrow$ Factoring | **Not fully proven**; known for inversion-on-a-fraction-of-inputs, but not for all inputs |

### Overall security assessment

The security of textbook RSA **hinges critically** on the hardness of integer factorisation. With the current state of knowledge:

1. **No efficient classical algorithm** is known for factoring large integers, and all practical attacks rely on factoring.
2. Therefore, RSA is considered secure as long as:
   - The primes $p, q$ are chosen carefully (of similar bit-length, not too close, with strong-primality tests).
   - The modulus $N$ is sufficiently large (e.g., 2048 bits or more in 2026).
   - The public exponent $e$ is chosen to be coprime to $\lambda(N)$.

### Additional caveat

Even if factoring were hard, textbook RSA suffers from other critical weaknesses (deterministic encryption, malleability, small-message attacks) that make it **insecure in practice** even without factoring. Real-world RSA implementations use padding schemes (e.g., OAEP) to address these issues.
