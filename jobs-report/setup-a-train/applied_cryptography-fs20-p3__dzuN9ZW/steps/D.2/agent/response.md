

### Question D.2

The security of the textbook RSA scheme is fundamentally predicated on the computational hardness of the **Integer Factorization Problem (IFP)**. The relationship between the two is defined as follows:

1.  **Dependency of the Private Key:**
    The private decryption key $d$ is computed as the modular multiplicative inverse of the public exponent $e$ modulo $\phi(N)$, satisfying $d \cdot e \equiv 1 \pmod{\phi(N)}$. The value $\phi(N)$ is defined as $(p-1)(q-1)$, where $p$ and $q$ are the prime factors of $N$. Therefore, the ability to compute the private key $d$ is directly contingent upon the knowledge of the factorization of $N$.

2.  **Reduction of Security to Factoring:**
    There is a formal reduction showing that **inverting the RSA function is no harder than factoring integers**.
    *   If an efficient algorithm $\mathcal{A}$ exists that can factor $N$ into $p$ and $q$ in polynomial time, one can construct an algorithm $\mathcal{B}$ that breaks the RSA scheme:
        1.  $\mathcal{B}$ takes the public key $(N, e)$ as input.
        2.  $\mathcal{B}$ runs $\mathcal{A}$ on $N$ to obtain $p$ and $q$.
        3.  $\mathcal{B}$ computes $\phi(N) = (p-1)(q-1)$.
        4.  $\mathcal{B}$ computes $d = e^{-1} \bmod \phi(N)$.
    *   Since $\mathcal{B}$ successfully recovers the secret key, this proves that if the Integer Factorization Problem is computationally easy, the RSA scheme is broken. Conversely, the security of RSA relies on the assumption that no efficient algorithm exists for factoring large semiprimes.

3.  **Context of Textbook RSA:**
    It is important to distinguish between the hardness of inverting the mathematical trapdoor function and the scheme's conformity to modern security definitions. While the *key recovery* security relies on the hardness of factorization, the specific **textbook RSA** construction defined by $C = M^e \bmod N$ is deterministic and malleable. As established in Question C, deterministic encryption cannot satisfy semantic security (IND-CPA). Therefore, even if the Integer Factorization Problem remains hard (preventing key recovery), the textbook RSA scheme itself does not provide semantic security or indistinguishability in the presence of chosen plaintexts.