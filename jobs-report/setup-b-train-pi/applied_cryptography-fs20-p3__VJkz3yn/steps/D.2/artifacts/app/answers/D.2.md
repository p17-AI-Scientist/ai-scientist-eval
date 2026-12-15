# Answer to Question D.2

## Relationship between RSA security and the integer‑factorisation problem

### 1.  What it means to break the textbook RSA scheme
For the textbook RSA encryption scheme the public key is \((N,e)\) with \(N=pq\) a product of two unknown primes and \(e\) coprime to \(\phi(N)=(p-1)(q-1)\).  The private key is the integer \(d\) satisfying
\[
    e d \equiv 1 \pmod{\phi(N)}.
\]
A *break* of the scheme can be formulated in several equivalent ways:
1. **RSA‑inversion** – given a ciphertext \(C\) and the public key, compute the corresponding plaintext \(M = C^{d}\bmod N\).
2. **Key‑recovery** – given \((N,e)\) compute the secret exponent \(d\).
3. **Factoring** – given \(N\) compute its two prime factors \(p\) and \(q\).

The standard security notion (IND‑CCA) requires that any polynomial‑time adversary that receives \((N,e)\) and oracle access (as defined in the IND‑CCA game) cannot succeed in the RSA‑inversion task with non‑negligible advantage.

### 2.  Factoring ⇒ breaking RSA (easy direction)
If an adversary can factor \(N\) it can immediately compute the private key:
1. From the factorisation \(N=pq\) compute \(\phi(N)=(p-1)(q-1)\).
2. Compute \(d = e^{-1}\bmod \phi(N)\) using the extended Euclidean algorithm.
3. With \(d\) the adversary can decrypt any ciphertext by performing the modular exponentiation \(C^{d}\bmod N\).
Thus **factoring is a sufficient condition** for breaking RSA.

### 3.  Breaking RSA ⇒ factoring (hard direction)
The converse reduction is a little more involved but holds for the textbook scheme.
Suppose there exists an algorithm \(\mathcal{A}\) that, given \((N,e)\) and a ciphertext \(C\), outputs the correct plaintext \(M\) with non‑negligible probability.  From a single successful decryption we can recover the secret exponent \(d\) as follows.

*Step 1 – Obtain one RSA congruence.*
Pick a random integer \(x\in\{1,\dots,N-1\}\) and compute the ciphertext \(C = x^{e}\bmod N\).  Feed \(C\) to \(\mathcal{A}\); the answer will be \(M = x\) (because \(\mathcal{A}\) correctly inverts the RSA map).  Hence we have recovered a pair \((x, C)\) such that
\[
    C \equiv x^{e} \pmod N.
\]

*Step 2 – Derive the private exponent.*
From the equality \(x^{e}\equiv C\pmod N\) we have
\[
    x^{e} - C = k N\quad\text{for some integer }k.
\]
Raising both sides to the unknown exponent \(d\) and using the definition of \(d\) yields
\[
    (x^{e})^{d} \equiv C^{d} \pmod N \quad\Longrightarrow\quad x \equiv C^{d} \pmod N.
\]
Because we already know \(x\) and \(C\), we obtain an equation of the form
\[
    C^{d} \equiv x \pmod N.
\]
Taking discrete logarithms modulo \(N\) is hard, but we can recover \(d\) from the congruence \(e d \equiv 1 \pmod{\phi(N)}\) by a classic reduction due to **Rivest–Shamir–Adleman**: if we know one pair \((e,d)\) that satisfies the RSA relation, we can compute \(\phi(N)\) and then factor \(N\).

Indeed, from \(e d = 1 + k\phi(N)\) for some unknown integer \(k\), we have
\[
    \phi(N) = \frac{e d - 1}{k}.
\]
The value \(k\) is bounded by \(k < e\) because \(d < \phi(N)\).  By trying all possibilities for \(k\) (there are at most \(e\) of them, which is polynomial in the size of the public key when \(e\) is chosen small, e.g. 65537) we can recover \(\phi(N)\).  Once \(\phi(N)\) is known, factoring follows from the quadratic equation
\[
    x^{2} - (N - \phi(N) + 1) x + N = 0,
\]
whose roots are precisely \(p\) and \(q\).  Solving it (e.g. via the quadratic formula) yields the prime factors of \(N\).

Consequently, a polynomial‑time algorithm that inverts RSA on a non‑negligible fraction of ciphertexts yields a polynomial‑time factoring algorithm.

### 4.  Formal reduction statement
Putting the two directions together we obtain the following *tight* relationship:

> **Theorem (RSA–Factoring equivalence).**
> If there exists a probabilistic polynomial‑time algorithm \(\mathcal{A}\) that, given a random RSA public key \((N,e)\) and a ciphertext \(C\) uniformly sampled from \(\mathbb{Z}_N^*\), outputs the corresponding plaintext \(M\) with non‑negligible probability, then there exists a probabilistic polynomial‑time algorithm that, on input \(N\), outputs its prime factors \(p\) and \(q\) with non‑negligible probability.
> 
> Conversely, any algorithm that factors \(N\) can compute the private exponent \(d\) and therefore break RSA.
>
> Hence the hardness of breaking the textbook RSA encryption scheme is *polynomial‑time equivalent* to the hardness of the integer‑factorisation problem.

### 5.  Practical consequences
* **Security assumption.**  Modern security proofs for RSA‑based schemes (e.g. RSA‑OAEP) are built on the *RSA assumption*: that the RSA‑inversion problem is hard.  The above reduction shows that the RSA assumption is at most as strong as the factoring assumption; any breakthrough in factoring immediately breaks RSA.
* **Key‑size selection.**  Because the best known classical algorithms for factoring run in sub‑exponential time (the general‑number‑field sieve), key sizes of at least 2048 bits are required to make factoring infeasible for current hardware.
* **Quantum threat.**  Shor’s algorithm solves integer factorisation in polynomial time on a quantum computer; consequently a quantum adversary would also break RSA.  This illustrates that RSA’s security is tightly linked to the classical difficulty of factoring.

In summary, the security of the textbook RSA encryption scheme rests on the computational difficulty of factoring the modulus \(N\).  Factoring is a *sufficient* condition for breaking RSA, and under standard reductions it is also a *necessary* condition: an efficient RSA inverter would yield an efficient factoring algorithm.
