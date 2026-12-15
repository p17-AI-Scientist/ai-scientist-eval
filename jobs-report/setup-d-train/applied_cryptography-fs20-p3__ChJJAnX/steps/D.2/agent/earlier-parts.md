# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 4

## Problem context

The textbook RSA encryption scheme has ciphertexts $C$ in which $C = M^e \bmod N$. Here $M$ is a message interpreted as a number between 0 and $N-1$, $(N, e)$ is the public encryption key, $d$ is the private decryption key, and $N = pq$ is a product of two primes $p$ and $q$.

## Question D.1 (1 point)

Describe the algorithm Dec for this scheme.

## How to submit

Write your complete answer to `/app/answers/D.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

### Answer to Problem 3, Question D.1

The decryption algorithm (Dec) for the RSA encryption scheme is designed to reverse the encryption process and retrieve the original plaintext message $M$ from the ciphertext $C$. Given the ciphertext $C = M^e \bmod N$, the decryption algorithm computes the plaintext $M$ as follows:

1. **Input**: The ciphertext $C$ and the private key $d$.
2. **Process**: Compute $M = C^d \bmod N$.
3. **Output**: The plaintext message $M$.

The private key $d$ is the modular multiplicative inverse of the public exponent $e$ modulo $\phi(N)$, where $\phi(N) = (p-1)(q-1)$ and $N = pq$ is the product of two primes $p$ and $q$. This ensures that $d$ exists and is unique modulo $\phi(N)$.

The correctness of the decryption algorithm is guaranteed by the properties of modular arithmetic and the choice of $d$ as the modular inverse of $e$. Specifically, since $ed \equiv 1 \bmod \phi(N)$, it follows that $C^d \equiv M^{ed} \equiv M^{k\phi(N)+1} \equiv M \bmod N$ for some integer $k$. This ensures that the original message $M$ is recovered from the ciphertext $C$.

In summary, the decryption algorithm Dec for the RSA scheme is defined as:

$$\text{Dec}(C, d) = C^d \bmod N$$
