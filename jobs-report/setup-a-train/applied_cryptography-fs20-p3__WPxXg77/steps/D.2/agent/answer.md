## Answer D.2

Textbook RSA is built from the hardness of the RSA problem, and its key generation is built from the integer factorisation problem. The relationship is as follows.

### Factoring \(N\) breaks the scheme

The public key is \((N,e)\) with \(N=pq\). If an adversary can factor \(N\) and obtain \(p\) and \(q\), then it can compute
\[
\varphi(N)=(p-1)(q-1)
\]
and then compute the private exponent
\[
d\equiv e^{-1}\pmod{\varphi(N)}.
\]
Equipped with \(d\), the adversary can decrypt any ciphertext by computing
\[
M=C^d\bmod N.
\]
Hence integer factorisation immediately yields a full break of textbook RSA: any algorithm that factors \(N\) efficiently also recovers all plaintexts and the secret key. For this reason, the scheme is only usable when \(N=pq\) is chosen so that factoring is believed to be computationally infeasible, e.g. with \(p\) and \(q\) large random primes of comparable size and with no special weaknesses.

### Breaking textbook RSA is not known to be equivalent to factoring

The converse is subtler. Inverting RSA for an arbitrary ciphertext is called the **RSA problem**: given \((N,e)\) and \(C\), find \(M\) such that
\[
M^e\equiv C\pmod N.
\]
Clearly factoring \(N\) suffices to solve the RSA problem, as above. However, it is not known whether solving the RSA problem in general is equivalent to factoring \(N\). In particular, an algorithm that decrypts textbook RSA ciphertexts need not obviously yield the factors of \(N\). Thus the security of textbook RSA is usually based on the assumed hardness of the RSA problem, which is a stronger assumption than assuming only that factoring is hard. There are some partial results connecting recovery of the private exponent to factoring, but the general equivalence between breaking RSA encryption and factoring is not established.

### Textbook RSA itself is not semantically secure

Moreover, even if the RSA problem is hard, **textbook RSA** as stated is not a secure public-key encryption scheme in the modern sense. Encryption is deterministic:
\[
C=M^e\bmod N,
\]
so an attacker can test guesses for \(M\). It is also multiplicatively malleable: from ciphertexts
\[
C_1=M_1^e\bmod N,\qquad C_2=M_2^e\bmod N,
\]
anyone can form
\[
C_1C_2\equiv (M_1M_2)^e\pmod N,
\]
which decrypts to \(M_1M_2\bmod N\). For small messages, one can also recover \(M\) by taking integer \(e\)-th roots if \(M^e<N\). Therefore textbook RSA is not IND-CPA or IND-CCA secure. Practical RSA encryption uses randomised padding, such as RSA-OAEP, to prevent such attacks.

In summary, the security of textbook RSA is closely related to factoring in the sense that factoring \(N\) completely breaks the scheme, and the scheme is believed to be hard to break because factoring large semiprimes is believed to be hard. But breaking RSA is not known to be equivalent to factoring, and textbook RSA without padding is insecure despite the apparent hardness of the RSA problem.
