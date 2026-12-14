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

# RSA Decryption Algorithm (Dec)

For the textbook RSA scheme the public key is a pair \((N, e)\) where

- \(N = p q\) is the product of two distinct primes \(p\) and \(q\),
- \(e\) is an integer coprime to \(\varphi(N) = (p-1)(q-1)\).

The private key consists of the decryption exponent \(d\) satisfying

\[
    e d \equiv 1 \pmod{\varphi(N)}.
\]

Given a ciphertext \(C\) (with \(0 \le C < N\)), the decryption algorithm \(\text{Dec}\) recovers the original message \(M\) as follows.

---

## Algorithm \(\text{Dec}_{(N,d)}(C)\)

1. **Input validation** – Ensure that the ciphertext is an integer in the range \([0, N-1]\). If not, reject the input.
2. **Modular exponentiation** – Compute
   
   \[
       M \equiv C^{\,d} \pmod{N}.
   \]
   This can be performed efficiently with the binary‑exponentiation (square‑and‑multiply) technique, which runs in time \(O(\log d)\).
3. **Output** – Return the integer \(M\).  Interpreting \(M\) as the original plaintext (e.g., converting it back to a byte string) completes the decryption.

---

## Correctness Sketch

Since \(e d \equiv 1 \pmod{\varphi(N)}\), there exists an integer \(k\) such that

\[
    e d = 1 + k\varphi(N).
\]

For a valid ciphertext \(C = M^{e} \bmod N\) we have

\[
    C^{d} \equiv (M^{e})^{d} = M^{ed} \equiv M^{1 + k\varphi(N)} \equiv M \cdot (M^{\varphi(N)})^{k} \pmod{N}.
\]

Euler’s theorem tells us that \(M^{\varphi(N)} \equiv 1 \pmod{N}\) whenever \(\gcd(M,N)=1\).  If \(M\) is a multiple of \(p\) or \(q\) the congruence still holds because the computation is performed modulo each prime separately and the Chinese Remainder Theorem guarantees the combined result modulo \(N\).  Hence \(C^{d} \equiv M \pmod{N}\), i.e., the algorithm indeed recovers the original message.

---

## Complexity

The dominant cost is the modular exponentiation in step 2.  Using square‑and‑multiply the algorithm requires \(O(\log d)\) modular multiplications, each of which is performed on numbers of size \(\log N\) bits.  Thus the overall time is polynomial in the length of the RSA key.

---

**Answer:** The RSA decryption algorithm takes a ciphertext \(C\) and computes \(M = C^{d}\bmod N\) using modular exponentiation, returning \(M\) as the original plaintext.  Its correctness follows from the relation \(ed \equiv 1 \pmod{\varphi(N)}\) and Euler’s theorem (or the Chinese Remainder Theorem).
