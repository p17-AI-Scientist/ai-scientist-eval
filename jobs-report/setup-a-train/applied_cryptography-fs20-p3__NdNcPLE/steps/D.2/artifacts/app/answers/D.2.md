# Question D.2: Textbook RSA and Integer Factorisation

Textbook RSA is closely tied to integer factorisation, but the relationship is more subtle than “breaking RSA is equivalent to factoring \(N\).”

## Factoring \(N\) breaks the scheme

If an adversary can factor the public modulus
\[
N=pq,
\]
then it can compute
\[
\varphi(N)=(p-1)(q-1)
\]
and then recover the private exponent
\[
d=e^{-1}\bmod \varphi(N).
\]
With \(d\), the adversary can decrypt every ciphertext via
\[
M=C^d\bmod N.
\]
Thus any efficient factorisation algorithm completely breaks textbook RSA. Consequently, the security of textbook RSA relies at least on the hardness of factoring \(N\).

## Breaking RSA is not known to be equivalent to factoring

Conversely, it is not known whether an algorithm that breaks textbook RSA — for example, one that inverts
\[
C\mapsto M \quad\text{where } C=M^e\bmod N
\]
for random \(M\) — would necessarily yield a factorisation of \(N\). The **RSA assumption** states that this inversion problem is hard, but it is a distinct assumption from the hardness of factoring. A factoring algorithm gives an RSA break, but an RSA break is not known to imply factoring.

There is a related equivalence for **key recovery**: if an adversary can compute the private exponent \(d\) from \((N,e)\), then it can probabilistically factor \(N\). So recovering the RSA decryption key is essentially equivalent to factoring \(N\). However, recovering individual plaintexts from ciphertexts may conceivably be easier than factoring.

## Textbook RSA is not secure as a full PKE scheme

Finally, even if the RSA inversion problem is hard, textbook RSA is not IND-CPA or IND-CCA secure. It is deterministic, so the challenge ciphertext can be recognised; it is multiplicatively malleable, since
\[
\mathsf{Enc}(M_1)\cdot \mathsf{Enc}(M_2)\bmod N
=
(M_1M_2)^e\bmod N
=
\mathsf{Enc}(M_1M_2);
\]
and it is vulnerable to small-message attacks when \(M^e<N\). Practical RSA encryption therefore uses randomised padding such as OAEP, whose security is analysed under appropriate assumptions related to RSA and factorisation.
