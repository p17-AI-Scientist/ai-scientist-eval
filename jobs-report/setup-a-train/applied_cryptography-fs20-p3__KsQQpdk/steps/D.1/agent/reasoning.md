The user wants me to answer Question D.1 from an exam.
The question asks for the description of the Dec algorithm for textbook RSA.
Textbook RSA decryption is simply $M = C^d \bmod N$.
I need to write this in Markdown format, with rigorous reasoning if applicable (though this is a straightforward definition).
The output file path is `/app/answers/D.1.md`.

Structure:
1. State the algorithm clearly.
2. Provide the mathematical formula.
3. Briefly explain why it works (Euler's theorem / Fermat's Little Theorem) to add rigor as requested ("Give rigorous reasoning for each claim").

Algorithm Dec:
Input: Private key $d$, modulus $N$, ciphertext $C$.
Output: Plaintext $M$.
Computation: $M \leftarrow C^d \bmod N$.

Reasoning for correctness:
We know $N = pq$.
$C \equiv M^e \pmod N$.
$M' \equiv C^d \equiv (M^e)^d \equiv M^{ed} \pmod N$.
Since $ed \equiv 1 \pmod{\phi(N)}$, we have $ed = k\phi(N) + 1$.
So $M^{ed} \equiv M^{k\phi(N) + 1} \equiv (M^{\phi(N)})^k \cdot M \pmod N$.
By Euler's theorem, if $\gcd(M, N) = 1$, then $M^{\phi(N)} \equiv 1 \pmod N$, so $M^{ed} \equiv 1^k \cdot M \equiv M \pmod N$.
If $\gcd(M, N) \neq 1$, since $N$ is a product of two distinct primes, $M$ must be a multiple of $p$ or $q$ (or both). One can show using Fermat's Little Theorem and the Chinese Remainder Theorem that $M^{ed} \equiv M \pmod N$ still holds.

The question asks for the *algorithm*, so the core answer is the formula. I will provide the formula and the verification of correctness.

Drafting the response:
### Algorithm Description

The decryption algorithm $\text{Dec}_{sk}(C)$ for textbook RSA takes the secret key $sk = (N, d)$ and a ciphertext $C \in \{0, \dots, N-1\}$ as input. The algorithm computes the plaintext $M$ using the following modular exponentiation:

$$ M \leftarrow C^d \bmod N $$

### Correctness Reasoning

To justify this algorithm, we must show that $C^d \equiv M \pmod N$.

1.  **Key Generation Property:** The keys are generated such that $ed \equiv 1 \pmod{\phi(N)}$, where $\phi(N) = (p-1)(q-1)$. This implies there exists an integer $k$ such that $ed = k\phi(N) + 1$.
2.  **Substitution:** Substituting the encryption relation $C \equiv M^e \pmod N$ into the decryption formula:
    $$ C^d \equiv (M^e)^d \equiv M^{ed} \equiv M^{k\phi(N) + 1} \pmod N $$
3.  **Case $\gcd(M, N) = 1$:** By Euler's theorem, $M^{\phi(N)} \equiv 1 \pmod N$. Thus:
    $$ M^{k\phi(N) + 1} \equiv (M^{\phi(N)})^k \cdot M \equiv 1^k \cdot M \equiv M \pmod N $$
4.  **Case $\gcd(M, N) \neq 1$:** Since $N=pq$, this implies $M$ is a multiple of $p$ or $q$. It can be proven (often using the Chinese Remainder Theorem) that the congruence $M^{ed} \equiv M \pmod N$ holds for all $M \in \mathbb{Z}_N$, not just those coprime to $N$.

Thus, the algorithm correctly recovers the original message $M$.
