The user wants the answer for Problem 3, Question D.1 (1 point) about the decryption algorithm for textbook RSA.
I need to write the answer in Markdown format.

Question D.1 asks to describe the algorithm Dec for textbook RSA.
Textbook RSA decryption takes a ciphertext $C$ and the private key $d$ and returns the message $M$.
The algorithm is simply $M = C^d \bmod N$.

I should describe it clearly.

Input: Ciphertext $C \in \{0, \dots, N-1\}$ and private key $d$ (along with the modulus $N$).
Output: Plaintext $M \in \{0, \dots, N-1\}$.
Computation: $M \leftarrow C^d \bmod N$.

Let's write it out formally.

```markdown
The decryption algorithm $\text{Dec}$ for textbook RSA takes as input a ciphertext $C \in \{0, \dots, N-1\}$ and the private decryption key $d$ (along with the public modulus $N$). It computes the plaintext message $M$ by applying modular exponentiation:

$$ M \leftarrow C^d \bmod N $$

The algorithm outputs $M$ if $0 \le M
