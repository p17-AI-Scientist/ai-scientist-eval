# Problem 3D.1 — RSA Decryption Algorithm

## The Dec Algorithm for Textbook RSA

Given the ciphertext $C \in \{0, 1, \ldots, N-1\}$ and the private key $d$ (with $N = pq$ known), the decryption algorithm computes:

$$
M \leftarrow C^{\,d} \bmod N
$$

The output $M$ is the plaintext message, interpreted as an integer in $\{0, 1, \ldots, N-1\}$.

## Algorithm in Pseudocode

```
Dec(sk = d, N, C):
    1.  Input:  C ∈ {0, 1, …, N − 1}  (ciphertext)
        d, N                                (private key and modulus)
    2.  M ← C^d mod N                       (modular exponentiation)
    3.  Output: M                            (plaintext as an integer)
```

## Why This Works (Correctness Justification)

The correctness follows from Euler's theorem. During key generation, $d$ is chosen so that $e \cdot d \equiv 1 \pmod{\varphi(N)}$, where $\varphi(N) = (p-1)(q-1)$. Therefore there exists an integer $k$ such that $ed = 1 + k \cdot \varphi(N)$, and for any message $M \in \{0, 1, \ldots, N-1\}$:

$$
\begin{aligned}
M^{\,ed} &\equiv M^{\,1 + k \cdot \varphi(N)} \pmod{N} \\
&= M \cdot \big(M^{\varphi(N)}\big)^k \pmod{N}
\end{aligned}
$$

- If $\gcd(M, N) = 1$, Euler's theorem gives $M^{\varphi(N)} \equiv 1 \pmod{N}$, so $M^{\,ed} \equiv M \pmod{N}$.
- If $\gcd(M, N) \neq 1$ (i.e., $M \equiv 0 \pmod{p}$ or $M \equiv 0 \pmod{q}$), the congruence still holds by a standard argument using the Chinese Remainder Theorem: one verifies $M^{\,ed} \equiv M \pmod{p}$ and $M^{\,ed} \equiv M \pmod{q}$ separately (one of the factors is trivially $0$ and the other follows from Fermat's little theorem), and then lifts to $\pmod{N}$.

Thus $\mathsf{Dec}(d, N, \mathsf{Enc}(e, N, M)) = M^{\,ed} \bmod N = M$ for all $M \in \{0, 1, \ldots, N-1\}$.
