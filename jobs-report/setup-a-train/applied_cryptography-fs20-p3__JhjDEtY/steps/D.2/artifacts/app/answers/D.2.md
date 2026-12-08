## Question D.2

Textbook RSA has public key \((N,e)\) with \(N=pq\), and private key \(d\) satisfying
\[
ed\equiv 1 \pmod{\varphi(N)}.
\]

**Factoring \(N\) breaks RSA.** If an adversary can factor \(N\), it obtains \(p\) and \(q\), computes
\[
\varphi(N)=(p-1)(q-1),
\]
and then computes
\[
d=e^{-1}\bmod \varphi(N)
\]
using the extended Euclidean algorithm. With \(d\), the adversary can decrypt any ciphertext by computing \(C^d\bmod N\). Hence the security of textbook RSA is **at most as hard as integer factorisation**: any efficient factoring algorithm yields an efficient decryption algorithm.

**Knowing the decryption exponent can also lead to factoring.** Conversely, if an adversary knows \(d\) such that \(ed\equiv 1\pmod{\varphi(N)}\), then \(ed-1\) is a multiple of \(\varphi(N)\). Using this multiple, together with \(N\), one can recover the factors of \(N\) by a standard probabilistic procedure (based on finding nontrivial square roots of \(1\) modulo \(N\)). Thus recovering the RSA private exponent is essentially as hard as factoring \(N\).

However, the general statement “breaking RSA is equivalent to factoring \(N\)” is **not known**. It is not known whether there is a polynomial-time reduction from inverting RSA, i.e. computing \(M\) from \(C=M^e\bmod N\), to factoring \(N\). In particular, RSA could conceivably be broken by an algorithm that does not factor \(N\). Therefore the security of textbook RSA is based on the **RSA assumption**—that the RSA inversion problem is hard—together with the assumption that factoring large semiprimes \(N=pq\) is hard.

Moreover, textbook RSA is deterministic and malleable, so it is not IND-CPA or IND-CCA secure. Thus, in practice, RSA encryption must be combined with a randomized, CCA-secure padding such as RSA-OAEP. The underlying hardness assumption, however, remains closely related to the difficulty of factoring large RSA moduli.
