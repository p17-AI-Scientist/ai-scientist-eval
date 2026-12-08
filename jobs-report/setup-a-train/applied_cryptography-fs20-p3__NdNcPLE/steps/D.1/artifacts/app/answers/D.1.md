# Question D.1: Decryption for Textbook RSA

The decryption algorithm \(\mathsf{Dec}\) takes as input the private key \((N,d)\) and a ciphertext \(C\in\{0,\dots,N-1\}\), and outputs the plaintext integer
\[
M = C^d \bmod N,
\]
where the result is represented as the unique integer in \(\{0,\dots,N-1\}\). In practice, \(C^d \bmod N\) is computed efficiently by modular exponentiation, e.g. square-and-multiply.

**Correctness.** Encryption computes
\[
C = M^e \bmod N.
\]
Therefore
\[
C^d \equiv (M^e)^d \equiv M^{ed} \pmod N.
\]
The private exponent \(d\) is chosen so that
\[
ed \equiv 1 \pmod{\varphi(N)},
\]
where \(\varphi(N)=(p-1)(q-1)\). Hence \(ed=1+k\varphi(N)\) for some integer \(k\). If \(\gcd(M,N)=1\), Euler's theorem gives
\[
M^{\varphi(N)}\equiv 1 \pmod N,
\]
so
\[
M^{ed}=M^{1+k\varphi(N)}\equiv M \pmod N.
\]
More generally, by the Chinese remainder theorem, the same congruence holds modulo both \(p\) and \(q\) (including the cases where \(M\equiv 0\pmod p\) or \(M\equiv 0\pmod q\)), so
\[
C^d\equiv M \pmod N.
\]
Since \(0\le M<N\) and \(0\le C^d\bmod N<N\), the unique representative modulo \(N\) equals \(M\). Thus decryption recovers the original plaintext.
