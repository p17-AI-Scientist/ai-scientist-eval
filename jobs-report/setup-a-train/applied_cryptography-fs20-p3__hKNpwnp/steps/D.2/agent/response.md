

## Problem 3, Question D.2

The security of the textbook RSA scheme is fundamentally based on the computational difficulty of the **integer factorization problem**. The relationship between the two is defined by the construction of the private key and the trapdoor function.

### 1. The Trapdoor and Key Derivation
In the RSA scheme, the public key consists of the modulus $N$ and the public exponent $e$, while the private key is the exponent $d$. The relationship between these values is defined by the congruence:
$$ ed \equiv 1 \pmod{\phi(N)} $$
To compute the private key $d$, one must first calculate the Euler totient function $\phi(N)$. Since the modulus $N$ is the product of two distinct large primes $p$ and $q$ (i.e., $N = pq$), the totient function is calculated as:
$$ \phi(N) = (p-1)(q-1) $$

### 2. Reduction from Factorization to Breaking RSA
The security relationship can be explained through the following logical reduction:
*   **Computing $d$ requires $\phi(N)$:** An adversary who knows only the public parameters $(N, e)$ cannot easily compute $d$ because they cannot solve for the modular inverse without knowing $\phi(N)$.
*   **Computing $\phi(N)$ requires factorization:** To calculate $\phi(N) = (p-1)(q-1)$, an adversary must know the prime factors $p$ and $q$.
*   **Conclusion:** If an adversary has an efficient algorithm to **factor** the integer $N$ into $p$ and $q$, they can:
    1.  Compute $\phi(N)$.
    2.  Compute $d \equiv e^{-1} \pmod{\phi(N)}$.
    3.  Use $d$ to decrypt any ciphertext.

Thus, the problem of breaking the scheme (recovering the private key) is **reducible** to the problem of integer factorization. If integer factorization is computationally infeasible, it is assumed that recovering the private key $d$ is also infeasible.

### 3. The RSA Problem vs. Factorization
While it is established that Factoring $\implies$ Breaking RSA, the reverse implication (Breaking RSA $\implies$ Factoring) is not strictly proven. The "RSA Problem" asks if it is possible to recover the message $M$ from $C = M^e \bmod N$ without knowing $d$. It is widely conjectured that inverting the RSA function is computationally equivalent to factoring $N$, but strictly speaking, the security of RSA relies on the assumption that no such efficient inversion algorithm exists, which would generally require an efficient factorization algorithm to be discovered.