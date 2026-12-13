# Question D.1: RSA Decryption Algorithm

## The Decryption Algorithm

For the textbook RSA encryption scheme, where encryption is defined as:
$$C \;=\; M^{e} \bmod N$$

the decryption algorithm **Dec** is:

**Input:** A ciphertext $C \in \{0, 1, \dots, N-1\}$ and the private key $d$ (where $d \equiv e^{-1} \pmod{\phi(N)}$ and $\phi(N) = (p-1)(q-1)$).

**Output:** The plaintext message $M \in \{0, 1, \dots, N-1\}$.

**Algorithm:**
$$M \;=\; C^{d} \bmod N$$

### Step-by-Step Description

1. Take the ciphertext $C$ (an integer in the range $[0, N-1]$) and the private exponent $d$.
2. Compute $M = C^{d} \bmod N$ using **modular exponentiation** (e.g., the square-and-multiply method).
3. Output $M$.

### Correctness Justification

The correctness follows from Euler's theorem. By construction, $d$ satisfies:
$$e \cdot d \;\equiv\; 1 \pmod{\phi(N)}$$
which means there exists an integer $k$ such that $e \cdot d = 1 + k \cdot \phi(N)$.

Therefore:
$$
M \;=\; C^{d} \bmod N \;=\; (M^{e})^{d} \bmod N \;=\; M^{ed} \bmod N \;=\; M^{1 + k\phi(N)} \bmod N
$$

By Euler's theorem, since $\gcd(M, N) = 1$ (for messages coprime to $N$), we have $M^{\phi(N)} \equiv 1 \pmod{N}$, so:
$$M^{1 + k\phi(N)} \;\equiv\; M \cdot (M^{\phi(N)})^{k} \;\equiv\; M \cdot 1^{k} \;\equiv\; M \pmod{N}$$

Thus $M = C^{d} \bmod N$ recovers the original message. (When $\gcd(M, N) \neq 1$, the result still holds by the Chinese Remainder Theorem, since $p$ and $q$ are prime.)

### Complexity

The computation $C^{d} \bmod N$ can be performed in $O(\log d)$ modular multiplications using the **square-and-multiply** (binary exponentiation) algorithm, which runs in polynomial time in the bit-length of $N$.
