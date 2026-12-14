

The security of the textbook RSA encryption scheme is fundamentally rooted in the computational hardness of the **Integer Factorisation Problem**. The relationship between the two can be rigorously defined in terms of cryptographic reductions and the underlying number-theoretic assumptions:

### 1. Factoring Breaks RSA (Sufficiency of Factorisation)
The most direct relationship is that the ability to efficiently factor the public modulus $N = pq$ into its prime factors guarantees the complete compromise of the RSA scheme. 

If an adversary $\mathcal{A}$ possesses an efficient algorithm to factor large integers, they can take the public key $(N, e)$ and compute the prime factors $p$ and $q$. Once $p$ and $q$ are known, the adversary can easily compute Euler's totient function:
$$ \phi(N) = (p-1)(q-1) $$
With $\phi(N)$ in hand, the adversary can compute the private decryption key $d$ by finding the modular multiplicative inverse of the public exponent $e$ modulo $\phi(N)$:
$$ d \equiv e^{-1} \pmod{\phi(N)} $$
Possessing the private key $d$ allows the adversary to decrypt any ciphertext $C$ by calculating $M \equiv C^d \pmod{N}$. Thus, the infeasibility of factoring $N$ is a **strict necessary condition** for the security of RSA.

### 2. The RSA Problem vs. The Factoring Problem (Equivalence)
While factoring $N$ is sufficient to break RSA, it remains an open question in computational number theory and cryptography whether it is a **necessary** condition. 

The **RSA Problem** is formally defined as the task of computing the $e$-th root of a ciphertext modulo $N$ (i.e., finding $M$ given $C = M^e \bmod N$) without knowledge of the private key $d$. 
*   If an efficient reduction exists that allows an adversary to solve the RSA problem using an oracle capable of factoring integers, then RSA is proven to be secure as long as factoring is hard.
*   However, it is **not currently known** whether there exists a general polynomial-time reduction from breaking RSA to factoring $N$. In other words, it has not been mathematically proven that an adversary who can decrypt RSA messages without $d$ must inherently be able to factor $N$. Breaking the RSA problem could theoretically be strictly computationally easier than factoring.

### Summary
Practically, the security of textbook RSA rests entirely on the **factoring assumption**: the cryptographic assumption that for a suitably large modulus $N$ (typically 2048 bits or larger), no efficient algorithm exists to recover the prime factors $p$ and $q$ from their product $N$. If $N$ is chosen poorly (e.g., if the primes $p$ and $q$ are too close together, making it susceptible to Fermat's factorisation, or if $p-1$ has small factors, making it vulnerable to Pollard's $p-1$ algorithm), the security assumption collapses, and the scheme becomes trivially breakable.