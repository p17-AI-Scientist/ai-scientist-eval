# Answer to Question D.1

## RSA decryption algorithm \(\mathsf{Dec}\)

Let the RSA public key be \((N, e)\) with \(N = p q\) where \(p\) and \(q\) are distinct primes, and let the private key be \(d\) satisfying
\[
    e d \equiv 1 \pmod{\phi(N)}\quad\text{with }\phi(N) = (p-1)(q-1).
\]
The ciphertext space is \(\mathcal{C}=\{0,1,\dots, N-1\}\) and a ciphertext is a number \(C\in\mathcal{C}\) that was produced by the encryption algorithm
\[
    C \gets \mathsf{Enc}_{(N,e)}(M) = M^{e} \bmod N,
\]
for a plaintext \(M\in\{0,\dots, N-1\}\).

The decryption algorithm \(\mathsf{Dec}_{(N,d)}\) takes as input the private key \(d\) and a ciphertext \(C\) and outputs the original message \(M\).  It proceeds as follows:

1. **Modular exponentiation**
   \[\displaystyle M \gets C^{d} \bmod N.\]
   The exponentiation is performed with an efficient method such as square‑and‑multiply (or binary exponentiation).  The result is a number in \([0, N-1]\).

2. *(Optional CRT optimisation)* – In practice the computation is performed using the Chinese Remainder Theorem to speed up the exponentiation:
   * Compute \(d_p = d \bmod (p-1)\) and \(d_q = d \bmod (q-1)\).
   * Compute the two residues
     \[\displaystyle M_p = C^{d_p} \bmod p,\qquad M_q = C^{d_q} \bmod q.\]
   * Compute the coefficient \(q_{\text{inv}} = q^{-1} \bmod p\) (the modular inverse of \(q\) modulo \(p\)).
   * Recombine using CRT:
     \[\displaystyle M = (M_q + q\, (q_{\text{inv}}\,(M_p - M_q) \bmod p)) \bmod N.\]
   This yields the same value as step 1 but with roughly a four‑fold speed improvement.

3. **Return** \(M\).

## Correctness argument

Because \(e d \equiv 1 \pmod{\phi(N)}\), there exists an integer \(k\) such that \(e d = 1 + k\phi(N)\).  For any plaintext \(M\) with \(0 < M < N\) and \(\gcd(M,N)=1\) (i.e., \(M\) not a multiple of \(p\) or \(q\)), Euler's theorem gives
\[
    M^{\phi(N)} \equiv 1 \pmod N.
\]
Hence
\[
    C^{d} = (M^{e})^{d} = M^{e d} = M^{1 + k\phi(N)} = M \cdot (M^{\phi(N)})^{k} \equiv M \cdot 1^{k} \equiv M \pmod N.
\]
If \(M\) is a multiple of \(p\) or \(q\) (the case \(M=0\) or \(M\) shares a factor with \(N\)), the same equality holds trivially because both sides are zero modulo the corresponding prime.  Therefore the algorithm always recovers the original plaintext.

Thus the RSA decryption algorithm is simply modular exponentiation of the ciphertext with the secret exponent \(d\) modulo \(N\), optionally accelerated by CRT, and it is provably correct under the standard RSA assumptions.
