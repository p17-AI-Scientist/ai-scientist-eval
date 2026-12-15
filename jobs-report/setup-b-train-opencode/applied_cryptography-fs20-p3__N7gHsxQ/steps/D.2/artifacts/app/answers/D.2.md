# Question D.2 — Relationship Between RSA Security and Integer Factorization

## Overview

The security of textbook RSA rests on the assumption that certain mathematical problems are computationally infeasible to solve. The most prominent of these is the **integer factorization problem** (IFP). However, the relationship between the two is subtle and well-understood: factorization is a *sufficient* but not *necessary* condition for breaking RSA. In other words, breaking RSA implies nothing known about the difficulty of factoring, and conversely, factoring guarantees breaking RSA.

We examine both directions carefully.

---

## 1. Factoring Breaks RSA (Factorization ⟹ RSA Break)

If an attacker can efficiently factor the modulus $N = pq$ into its two prime factors $p$ and $q$, they can completely break the scheme and recover the private key. The steps are straightforward:

### Attack Description

Given the public key $(N, e)$:

1. **Factor $N$.** Compute $p$ and $q$ such that $N = pq$. Let us assume the attacker has access to a factoring oracle $\mathcal{O}_{\text{fact}}(N) \to (p, q)$.
2. **Compute $\phi(N)$.** Calculate $\phi(N) = (p-1)(q-1)$.
3. **Compute $d$.** Calculate the modular inverse $d \equiv e^{-1} \pmod{\phi(N)}$ using the extended Euclidean algorithm. This is always possible since $\gcd(e, \phi(N)) = 1$ by construction.
4. **Decrypt.** For any intercepted ciphertext $C$, recover the plaintext as $M \equiv C^{d} \bmod N$.

The attacker can also forge signatures and decrypt any message, as they now possess the full private key $(N, d)$ — equivalently, they know $(p, q)$ which is the ultimate secret of RSA.

### Complexity

The best known classical algorithm for integer factorization is the **General Number Field Sieve (GNFS)**, which runs in time:

$$L_N\left[\tfrac{1}{3}, \sqrt[3]{64/9}\right] = \exp\left(\left(\sqrt[3]{\tfrac{64}{9}} + o(1)\right)(\ln N)^{1/3}(\ln \ln N)^{2/3}\right),$$

which is **sub-exponential** in $\log N$. For a 2048-bit modulus, this is still computationally infeasible with current technology. Thus, if factoring remains hard, RSA survives this particular attack.

### Significance

This direction shows that **if factoring is easy, RSA is broken**. Therefore, factoring hardness is a *sufficient condition* for RSA security (assuming no other attacks exist).

---

## 2. Is the Converse True? (RSA Break ⟹ Factoring?)

The deeper and more important question is whether breaking RSA is *equivalent* to factoring. That is, if an adversary can efficiently decrypt RSA ciphertexts (i.e., solve the **RSA problem**), does this necessarily imply they can factor $N$?

### The RSA Problem

The RSA problem is defined as follows:

> Given $(N, e)$ and a ciphertext $C \equiv M^{e} \pmod{N}$, recover $M$ (or equivalently, compute the $e$-th root of $C$ modulo $N$).

**It is not known whether the RSA problem is computationally equivalent to integer factorization.** There is no proof that an efficient algorithm for the RSA problem can be transformed into an efficient factoring algorithm, nor is there a proof that the RSA problem is strictly easier than factoring.

### What We Do Know

1. **No equivalence proof exists.** There is no known reduction from the RSA problem to integer factorization. In the worst case, an adversary might be able to compute $e$-th roots modulo $N$ without ever learning $p$ or $q$.

2. **Partial equivalence results exist under specific conditions.** There are reductions that show certain *weakened* versions of RSA are as hard as factoring, but these do not establish full equivalence:
   - **Rabin cryptosystem:** When $e = 2$, computing square roots modulo $N$ is *provable* to be equivalent to factoring (in the worst case). This was proven by Goldwasser and Micali, and independently by Pollard. However, RSA uses arbitrary $e$ (typically $e = 65537$), and this equivalence does not extend to RSA.
   - **Equivalent RSA (EHRSA):** If $e$ is chosen such that $e \mid \phi(N)$ (which is not the case in standard RSA where $\gcd(e, \phi(N)) = 1$), then computing $e$-th roots is equivalent to factoring.
   - **Generic reductions:** There are results showing that if an adversary can invert RSA on a *significant fraction* of inputs, then one can factor $N$ with high probability. But this is a statistical average-case reduction, not a worst-case equivalence.

3. **No better attack is known than factoring.** Despite decades of cryptanalytic effort, no polynomial-time algorithm (classical or quantum, prior to Shor's algorithm) is known for either factoring or solving the RSA problem. The best known classical algorithms for both problems have the same sub-exponential complexity.

---

## 3. Summary of the Relationship

The precise relationship can be summarized as follows:

| Direction | Status |
|-----------|--------|
| **Factorization $\implies$ RSA break** | Proven. Efficient factoring allows efficient computation of the private key. |
| **RSA break $\implies$ Factoring** | **Not known.** No reduction exists in either direction. It may be that RSA is easier to break than factoring, or harder, or equivalent — but no proof resolves this. |
| **RSA is as hard as the "RSA problem"** | Tautological. The security assumption is that computing $e$-th roots modulo an unknown-factored $N$ is hard. This problem is related to but not proven equivalent to factoring. |

### Key Takeaway

The security of textbook RSA is *based on* the presumed hardness of integer factorization, but this is a **sufficient, not necessary, condition**. The scheme may be insecure even if factoring remains hard, because there might exist a cryptanalytic attack on RSA that does not involve factoring at all. Conversely, factoring $N$ is guaranteed to break RSA. This gap between "factoring is hard" and "RSA is secure" is the fundamental uncertainty in RSA's provable security.

---

## 4. Practical Implications

1. **RSA key size must exceed the threshold of current factoring capabilities.** For example, a 2048-bit RSA modulus is currently considered secure because factoring a 2048-bit integer using GNFS is estimated to require billions of core-years of computation.

2. **Quantum threat.** Shor's algorithm can factor integers in polynomial time on a sufficiently large quantum computer, which would break RSA regardless of whether there exists a separate "RSA-only" attack. This has motivated the transition to post-quantum cryptography.

3. **OAEP padding.** Textbook RSA is malleable and deterministic, making it trivially insecure. Modern usage always employs randomized padding (OAEP), which provides IND-CCA2 security in the random oracle model. The security of RSA-OAEP is still reducible to the RSA problem, but the padding ensures that the problem the adversary faces is no easier than in the textbook case.

4. **Cryptography best practice.** When designing cryptosystems, we ideally want **provable reductions** (as in Rabin) or **indirect justification** (as in RSA, where the lack of better attacks after decades of scrutiny provides practical confidence). RSA falls in the latter category, which is why it remains widely deployed despite the absence of a tight equivalence to factoring.
