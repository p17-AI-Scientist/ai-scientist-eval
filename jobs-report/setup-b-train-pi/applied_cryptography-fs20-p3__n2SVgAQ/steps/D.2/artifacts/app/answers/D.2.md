# Question D.2: Relationship Between Textbook RSA Security and Integer Factorisation

## The Two Core Computational Problems

To understand the relationship, we must first distinguish two problems:

### 1. The Integer Factorisation Problem (IFP)

Given $N = pq$ (a product of two distinct large primes $p$ and $q$), find $p$ and $q$. No classical polynomial-time algorithm is known for this problem; the best known algorithms (e.g., the General Number Field Sieve) run in sub-exponential time:

$$
\exp\left(\left(\sqrt[3]{\frac{64}{9}} + o(1)\right)(\log N)^{1/3}(\log\log N)^{2/3}\right)
$$

### 2. The RSA Problem

Given $N$, $e$ (with $\gcd(e, \phi(N)) = 1$), and a ciphertext $C = M^e \bmod N$ for a randomly chosen message $M \in \mathbb{Z}_N^*$, recover $M$. Equivalently, given $C$, compute the $e$-th root of $C$ modulo $N$.

## Direction 1: Factorisation Breaks RSA (Reduction from Factoring to RSA)

**If** one can efficiently factor $N = pq$, then one can efficiently break textbook RSA. The reduction is straightforward:

1. Given $N = pq$, an adversary who can factor $N$ obtains $p$ and $q$.
2. With $p$ and $q$ known, the adversary computes $\phi(N) = (p-1)(q-1)$.
3. The adversary computes $d \equiv e^{-1} \pmod{\phi(N)}$ using the extended Euclidean algorithm.
4. The adversary decrypts any ciphertext $C$ by computing $C^d \bmod N$, recovering $M$.

Thus:

$$
\text{Efficient factorisation} \implies \text{Efficient RSA decryption}
$$

This direction is unconditional and exact — factoring $N$ completely breaks textbook RSA.

## Direction 2: Breaking RSA Implies Factoring (Reduction from RSA to Factoring)

The converse direction is more subtle but is also known to hold:

**If** one can efficiently compute $e$-th roots modulo $N$ for *random* $e$ and random $C$, then one can efficiently factor $N$.

A classical result (proven by Rivest, Shamir, and Adleman, 1994, building on earlier work by Orlandi and others) shows that there is a **randomised reduction**: given an oracle that, on input $(N, e, C)$, outputs an $e$-th root of $C$ modulo $N$ with non-negligible probability (over random $e$ and $C$), one can construct a probabilistic polynomial-time algorithm that factors $N$ with non-negligible probability.

In formal terms:

$$
\text{Efficiently inverting RSA on random inputs} \implies \text{Efficient factorisation}
$$

### Important Caveats

- The equivalence holds primarily for **randomly chosen** public exponents $e$ (typically small, like $e = 65537$). For specific, adversarially chosen values of $e$, the equivalence may not hold.
- The reduction is typically a **randomised reduction**: it may use random choices and succeeds with high probability, rather than a deterministic worst-case reduction.
- This equivalence result applies to the **RSA problem** (inverting the one-way function), not necessarily to the IND-CCA security of the scheme (which we know textbook RSA fails for other reasons — see Question C).

## Overall Relationship

The security of textbook RSA rests on the **equivalence** (in the cryptographic reduction sense) between the RSA problem and integer factorisation:

$$
\text{Breaking RSA} \iff \text{Factoring } N
$$

More precisely:
- Factoring $N$ **easily breaks** RSA (easy direction).
- Breaking RSA for random inputs **allows one to factor** $N$ (harder direction, proven by Rabin-RSA reduction).

Therefore, textbook RSA is believed to be secure **if and only if** integer factorisation is computationally infeasible.

## Practical Caveats

Although the RSA problem is equivalent to factoring, textbook RSA has **additional weaknesses** unrelated to factorisation:

- It is **deterministic**, which (as shown in Question C) makes it trivially insecure under IND-CCA.
- It is **malleable**: an attacker can multiply a ciphertext by $2^e \bmod N$ to obtain an encryption of $2M$.
- It is vulnerable to attacks when messages have **low entropy** or when small exponents are used with insufficient message randomness (e.g., Hastad's broadcast attack).

Thus, while the hardness of factorisation is the foundational assumption underlying RSA's one-wayness, **textbook RSA is not secure in practice** and must be augmented with proper padding (e.g., RSA-OAEP) to achieve IND-CCA security.
