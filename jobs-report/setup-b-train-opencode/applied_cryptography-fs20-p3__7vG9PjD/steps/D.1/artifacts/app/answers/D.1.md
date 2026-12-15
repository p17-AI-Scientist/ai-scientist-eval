# Question D.1 — The RSA Decryption Algorithm

## The Dec Algorithm for Textbook RSA

For the textbook RSA encryption scheme, the **decryption algorithm** $\text{Dec}$ takes as input the secret key $d$ and a ciphertext $C \in \{0, 1, \dots, N-1\}$, and recovers the original plaintext $M$ by computing:

$$\text{Dec}_{d}(C) = C^{\,d} \bmod N$$

### Formal Description

- **Input:**
  - The private (decryption) exponent $d$, which satisfies $e \cdot d \equiv 1 \pmod{\lambda(N)}$, where $\lambda(N) = \text{lcm}(p-1, q-1)$ is Carmichael's totient function. Equivalently, $e \cdot d \equiv 1 \pmod{\phi(N)}$ where $\phi(N) = (p-1)(q-1)$.
  - A ciphertext $C$ with $0 \leq C < N$.

- **Output:**
  - The plaintext message $M$, where $0 \leq M < N$.

- **Computation:**
  $$M \leftarrow C^{\,d} \bmod N$$

### Correctness Justification

The correctness of this algorithm follows from Euler's theorem (or more precisely, from the Chinese Remainder Theorem applied to the factorization $N = pq$).

Since $e \cdot d \equiv 1 \pmod{\lambda(N)}$, there exists an integer $k$ such that:

$$e \cdot d = 1 + k \cdot \lambda(N)$$

Therefore, upon encryption and then decryption:

$$C^{\,d} \equiv \left(M^{\,e}\right)^{\,d} = M^{\,e \cdot d} = M^{\,1 + k \cdot \lambda(N)} \equiv M \pmod{p}$$

and similarly:

$$C^{\,d} \equiv M^{\,1 + k \cdot \lambda(N)} \equiv M \pmod{q}$$

(since $M^{\lambda(N)} \equiv 1 \pmod{p}$ and $M^{\lambda(N)} \equiv 1 \pmod{q}$ for all $M$ coprime to $p$ and $q$, and the congruence also holds when $M \equiv 0 \pmod{p}$ or $M \equiv 0 \pmod{q}$ by direct verification).

Since $C^{\,d} \equiv M \pmod{p}$ and $C^{\,d} \equiv M \pmod{q}$, and $p$ and $q$ are distinct primes, the Chinese Remainder Theorem gives:

$$C^{\,d} \equiv M \pmod{pq}$$

i.e., $C^{\,d} \equiv M \pmod{N}$. Since both $C^{\,d} \bmod N$ and $M$ lie in the range $[0, N-1]$, they are equal, and the decryption recovers the original message $M$.

### Computational Considerations

The modular exponentiation $C^{\,d} \bmod N$ is computed efficiently using the **square-and-multiply** (binary exponentiation) algorithm, which requires $O(\log d)$ modular multiplications. For large $N$ (e.g., 2048 bits or more), this computation is feasible for the key holder but would be infeasible for an adversary without $d$.

Additionally, the decryption can be sped up using the **Chinese Remainder Theorem (CRT) optimization**: instead of computing $C^{\,d} \bmod N$ directly, one computes:

$$M_p = C^{\,d} \bmod p \quad \text{and} \quad M_q = C^{\,d} \bmod q$$

and then reconstructs $M$ from $(M_p, M_q)$ via CRT. This is significantly faster since the modular exponentiations are performed on roughly half as many bits.
