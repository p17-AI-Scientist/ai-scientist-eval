# Problem 3 – Applied Cryptography

## Question D.2 (2 points)

**Relation between the security of (textbook) RSA and the integer‑factorisation problem.**

---

### 1. RSA key generation and the factorisation link

A RSA public key consists of \((N,e)\) where \(N = p q\) is the product of two large, unknown, distinct primes.  The private exponent \(d\) is defined by the congruence
\[e d \equiv 1 \pmod{\varphi(N)}\quad\text{with}\quad \varphi(N) = (p-1)(q-1).
\]
To compute \(d\) one must know \(\varphi(N)\).  Knowing \(\varphi(N)\) is equivalent to knowing the factorisation of \(N\):
\[
\varphi(N) = N - (p+q) + 1 \quad\Longrightarrow\quad p+q = N - \varphi(N) + 1.
\]
From the sum \(p+q\) and the product \(N\) we recover the primes by solving the quadratic equation
\[x^2 - (p+q) x + N = 0,
\]
which yields \(p\) and \(q\).  Consequently, **if an adversary can factor \(N\) it can compute \(\varphi(N)\) and then obtain \(d = e^{-1}\bmod \varphi(N)\).**  With \(d\) the adversary can decrypt any ciphertext: \(M = C^{d}\bmod N\).

---

### 2. Reduction from breaking RSA to factoring (informal)

The standard security claim for textbook RSA is:

> *If an efficient algorithm can recover the plaintext from a random RSA ciphertext (or distinguish encryptions of two messages) with non‑negligible advantage, then that algorithm can be turned into an efficient algorithm that factors \(N\).*

A classic reduction (due to Rivest, Shamir and Adleman) works as follows.

1. **Assume a challenger \(\mathcal{A}\) that breaks RSA‑IND‑CPA** (or simply inverts the encryption) with probability \(\varepsilon\) over the random choice of \(e\) and \(N\).
2. **The reduction receives \(N\) as input** and must output its prime factors.
3. It picks a random integer \(x\in \mathbb{Z}_N^{*}\) and computes \(y = x^{e} \bmod N\).  It feeds \(y\) to \(\mathcal{A}\).  If \(\mathcal{A}\) returns the correct plaintext, it returns \(x\).
4. With probability \(\varepsilon\) this succeeds, yielding an element \(x\) such that \(x^{e}\equiv y\).  Then the reduction computes \(\gcd(x^{e} - y, N)\).  Because \(x^{e} - y \equiv 0\) modulo \(p\) and \(q\) but not both simultaneously (except with negligible probability), the gcd reveals a non‑trivial factor of \(N\).
5. Repeating the process a polynomial number of times amplifies the success probability to overwhelming.

Thus an inverter for RSA yields a factoring algorithm with comparable running time (up to a polynomial factor).  In complexity‑theoretic terms we say that **RSA inversion is *at most as hard* as integer factorisation**.

---

### 3. One‑way implication only (no known converse)

The converse direction—*factoring \(N\) is at most as hard as breaking RSA*—is not known.  There exist cryptographic constructions (e.g., certain trapdoor permutations) where breaking the scheme is believed to be strictly easier than factoring, but for textbook RSA no reduction is known.  Consequently the security of RSA is **based on the *assumption* that integer factorisation is hard**; it is not proven that factoring is the only way to break RSA.

---

### 4. Practical consequence

*   The size of \(N\) (commonly 2048 bits or more) is chosen so that the best known factoring algorithms (general‑number‑field sieve) require an infeasible amount of time and resources.
*   If a future algorithm or quantum computer can factor large integers efficiently (e.g., Shor’s algorithm), the RSA private key can be recovered instantly, rendering the scheme insecure.
*   Hence the concrete security of RSA in the real world is directly tied to the computational difficulty of integer factorisation.

---

**Conclusion:**  The confidentiality of RSA ciphertexts relies on the hardness of factoring the modulus \(N\).  Knowing the factorisation of \(N\) immediately yields the private key and allows decryption, and any algorithm that can invert RSA can be turned into a factoring algorithm.  Therefore the security of textbook RSA is *equivalent* (up to polynomial‑time reductions) to the integer factorisation problem, and any breakthrough in factoring compromises RSA.
