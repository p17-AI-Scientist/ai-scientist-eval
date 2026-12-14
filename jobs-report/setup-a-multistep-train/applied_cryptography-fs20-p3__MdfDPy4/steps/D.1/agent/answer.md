# Problem D – Question D.1  

## Decryption algorithm  \(\mathsf{Dec}\)  for textbook RSA  

Let  

* public key \(\mathsf{pk}=(N,e)\) with \(N=pq\) a product of two distinct primes,  
* private key \(\mathsf{sk}=d\) satisfying  

\[
e\cdot d \equiv 1 \pmod{\phi(N)}\qquad\text{where }\phi(N)=(p-1)(q-1).
\]

The ciphertext space is \(\mathcal{C}=\{0,1,\dots ,N-1\}\) and a ciphertext is a number  

\[
C \in \mathcal{C}.
\]

---

### Algorithm \(\mathsf{Dec}_{\mathsf{sk}}(C)\)

1. **Input**: private exponent \(d\) and a ciphertext \(C\in\{0,\dots ,N-1\}\).  
2. **Compute** the plaintext candidate  

   \[
   M \;\leftarrow\; C^{\,d} \bmod N .
   \]

   (The modular exponentiation is performed with an efficient right‑to‑left binary exponentiation or any other polynomial‑time method.)  
3. **Output** \(M\).  

---

### Why this works (correctness)

For any message \(M\) with \(0\le M<N\) the encryption is  

\[
C = \mathsf{Enc}_{\mathsf{pk}}(M)=M^{\,e}\bmod N .
\]

When we apply the decryption step,

\[
\mathsf{Dec}_{\mathsf{sk}}(C) 
   = (M^{e})^{d} \bmod N
   = M^{ed}\bmod N .
\]

Since \(ed = 1 + k\phi(N)\) for some integer \(k\),

\[
M^{ed}=M^{1+k\phi(N)} = M\cdot\bigl(M^{\phi(N)}\bigr)^{k}.
\]

If \(M\) is **coprime** to \(N\) (i.e. \(\gcd(M,N)=1\)), Euler’s theorem gives \(M^{\phi(N)}\equiv1\pmod N\), therefore  

\[
M^{ed}\equiv M\pmod N.
\]

If \(M\) is a multiple of \(p\) or \(q\) (the only cases where \(\gcd(M,N)\neq 1\)), the same congruence holds because the exponentiation modulo each prime reduces to the original value (by the Chinese Remainder Theorem). Consequently, for **all** \(M\in\{0,\dots ,N-1\}\),

\[
\mathsf{Dec}_{\mathsf{sk}}\bigl(\mathsf{Enc}_{\mathsf{pk}}(M)\bigr)=M .
\]

Thus the algorithm described above correctly recovers the original plaintext from the ciphertext.
