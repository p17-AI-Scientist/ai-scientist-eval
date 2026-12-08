## Question D.1

For textbook RSA with public key \((N,e)\) and private key \(d\), decryption is the deterministic algorithm
\[
\mathsf{Dec}_{(N,d)}(C)=C^d \bmod N.
\]
That is, given a ciphertext \(C\in\{0,\dots,N-1\}\), compute the integer \(C^d\), reduce it modulo \(N\), and output the resulting residue \(M\in\{0,\dots,N-1\}\).

Here \(d\) is chosen so that
\[
ed\equiv 1 \pmod{\varphi(N)}
\]
(equivalently, one may use \(d\equiv e^{-1}\pmod{\lambda(N)}\), where \(\lambda(N)=\operatorname{lcm}(p-1,q-1)\)). Correctness follows because for \(C=M^e\bmod N\),
\[
\mathsf{Dec}_{(N,d)}(C)
\equiv C^d
\equiv (M^e)^d
\equiv M^{ed}
\equiv M \pmod N,
\]
using \(ed\equiv 1\pmod{\varphi(N)}\) and Euler’s theorem for \(\gcd(M,N)=1\); the equality also holds for the exceptional cases by the Chinese remainder theorem. Thus decryption returns the original message \(M\) modulo \(N\).
