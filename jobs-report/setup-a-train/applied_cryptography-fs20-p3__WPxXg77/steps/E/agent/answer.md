## Answer E

Let \(H=\mathrm{SHA}\text{-}256\), let \(C^*=R^e\bmod N\) be the target ciphertext, and let the server’s derived key be
\[
K=H(R),
\]
or more precisely, because the server truncates after decryption, the server uses
\[
L=R\bmod 2^{1024}=R,\qquad K=H(L),
\]
since \(R<2^{1024}\). The attack shows that the truncation together with the server’s key-confirmation response gives an active attacker a decryption oracle that leaks \(R\), and hence \(K\).

### The chosen-ciphertext oracle

For any integer \(t\ge 0\), consider the modified ciphertext
\[
C_t=2^{et}C^*\bmod N.
\]
Since \(C^*=R^e\bmod N\), we have
\[
C_t\equiv (2^t R)^e\pmod N.
\]
Thus textbook RSA decryption on \(C_t\) returns
\[
M_t=2^t R\bmod N.
\]
Write
\[
2^t R=q_tN+r_t,\qquad 0\le r_t<N,
\]
so that
\[
M_t=r_t=2^tR-q_tN,\qquad q_t=\left\lfloor \frac{2^tR}{N}\right\rfloor.
\]
The server then truncates \(M_t\) to its low \(1024\) bits and hashes the result. For \(t\ge 1024\), the term \(2^tR\) is divisible by \(2^{1024}\), so
\[
L_t:=M_t\bmod 2^{1024}
\equiv -q_tN\pmod{2^{1024}}.
\]
Because \(N\) is odd, it is invertible modulo \(2^{1024}\). Hence knowing \(L_t\) is equivalent to knowing
\[
q_t\bmod 2^{1024}.
\]
The server responds with an authenticated encryption of a fixed known message under key
\[
K_t=H(L_t).
\]
For any candidate value of \(q_t\), the attacker can compute the corresponding candidate \(L_t\), then compute the candidate key \(H(L_t)\), and test whether the returned AE ciphertext authenticates and decrypts to the known fixed message under that key. Thus the server’s response behaves as an oracle that identifies the correct \(q_t\) among a small set of candidates.

### Recovering \(R\) bit by bit

Since \(N\) is a \(3072\)-bit modulus, \(N\ge 2^{3071}\). Also \(R<2^{1024}\). Hence
\[
2^{2047}R<2^{3071}\le N,
\]
so
\[
q_{2047}=\left\lfloor \frac{2^{2047}R}{N}\right\rfloor=0.
\]

Now query \(t=2048\). We have
\[
q_{2048}=\left\lfloor \frac{2^{2048}R}{N}\right\rfloor\in\{0,1\},
\]
because \(0\le 2^{2048}R/N<2\). There are only two possible values of \(L_{2048}\), hence only two possible keys \(H(L_{2048})\). Submitting \(C_{2048}\) and testing the two candidate keys against the server’s AE response reveals \(q_{2048}\).

In general, suppose \(q_t\) is known. Write
\[
2^tR=q_tN+r_t,\qquad 0\le r_t<N.
\]
Then
\[
2^{t+1}R=2q_tN+2r_t.
\]
Since \(0\le 2r_t<2N\),
\[
q_{t+1}
=
\left\lfloor \frac{2^{t+1}R}{N}\right\rfloor
=
2q_t+
\left\lfloor \frac{2r_t}{N}\right\rfloor
\in\{2q_t,\,2q_t+1\}.
\]
So \(q_{t+1}\) has only two possibilities. Query \(C_{t+1}\), test the two corresponding candidate keys against the AE response, and determine the correct \(q_{t+1}\). Continue for
\[
t=2048,2049,\dots,3072.
\]
This recovers \(q_{3072}\).

Finally,
\[
q_{3072}=\left\lfloor \frac{2^{3072}R}{N}\right\rfloor
\]
implies
\[
\frac{q_{3072}N}{2^{3072}}
\le R
<
\frac{(q_{3072}+1)N}{2^{3072}}.
\]
The interval has length
\[
\frac{N}{2^{3072}}<1,
\]
because \(N<2^{3072}\). Therefore it contains at most one integer, and the attacker recovers
\[
R=\left\lceil \frac{q_{3072}N}{2^{3072}}\right\rceil.
\]
Then the target session key is simply
\[
K=H(R)=H(R\bmod 2^{1024}),
\]
which the attacker computes directly. The attacker can now decrypt the server’s confirmation and all subsequent traffic protected by \(K\).

### Efficiency and practicality

The attack requires about
\[
3072-2048+1=1025
\]
chosen-ciphertext queries to the server. Each query requires the server to perform one RSA private-key operation, and the attacker performs only a constant amount of work per query: two SHA-256 evaluations and at most two AE decryption/verification attempts. The total attacker work is therefore roughly \(1000\) RSA decryptions by the server plus a few thousand hash and AE operations, which is easily practical. It does not require factoring \(N\), searching over \(2^{1024}\) possible \(R\) values, or inverting SHA-256.

The attack is a Bleichenbacher-style chosen-ciphertext attack. The developer’s defences are ineffective:

- Avoiding small \(e\) does not help, because textbook RSA remains multiplicatively malleable for every exponent \(e\).
- Hashing the plaintext does not help, because the attacker recovers the plaintext \(R\) itself. Collision resistance of SHA-256 is irrelevant.
- Choosing \(R\) randomly does not help, because \(R\) is the value being recovered through the decryption/key-confirmation oracle.
- A large \(3072\)-bit modulus does not help, because the attack never factors it; it exploits the algebraic homomorphism of textbook RSA and the server’s behaviour on malformed but valid RSA ciphertexts.
- Truncating to 1024 bits still leaves enough structure: for suitable \(t\), the low 1024 bits reveal \(q_t\) modulo \(2^{1024}\), and the monotone recurrence \(q_{t+1}\in\{2q_t,2q_t+1\}\) yields \(R\) bit by bit.

Thus the scheme is insecure as a PKE/key-transport mechanism. To prevent this attack one should use an IND-CCA-secure RSA encryption scheme such as RSA-OAEP, and/or avoid exposing any decryption/key-confirmation oracle to modified ciphertexts.
