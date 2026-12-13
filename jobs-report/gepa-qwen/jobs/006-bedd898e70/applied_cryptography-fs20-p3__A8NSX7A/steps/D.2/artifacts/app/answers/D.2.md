# Question D.2: Relationship Between RSA Security and Integer Factorisation

## 1. Factoring Implies Breaking RSA (Trivial Direction)

The most direct relationship between RSA security and integer factorisation is: **if one can efficiently factor $N = p \cdot q$, then one can efficiently break RSA decryption.**

Given $N$ and the public exponent $e$, suppose an adversary can compute the prime factors $p$ and $q$. Then the adversary can:

1. Compute Euler's totient: $\phi(N) = (p-1)(q-1)$.
2. Compute the private exponent: $d \equiv e^{-1} \pmod{\phi(N)}$, using the extended Euclidean algorithm.
3. Decrypt any ciphertext $C$ by computing $M = C^{d} \bmod N$.

Thus, **the factorisation of $N$ is a "master key" that fully breaks RSA.** This reduction is efficient (polynomial-time) and unconditional: factoring ⇒ decrypting.

## 2. Breaking RSA Implies Factoring (Open Problem — Not Proven)

The converse direction — that breaking RSA is *as hard* as factoring — is **not known to be proven** in general. That is, it is not known whether there exists a polynomial-time reduction from integer factorisation to inverting the RSA function.

Specifically, the question is: given an efficient algorithm $\mathcal{A}$ that can compute $M = C^{d} \bmod N$ for a given $C$ and $(N, e)$, can we construct an efficient algorithm that factors $N$?

This is one of the major **open problems** in cryptography. While no such reduction is known for the general case, there are partial results:

### 2.1 Randomized Reduction (Poljak & Štefanescu; 1989)

It has been shown that if one has an **oracle** that can invert RSA for messages chosen uniformly at random (given random public keys), then one can factor $N$ with high probability. More precisely:

- Given access to an algorithm that, on input $(N, e, C)$ where $C = M^e \bmod N$ and $M$ is uniform in $\mathbb{Z}_N^*$, outputs $M$, one can factor $N$ in expected polynomial time.
- This shows that **on average**, inverting RSA is at least as hard as factoring.

### 2.2 Special Cases

For certain choices of $e$ (e.g., very small $e$ like $e = 3$), there are attacks that can break RSA without factoring (e.g., Coppersmith's attack on low-exponent RSA), showing that the reduction is not straightforward for all parameter choices.

## 3. Textbook RSA Is Not Secure Under Any Standard Notion

An important caveat: **textbook RSA (raw $C = M^e \bmod N$) is not secure under any standard security notion**, regardless of the hardness of factoring:

- It is **deterministic**, so it fails IND-CPA (and hence IND-CCA) as proved in Question D.1/C. An adversary can encrypt its own candidate messages and compare ciphertexts.
- It is **malleable**: given $C = M^e \bmod N$, an adversary can compute $C' = (s^e \cdot C) \bmod N = (s \cdot M)^e \bmod N$ for any $s$, producing a valid encryption of $s \cdot M \bmod N$ without knowing $M$ or the private key.

Thus, even if factoring were provably equivalent to inverting RSA, textbook RSA itself would still be insecure without additional measures (such as randomised padding schemes like RSA-OAEP).

## 4. Summary of the Relationship

| Direction | Status | Details |
|---|---|---|
| Factor $N$ ⇒ Break RSA | **Proven** (polynomial-time reduction) | Compute $\phi(N)$, then $d = e^{-1} \bmod \phi(N)$ |
| Break RSA ⇒ Factor $N$ | **Not proven** in general | Known for randomised/average-case inversion via randomized reduction |
| Textbook RSA is secure (IND-CPA / IND-CCA) | **False** | Deterministic and malleable, broken even without factoring |

The prevailing assumption in cryptography is that integer factorisation is computationally infeasible for sufficiently large $N$ (e.g., 2048+ bits), and that inverting RSA is at least as hard. This assumption forms the basis for the security of **properly padded** RSA variants (e.g., RSA-OAEP for encryption, RSA-PSS for signatures). However, the lack of a formal proof that breaking RSA is equivalent to factoring remains a theoretical limitation of RSA.
