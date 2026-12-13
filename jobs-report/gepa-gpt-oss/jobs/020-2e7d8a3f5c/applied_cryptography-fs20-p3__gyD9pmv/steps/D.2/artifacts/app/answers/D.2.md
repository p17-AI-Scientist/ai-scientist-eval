# Problem D – Question D.2 (2 points)

### Relationship between RSA security and the integer factorisation problem

The textbook RSA encryption scheme is built on the modulus \(N = p\,q\) where \(p\) and \(q\) are distinct large primes.  The public key is \((N, e)\) and the private key is \((N, d)\) with \(e d \equiv 1 \pmod{\varphi(N)}\) and \(\varphi(N) = (p-1)(q-1)\).

#### 1. Security reduction (hardness → semantic security)
The standard security claim for RSA (in its textbook form) is:
> *If an efficient algorithm can break RSA (i.e., distinguish encryptions of two chosen messages with non‑negligible advantage or recover plaintext from a ciphertext), then there exists an efficient algorithm that can factor \(N\) into \(p\) and \(q\).* 

The intuition is that knowledge of the factorisation yields the private exponent \(d\) via the computation of \(\varphi(N)\) and the modular inverse of \(e\) modulo \(\varphi(N)\).  Conversely, if an adversary can recover \(d\) (or any non‑trivial information that allows decryption of a fresh ciphertext), then the adversary can compute \(\varphi(N)\) as follows.

*Given a ciphertext \(C = M^{e}\bmod N\) and a method to obtain \(M\) from \(C\):*
- Choose a random \(x \in \mathbb{Z}_N^{*}\) and compute \(C' = (x^{e} \cdot C) \bmod N\).
- Use the decryption oracle to obtain \(M' = Dec(sk, C') = x \cdot M \bmod N\).
- Multiply by the inverse of \(x\) (which exists because \(x\) is invertible) to recover \(M\).
- Repeating this for a few carefully chosen messages yields a way to compute \(M^{e}\) and, by the extended Euclidean algorithm, the exponent \(d\).
- Once \(d\) is known, compute \(\varphi(N) = (e d - 1)/k\) for the appropriate integer \(k\).  Knowing \(\varphi(N)\) together with \(N\) allows one to recover \(p\) and \(q\) by solving the quadratic equation \(x^{2} - (N - \varphi(N) + 1) x + N = 0\).

Thus any algorithm that breaks RSA with non‑negligible advantage can be turned into a polynomial‑time integer‑factorisation algorithm.  Consequently, **the hardness of factoring \(N\) is a sufficient condition for the hardness of breaking RSA** (under the reduction above).

#### 2. Converse direction – factoring ⇒ breaking RSA
If an adversary can factor \(N\) into \(p\) and \(q\), then it can compute \(\varphi(N) = (p-1)(q-1)\) and the private exponent \(d = e^{-1}\bmod \varphi(N)\).  With \(d\) the adversary can decrypt any ciphertext simply by computing \(C^{d} \bmod N\).  Hence factoring directly yields a complete break of RSA.

#### 3. Remarks on the exact security notion
- The reduction described above is *tight* for the “textbook RSA” primitive under the **plain IND‑CPA** or **one‑wayness** notion.  For stronger notions such as IND‑CCA, additional padding (e.g., OAEP) is required, and the reduction becomes more involved but still relies on the factorisation hardness.
- The reduction is *not known* to be optimal: it is possible (but not proven) that RSA could be broken even if factoring remains infeasible, though no such algorithm is known.
- Therefore in practice the community treats the integer factorisation problem as the underlying computational assumption that justifies the security of RSA‑based encryption.

### Conclusion
The security of the textbook RSA encryption scheme is tightly linked to the integer factorisation problem: factoring the modulus \(N\) enables immediate recovery of the private key and therefore instant decryption of any ciphertext, while any algorithm that can efficiently break RSA can be transformed into a polynomial‑time factoriser.  Hence the hardness of integer factorisation is the foundational assumption on which RSA’s confidentiality rests.
