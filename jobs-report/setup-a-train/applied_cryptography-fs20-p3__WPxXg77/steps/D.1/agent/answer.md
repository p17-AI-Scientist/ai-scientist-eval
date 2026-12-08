## Answer D.1

For textbook RSA, the decryption algorithm is

\[
\mathsf{Dec}(sk,C)=C^d \bmod N,
\]

where \(sk=(N,d)\) is the private key and the ciphertext is an integer \(C\in\{0,\dots,N-1\}\).

Here \(d\) is the modular inverse of the public exponent \(e\) modulo \(\varphi(N)=(p-1)(q-1)\), i.e.

\[
ed\equiv 1 \pmod{\varphi(N)}.
\]

Equivalently, one may use \(d\equiv e^{-1}\pmod{\lambda(N)}\) where \(\lambda(N)=\operatorname{lcm}(p-1,q-1)\).

**Correctness.** For a valid ciphertext \(C=M^e\bmod N\), decryption computes

\[
C^d\equiv (M^e)^d=M^{ed}\pmod N.
\]

Since \(ed\equiv 1\pmod{\varphi(N)}\), there exists an integer \(k\) such that \(ed=1+k\varphi(N)\). For \(\gcd(M,N)=1\), Euler's theorem gives

\[
M^{\varphi(N)}\equiv 1\pmod N,
\]

so

\[
M^{ed}=M^{1+k\varphi(N)}\equiv M\cdot (M^{\varphi(N)})^k\equiv M\pmod N.
\]

Thus \(\mathsf{Dec}(sk,\mathsf{Enc}(pk,M))=M\) for messages with \(\gcd(M,N)=1\). The same conclusion holds for all \(M\in\{0,\dots,N-1\}\) by the Chinese remainder theorem, treating the cases where \(M\) is divisible by \(p\) or \(q\) separately. Therefore textbook RSA decryption recovers the original message.
