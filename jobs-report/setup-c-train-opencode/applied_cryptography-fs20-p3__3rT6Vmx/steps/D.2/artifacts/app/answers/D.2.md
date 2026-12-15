# Problem 3D.2 — Relationship Between Textbook RSA Security and Integer Factorisation

## Overview

The security of the textbook RSA scheme is **tied to** the **integer factorisation problem** (IFP), but the relationship is **not fully symmetric**. Specifically:

- **If you can factor $N$, you can break RSA** — this is a straightforward polynomial-time reduction.
- **If you can break RSA, you may (but it is not known to provably) be able to factor $N$** — this reduction is **not known** to exist.

Both directions are discussed in detail below.

---

## 1. Factoring $N$ Breaks RSA (Factorisation $\Rightarrow$ RSA Break)

This is the most direct and well-understood direction. If an adversary can **factor** the RSA modulus $N = p \cdot q$ into its prime factors $p$ and $q$, they can **compute the secret decryption key $d$** and decrypt any ciphertext.

### The Reduction

Given $N = p \cdot q$, the adversary can:

1. Compute Euler's totient: $\phi(N) = (p-1)(q-1)$.
2. Compute the private exponent: $d \equiv e^{-1} \bmod{\phi(N)}$.
3. Given any ciphertext $C$, recover the plaintext: $M \equiv C^d \bmod N$.

All three steps are efficient (polynomial in $\log N$). Thus, **factoring $N$ is at least as hard as breaking textbook RSA** (or equivalently, breaking RSA is at most as hard as factoring):

$$
\text{Factorisation} \;\Rightarrow\; \text{Compute } d \;\Rightarrow\; \text{Decrypt any } C.
$$

This means that if factoring were easy, RSA would be completely insecure. Consequently, the **hardness of integer factorisation provides a lower bound on the security of RSA**: as long as factoring large semiprimes is computationally infeasible, an adversary cannot recover $d$ from $N$ and $e$ by the factorisation route.

### Toy Example

For the toy modulus $N = 3233 = 61 \times 53$, $e = 17$:
- $\phi(N) = 60 \times 52 = 3120$
- $d \equiv 17^{-1} \bmod{3120} = 2753$
- Decryption $M = C^{2753} \bmod 3233$ recovers the plaintext.

---

## 2. Breaking RSA $\Rightarrow$ Factoring $N$? (The Open Question)

The **converse direction** — whether an efficient algorithm for breaking RSA (i.e., computing $M$ from $C = M^e \bmod N$) can be used to factor $N$ — is **not known** to be true.

### The RSA Problem vs. the Factorisation Problem

Two computational problems are defined:

1. **RSA Problem:** Given $(N, e)$ and a ciphertext $C = M^e \bmod N$, recover $M$.
2. **Integer Factorisation Problem:** Given $N = p \cdot q$ (a product of two large primes), recover $p$ and $q$.

We know that Factorisation $\Rightarrow$ RSA Problem (shown above), but whether RSA Problem $\Rightarrow$ Factorisation is an **open question**. No proof exists that these problems are **computationally equivalent**.

### What Is Known?

- **It is not known** that breaking RSA is as hard as factoring. There could exist an algorithm that computes $M$ from $C^e \bmod N$ without knowing $p$, $q$, or $d$.
- **Partial reductions exist.** For example, if an adversary has a decryption oracle (an algorithm that returns $M$ for any ciphertext $C$), then factoring can be reduced to such an oracle via a **randomized reduction** (Coppersmith's method, Blum-Micali style). Specifically, a randomized polynomial-time reduction shows that **factoring is reducible to a decryption oracle**. However, this reduction requires the oracle to work on ciphertexts of the adversary's choosing (not just the challenge ciphertext), and it is a *randomized* reduction.
- **No deterministic polynomial-time reduction** from breaking RSA to factoring is known.

This means that, theoretically, RSA could be insecure even if factoring remains hard. No one has proven that RSA is secure unconditionally.

---

## 3. Summary of the Relationship

| Direction | Status |
|---|---|
| Factor $N$ $\Rightarrow$ Break RSA | **Proven** (polynomial-time reduction) |
| Break RSA $\Rightarrow$ Factor $N$ | **Not proven** (open problem) |

The security of textbook RSA **relies on the hardness of integer factorisation** as its primary computational assumption. In practice, no efficient algorithm is known to factor $N$ (of suitable size, e.g., 2048+ bits) or to break RSA without factoring. However, this does not constitute a proof of RSA's security — it remains an empirical observation backed by decades of cryptanalysis that has found no better attack than factoring (and some specific attacks on poorly chosen parameters, e.g., small $e$, shared moduli, related primes).

### Important Caveats for Textbook RSA

It is worth noting that textbook RSA security is even **more fragile** than the factorisation question suggests:

- **Textbook RSA is deterministic**, so it fails IND-CPA and IND-CCA security (see Problem 3C).
- **Textbook RSA is malleable** — given $C = M^e \bmod N$, an attacker can compute $(s^e \cdot C) \bmod N$, which decrypts to $s \cdot M \bmod N$.
- These structural weaknesses are **independent of the hardness of factorisation** — even if factoring were hard, textbook RSA would still be insecure as an encryption scheme. Real-world RSA always uses padding (e.g., OAEP) to address these issues.
