## RSA Decryption Algorithm (Dec)

For the textbook RSA encryption scheme the public key is  
\[
\text{pk} = (N, e), \qquad N = p\,q\; (p,\;q\text{ distinct primes}),
\]
and the private key is  
\[
\text{sk} = (N, d), \qquad d\equiv e^{-1}\pmod{\phi(N)}\;\;(\phi(N)=(p-1)(q-1)).
\]

The decryption algorithm **Dec** takes as input a ciphertext \(C\) (an integer with \(0\le C < N\)) and the private key \((N,d)\), and returns the plaintext message \(M\).

---

### Algorithm `Dec( C , (N,d) )`

1. **Validate input** (optional in a theoretical description):  
   Ensure that \(C\) is an integer in the interval \([0, N-1]\). If not, abort.

2. **Modular exponentiation**:  
   Compute  
   \[
   M \;:=\; C^{\,d}\ \bmod\ N .
   \]

3. **Output**:  
   Return the integer \(M\) as the recovered plaintext (interpreted in the same encoding as the original message).

---

### Correctness Sketch  

Because \(d\) is the multiplicative inverse of \(e\) modulo \(\phi(N)\), we have  
\[
e\,d \equiv 1 \pmod{\phi(N)}.
\]
For any message \(M\) with \(\gcd(M,N)=1\) (which holds for all \(M\in\{0,\dots,N-1\}\) except the multiples of \(p\) or \(q\); those are excluded or handled separately), Euler’s theorem gives  
\[
M^{\phi(N)} \equiv 1 \pmod N.
\]
Hence
\[
C^{\,d}= (M^{e})^{d}=M^{e d}=M^{1+k\phi(N)}\equiv M\pmod N,
\]
where \(k\) is the integer satisfying \(e d = 1 + k\phi(N)\). Therefore the algorithm recovers the original message \(M\).

(If \(M\) is not coprime with \(N\) the same equality still holds because the RSA modulus is a product of two primes and the Chinese Remainder Theorem guarantees correctness for all \(M\in\{0,\dots,N-1\}\).)

---

Thus `Dec` is simply modular exponentiation with the private exponent \(d\) modulo the RSA modulus \(N\).
