# Problem 3 – Question D.2

**Relationship between RSA security and the integer‑factorisation problem**

RSA is defined by a public modulus \(N=pq\) (with \(p,q\) distinct primes) and a public exponent \(e\).  The private exponent \(d\) satisfies
\[
ed \equiv 1 \pmod{\varphi(N)}\,,\qquad \varphi(N)=(p-1)(q-1).
\]
Security of RSA means that an adversary who knows only \((N,e)\) cannot recover the plaintext \(M\) from a ciphertext
\[ C \equiv M^{e} \pmod N \] 
with non‑negligible advantage (e.g. cannot win the IND‑CCA game).  The standard hardness assumption underlying this statement is **the integer‑factorisation problem**: given \(N\), it is computationally infeasible to find its prime factors \(p\) and \(q\).

---
### Reduction from factoring to breaking RSA (forward direction)
If one can factor \(N\) then RSA can be broken trivially:
1. From \(p,q\) compute \(\varphi(N)=(p-1)(q-1)\).
2. Compute \(d = e^{-1}\bmod \varphi(N)\) using the extended Euclidean algorithm.
3. Decrypt any ciphertext by computing \(M = C^{d}\bmod N\).
Thus a factorisation algorithm yields an efficient decryption algorithm.  Consequently, the *hardness of factoring* is a *necessary* condition for RSA security.

---
### Reduction from breaking RSA to factoring (converse direction)
The converse is more subtle: a generic algorithm that can decrypt RSA ciphertexts (or recover the private exponent) can be turned into a factorisation algorithm.  The classic reduction works as follows (Boneh‑Shoup, Theorem 11.12).

Assume we have an oracle \(\mathcal{O}\) that, on input a ciphertext \(C\) for the public key \((N,e)\), returns the corresponding plaintext with non‑negligible probability.  Using \(\mathcal{O}\) we can compute \(d\) and then factor \(N\).

1. **Obtain a decryption of a random ciphertext.**
   Choose a random \(x\in\mathbb{Z}_N^{*}\) and set \(C = x^{e}\bmod N\).  Feed \(C\) to \(\mathcal{O}\) and obtain \(M = \mathcal{O}(C)\).  With non‑negligible probability \(M = x\) because \(\mathcal{O}\) correctly inverts RSA.
2. **Derive a non‑trivial square root of 1.**
   Compute \(g = M \cdot x^{-1} \bmod N\).  If \(M = x\) then \(g = 1\); otherwise \(g\) is a random element of \(\mathbb{Z}_N^{*}\).  Repeating the experiment yields a value \(g \neq \pm 1\) such that \(g^{e} \equiv 1 \pmod N\).
3. **Recover the factors.**
   Let \(h = g^{(e/2)} \bmod N\) (assuming \(e\) is even; if not, choose a suitable exponent).  Then \(h^{2} \equiv 1 \pmod N\) but \(h \neq \pm 1\).  By the standard property of RSA groups, the numbers \(\gcd(h-1,N)\) and \(\gcd(h+1,N)\) are non‑trivial divisors of \(N\) and yield \(p\) and \(q\).

A more direct reduction, used in practice, recovers the private exponent \(d\) first.  Suppose an algorithm \(\mathcal{A}\) outputs \(d\) given \((N,e)\).  Compute
\[ k = ed - 1.\]
Because \(ed \equiv 1 \pmod{\varphi(N)}\), we have \(k = 2^{s}\,t\) with \(t\) odd.  Choose a random \(a \in \mathbb{Z}_N^{*}\) and compute \(b = a^{t}\bmod N\).  Repeatedly square \(b\) (at most \(s\) times) until a non‑trivial square root of 1 is found; the corresponding gcd yields a factor of \(N\).  This is the well‑known *RSA‑CRT* factoring reduction (see Shoup, *A Computational Introduction to Number Theory and Algebra*).

Hence, any algorithm that can break RSA (recovering plaintexts, the private key, or distinguishing encryptions) can be turned into a polynomial‑time algorithm that factors \(N\).  In complexity‑theoretic terms, **RSA security is at least as hard as integer factorisation**.

---
### Practical implication
Because factoring is the only known route to break textbook RSA, the security of RSA in real deployments is *reduced* to the conjectured hardness of integer factorisation.  Consequently:
* Choosing large enough primes (e.g., 2048‑bit modulus) makes the best known factoring algorithms (General Number Field Sieve) infeasible, giving a concrete security level.
* Any future breakthrough in factoring (or a quantum algorithm such as Shor’s algorithm) would instantly break RSA, which is why post‑quantum alternatives are being standardised.

---
**Summary**
*Factoring → RSA break*: trivial via computing \(d\).  *RSA break → Factoring*: possible via the reductions above; therefore RSA security **cannot exceed** the difficulty of integer factorisation.  The accepted security assumption is that factoring a randomly generated \(N=pq\) of the chosen size is computationally infeasible for polynomial‑time adversaries.

---
*The answer follows standard textbook reductions and explains why the hardness of integer factorisation underpins the security of the RSA encryption scheme.*