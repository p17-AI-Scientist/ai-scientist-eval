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

# Decryption Algorithm for Textbook RSA

## RSA Parameters

- Two distinct large primes $p$ and $q$
- Modulus $N = pq$
- Public encryption exponent $e$ such that $\gcd(e, \phi(N)) = 1$, where $\phi(N) = (p-1)(q-1)$
- Private decryption exponent $d$ such that $ed \equiv 1 \pmod{\phi(N)}$, i.e., $ed = 1 + k\phi(N)$ for some integer $k$
- Public key: $(N, e)$; Private key: $d$ (along with optionally $p, q$ for speedup)

## Algorithm `Dec`

**Input:** A ciphertext $C \in \mathbb{Z}_N$ (i.e., an integer with $0 \leq C < N$), and the private decryption key $d$.

**Output:** The plaintext message $M \in \mathbb{Z}_N$.

**Computation:**

1. Compute $M = C^d \bmod N$.

2. Return $M$.

## Correctness Justification

We show that for any message $M \in \mathbb{Z}_N$, decrypting the ciphertext $C \equiv M^e \pmod{N}$ recovers $M$. That is:

$$C^d \equiv (M^e)^d \equiv M^{ed} \equiv M \pmod{N}.$$

Since $ed \equiv 1 \pmod{\phi(N)}$, we have $ed = 1 + k\phi(N)$ for some integer $k \geq 0$. Thus:

$$M^{ed} \equiv M^{1 + k\phi(N)} \equiv M \cdot (M^{\phi(N)})^k \pmod{N}.$$

By Euler's theorem, if $\gcd(M, N) = 1$, then $M^{\phi(N)} \equiv 1 \pmod{N}$, giving $M^{ed} \equiv M \pmod{N}$.

If $\gcd(M, N) \neq 1$, since $N = pq$ with $p, q$ prime, we must have $M \equiv 0 \pmod{p}$ or $M \equiv 0 \pmod{q}$ (or both). The congruence $M^{ed} \equiv M \pmod{p}$ holds in all cases: if $p \nmid M$, then Euler's theorem gives $M^{ed} \equiv M \pmod{p}$; if $p \mid M$, then $M^{ed} \equiv 0 \equiv M \pmod{p}$. Similarly, $M^{ed} \equiv M \pmod{q}$. By the Chinese Remainder Theorem (since $p \neq q$), it follows that $M^{ed} \equiv M \pmod{N}$.

Hence $C^d \bmod N$ always recovers the original message $M$.
