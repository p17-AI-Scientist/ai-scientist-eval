The security of the textbook RSA encryption scheme is closely related to the hardness of the integer factorisation problem. Here's the relationship:

1. **RSA Assumption**: The security of RSA is based on the assumption that given the public key $(N, e)$, it is computationally infeasible for an adversary to compute the private key $d$ or to factorise $N$ into its prime components $p$ and $q$.

2. **Integer Factorisation**: The integer factorisation problem states that given a composite number $N$, finding its prime factors is computationally hard, especially when $N$ is the product of two large primes. In the context of RSA, $N$ is such a composite number.

3. **Connection**: If an adversary can factorise $N$ into $p$ and $q$, they can compute the private key $d$ using the formula $d = e^{-1} \mod \phi(N)$, where $\phi(N) = (p-1)(q-1)$. This would allow the adversary to decrypt any ciphertext, thus breaking the RSA scheme.

4. **Reduction**: The security of RSA can be reduced to the hardness of integer factorisation. This means that if there exists an efficient algorithm to factorise integers, then there exists an efficient algorithm to break RSA. Conversely, if RSA is secure, then integer factorisation must be hard.

Therefore, the security of the RSA encryption scheme relies on the assumption that the integer factorisation problem is computationally infeasible for large integers. This is why RSA is considered secure when $N$ is a large composite number with large prime factors.
