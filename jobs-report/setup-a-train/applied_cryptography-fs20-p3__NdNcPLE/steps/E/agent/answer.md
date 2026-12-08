# Question E: Chosen-Ciphertext Attack on the Truncated RSA Key Transport

Let \(H\) denote SHA-256. Let \(C^*\) be the ciphertext of a target session, so
\[
C^* \equiv (R^*)^e \pmod N,
\]
where \(R^*\in\{0,1\}^{1024}\) is the client’s random value. The server decrypts any ciphertext \(C\) as
\[
R' = C^d \bmod N,
\]
truncates \(R'\) to its least significant \(1024\) bits, and derives the session key from that \(1024\)-bit value via SHA-256. Thus, writing
\[
L=\operatorname{LSB}_{1024}(R'),
\]
we have \(K=H(L)\). The server then returns an AE encryption of a known fixed message under \(K\). This AE response gives the attacker a way to test candidate keys.

## The malleability relation

Since RSA is multiplicatively homomorphic, for any integer \(t\ge 0\),
\[
\left(2^{et}C^*\right)^d
\equiv 2^t (C^*)^d
\equiv 2^t R^*
\pmod N.
\]
Equivalently, if the attacker sends
\[
C_t = 2^{et}C^* \bmod N,
\]
then the server’s decrypted value is
\[
R_t = 2^t R^* \bmod N.
\]

For \(0\le t\le 1023\), we have
\[
2^t R^* < 2^{1023}\cdot 2^{1024}=2^{2047}<N,
\]
because \(N\) is a \(3072\)-bit modulus. Therefore no modular reduction occurs:
\[
R_t = 2^t R^*.
\]
Consequently,
\[
\operatorname{LSB}_{1024}(R_t)
=
(2^t R^*) \bmod 2^{1024}.
\]

Now set \(t=1024-j\) for \(j=1,2,\dots,1024\). Then
\[
\operatorname{LSB}_{1024}(R_t)
=
\left(R^* \bmod 2^j\right)\cdot 2^{1024-j}.
\]
Thus the truncated value depends only on the lowest \(j\) bits of \(R^*\), shifted into the top \(j\) positions of a \(1024\)-bit block.

## Recovering \(R^*\) bit by bit

The attacker recovers the bits of \(R^*\), starting from the least significant bit.

Suppose the attacker already knows the lowest \(j-1\) bits of \(R^*\), say they form the integer \(r\). To recover the next bit \(b\in\{0,1\}\), the attacker sends
\[
C_j = 2^{e(1024-j)}C^* \bmod N.
\]
The server decrypts this to
\[
R_j = 2^{1024-j}R^*,
\]
truncates to
\[
L_j = \left(r+b2^{j-1}\right)2^{1024-j},
\]
and derives the key
\[
K_j = H(L_j).
\]
There are only two possibilities for \(b\). The attacker computes the two candidate keys
\[
K_j^{(0)}=H\!\left(r2^{1024-j}\right),
\qquad
K_j^{(1)}=H\!\left((r+2^{j-1})2^{1024-j}\right).
\]
The server’s response is an AE encryption of a known fixed message under the true \(K_j\). The attacker tries to decrypt/authenticate that response using each candidate key. With the correct candidate, authentication succeeds and the fixed message is recovered; with the wrong candidate, authentication fails except with negligible probability. This determines \(b\).

Repeating this for \(j=1,2,\dots,1024\) recovers all \(1024\) bits of \(R^*\). At the final step \(j=1024\), one can equivalently use the original response to \(C^*\) and test the last remaining bit. Once \(R^*\) is known, the attacker computes the target session key
\[
K = H(R^*)
\]
and can decrypt the server’s confirmation and all subsequent traffic protected by \(K\).

## Practicality and efficiency

The attack requires at most \(1024\) chosen-ciphertext queries to the server, one for each bit of \(R^*\). Each query is just a modular multiplication by a known power of \(2^e\):
\[
C_j = C^*\cdot (2^e)^{1024-j}\bmod N,
\]
so the attacker’s online computation per query is negligible. For each query, the attacker makes at most two trial AE decryptions using the two candidate keys, so the total AE work is at most about \(2048\) decryptions. False positives are negligible because the AE authentication check fails for an incorrect key except with negligible probability.

The dominant cost is the server’s \(1024\) RSA private-key operations. This is still very practical: even if each RSA decryption takes a few milliseconds, the attack completes in seconds to minutes, and it can be parallelised if the server accepts concurrent connections. No factoring of \(N\), no inversion of SHA-256, and no brute force over \(1024\) bits are required.

The developer’s defences do not help. Using a random \(R\) does not prevent the multiplicative relation from being exploited. Avoiding small \(e\) is irrelevant because \(e\) is public and is used directly to form the shifted ciphertexts. The hash does not break the relation: it merely hides the shifted truncated value, but the server’s AE confirmation supplies an equality/validity test for candidate hashes. Finally, the large \(3072\)-bit modulus actually helps the attacker, because the \(1024\)-bit value \(R^*\) is so much smaller than \(N\) that many shifts \(2^tR^*\) do not wrap around modulo \(N\), making the truncated values predictable from the low bits of \(R^*\).
