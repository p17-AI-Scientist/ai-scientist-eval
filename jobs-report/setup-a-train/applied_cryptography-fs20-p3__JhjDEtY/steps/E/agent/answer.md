## Question E

Let \(C^*\) be the RSA ciphertext of a target session, and let \(R^*\) be the 1024-bit value chosen by the client, so that
\[
C^*\equiv (R^*)^e \pmod N.
\]
Write \(\bar R=\operatorname{LSB}_{1024}(R)\), i.e. \(\bar R = R\bmod 2^{1024}\), for the server's truncation. Thus the server derives
\[
K=H(\bar R)=\mathrm{SHA\text{-}256}(\bar R)
\]
and returns an AE encryption of the fixed confirmation message under \(K\). The attack recovers the low bits of \(R^*\) one at a time by using the server as a key-confirmation oracle for shifted versions of \(R^*\).

### Step 1: RSA malleability

For any integer \(t\ge 0\), define
\[
C_t = \bigl(2^{et}\, C^*\bigr)\bmod N.
\]
If the server decrypts \(C_t\), it computes
\[
R_t
= (C_t)^d \bmod N
= (C^*)^d \, (2^{et})^d \bmod N
= R^* \cdot 2^{etd} \bmod N.
\]
Since \(ed\equiv 1\pmod{\varphi(N)}\) and \(\gcd(2,N)=1\),
\[
2^{etd} \equiv 2^t \pmod N.
\]
Hence
\[
R_t \equiv 2^t R^* \pmod N.
\]

Now take \(0\le t\le 1023\). Because \(R^*<2^{1024}\),
\[
2^t R^* < 2^{1023}\cdot 2^{1024}=2^{2047}<N,
\]
since \(N\) is a 3072-bit modulus and therefore \(N\ge 2^{3071}\). Thus there is no modular reduction at all:
\[
R_t = 2^t R^*.
\]
The server truncates this to its least significant 1024 bits, obtaining
\[
\bar R_t
= (2^t R^*) \bmod 2^{1024}
= 2^t\bigl(R^*\bmod 2^{1024-t}\bigr).
\]
So for \(t=1023-j\),
\[
\bar R_{1023-j}
=2^{1023-j}\bigl(R^*\bmod 2^{j+1}\bigr).
\]
Thus the truncated plaintext contains the lowest \(j+1\) bits of \(R^*\), shifted to the top, with the lower \(1023-j\) bits equal to zero.

### Step 2: Recovering the bits using the AE confirmation

Write
\[
R^*=\sum_{i=0}^{1023} r_i 2^i,\qquad r_i\in\{0,1\}.
\]
Suppose we already know \(r_0,\dots,r_{j-1}\). To determine \(r_j\), set
\[
t=1023-j
\]
and send
\[
C_t=\bigl(2^{et}C^*\bigr)\bmod N
\]
to the server. The server decrypts it to \(R_t=2^tR^*\), truncates to \(\bar R_t\), computes
\[
K_t=H(\bar R_t),
\]
and returns the AE encryption of the fixed message under \(K_t\).

There are only two possibilities for the unknown bit \(r_j\). For \(b\in\{0,1\}\), define the candidate truncated value
\[
S_{j,b}
=
2^{1023-j}
\left(
\sum_{i=0}^{j-1} r_i2^i + b\,2^j
\right)
\bmod 2^{1024}.
\]
Compute the two candidate keys
\[
K_{j,b}=H(S_{j,b}).
\]
Try to AE-decrypt the server's response under each candidate key. The fixed confirmation message is known, and AE authentication verifies the key. Exactly one of the two candidates will decrypt and authenticate correctly, except with negligible probability. That tells us \(r_j\).

Beginning with \(j=0\) and continuing through \(j=1023\), we recover all bits \(r_0,\dots,r_{1023}\), and hence the entire value \(R^*\). Finally compute
\[
K^*=H(R^*)
\]
(where \(R^*\) is encoded as the 1024-bit value; if the server hashes the truncated value, then \(\bar R^*=R^*\) because \(R^*\) is already 1024 bits). This is exactly the session key from the target session. The attacker can now decrypt the server's original confirmation and all subsequent traffic protected under \(K^*\).

### Practicality and efficiency

- The attack requires about \(1024\) chosen-ciphertext/key-confirmation queries to the server. Each query causes one 3072-bit RSA private-key operation on the server.
- The offline work per query is only two SHA-256 evaluations and at most two AE decryption/verification attempts. A wrong candidate key fails the AE authentication check except with negligible probability.
- No factoring of \(N\), no RSA inversion, and no collision or preimage attack on SHA-256 is needed. The hash is collision-resistant but deterministic; the attacker simply evaluates it on the two possible truncated plaintexts and uses the server's AE response to test which one is correct.
- The attack is easily parallelisable and uses negligible memory. With a typical RSA implementation, 1024 decryption queries are very practical, even if the server is rate-limited slightly.

The developer's precautions do not help. Random \(R\) only fixes one random target per session, which this adaptive attack recovers. A large \(e\) is irrelevant because RSA is multiplicatively homomorphic for every valid \(e\). SHA-256 is not an encryption or a hiding commitment; it does not prevent the attacker from testing the few possible structured inputs produced by the shifting trick. The large modulus also does not prevent the attack; in fact, because \(N\) is much larger than \(2^{2047}\), the shifted plaintext \(2^tR^*\) does not wrap modulo \(N\), so truncation exposes successive low bits of \(R^*\) cleanly.

Therefore the proposed protocol is completely insecure against an active network attacker: \(K\) can be recovered for any session with roughly one thousand server queries.
