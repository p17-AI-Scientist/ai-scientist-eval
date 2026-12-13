# Problem 3D.1 — Decryption Algorithm for Textbook RSA

## Description of $\mathsf{Dec}$

The decryption algorithm $\mathsf{Dec}$ for textbook RSA takes as input the secret key and a ciphertext, and recovers the original plaintext message.

**Input:**
- The secret key $(N, d)$, where $N = pq$ for two primes $p$ and $q$, and $d \equiv e^{-1} \bmod{\phi(N)}$ with $\phi(N) = (p-1)(q-1)$.
- A ciphertext $C \in \{0, 1, \ldots, N-1\}$.

**Output:**
- The plaintext message $M \in \{0, 1, \ldots, N-1\}$.

**Algorithm:**

\[
M \;=\; C^{\,d} \bmod N.
\]

That is, the receiver raises the ciphertext $C$ to the power $d$ modulo $N$.

## Correctness Justification

The decryption correctly recovers $M$ because $ed \equiv 1 \pmod{\phi(N)}$, which implies $ed = 1 + k\phi(N)$ for some integer $k \geq 0$.

For any message $M \in \{0, \ldots, N-1\}$ (i.e., any $M \in \mathbb{Z}_N$), we have:

\[
C^{\,d} \equiv \big(M^{\,e}\big)^{\,d} \equiv M^{\,ed} \equiv M^{\,1 + k\phi(N)} \pmod{N}.
\]

When $\gcd(M, N) = 1$, this follows directly from **Euler's theorem**, which states that $M^{\phi(N)} \equiv 1 \pmod{N}$, giving:

\[
M^{\,1 + k\phi(N)} \equiv M \cdot \big(M^{\phi(N)}\big)^{\,k} \equiv M \cdot 1^{\,k} \equiv M \pmod{N}.
\]

When $\gcd(M, N) \neq 1$, since $N = pq$ with $p, q$ prime, we have $M \equiv 0 \pmod{p}$ or $M \equiv 0 \pmod{q}$ (or both). Using the Chinese Remainder Theorem, one can show that $M^{\,ed} \equiv M \pmod{N}$ still holds in all cases. In particular:

- If $p \mid M$, then $M^{\,ed} \equiv 0 \equiv M \pmod{p}$, and by Euler's theorem modulo $q$ we have $M^{\,ed} \equiv M \pmod{q}$. By the Chinese Remainder Theorem, $M^{\,ed} \equiv M \pmod{N}$.
- The symmetric argument holds if $q \mid M$.
- If both $p \mid M$ and $q \mid M$, then $M \equiv 0 \pmod{N}$ and $M^{\,ed} \equiv 0 \equiv M \pmod{N}$.

Thus, for **all** $M \in \{0, \ldots, N-1\}$, decryption recovers the original message:

\[
\mathsf{Dec}_{(N,\,d)}\big(\mathsf{Enc}_{(N,\,e)}(M)\big) \;=\; \big(M^{\,e}\bmod N\big)^{\,d} \bmod N \;=\; M.
\]
