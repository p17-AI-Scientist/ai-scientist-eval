# Problem 3, Question D.2 — Security of Textbook RSA and Integer Factorization

## The Relationship

The security of textbook RSA is **based on** (or **reduces to**) the hardness of the **integer factorization problem**. Specifically, the relationship can be stated in two directions:

### 1. Factoring Breaks RSA (Factoring ≥ Breaking RSA)

If an adversary can efficiently factor the modulus \(N = pq\) into its two prime factors \(p\) and \(q\), then the adversary can break the RSA scheme completely. The attack proceeds as follows:

1. Given \(N\), factor it to obtain \(p\) and \(q\).
2. Compute Euler's totient \(\varphi(N) = (p-1)(q-1)\).
3. Compute the private exponent \(d \equiv e^{-1} \pmod{\varphi(N)}\) using the extended Euclidean algorithm.
4. Now the adversary possesses the full private key \((N, d)\) and can decrypt any ciphertext \(C\) by computing \(M = C^d \bmod N\).

Thus, **any algorithm that solves integer factorization in polynomial time yields a polynomial-time algorithm for breaking textbook RSA**. In complexity-theoretic terms, breaking RSA is polynomial-time reducible to factoring.

### 2. Breaking RSA Does Not Necessarily Imply Factoring (The RSA Problem)

The converse is more subtle. The **RSA problem** is defined as: given \((N, e)\) and a ciphertext \(C = M^e \bmod N\), compute \(M\). It is **not known** whether solving the RSA problem is computationally equivalent to factoring \(N\). No polynomial-time reduction from factoring to the RSA problem has been proven (or disproven). However:

- **It is widely believed** that for appropriately chosen parameters (e.g., large, randomly chosen primes \(p, q\); public exponent \(e\) coprime to \(\varphi(N)\)), the RSA problem is as hard as factoring. This is the **RSA assumption**.
- There are special cases where the RSA problem is easier than factoring (e.g., small public exponent with small messages, see below), showing that the equivalence is not unconditional.

### 3. Textbook RSA Has Additional Weaknesses Beyond Factoring

Even without factoring \(N\), textbook RSA has several structural vulnerabilities that go beyond the factoring problem:

- **Malleability:** For any \(\alpha \in \mathbb{Z}_N^*\), the ciphertext \(C' = \alpha^e \cdot C \bmod N\) decrypts to \(M' = \alpha \cdot M \bmod N\). An adversary can modify ciphertexts and learn about the plaintext, making textbook RSA trivially vulnerable to chosen-ciphertext attacks.
- **Small-Message Attack:** If the message \(M\) is small (e.g., \(M < \sqrt[e]{N}\)), then \(M^e < N\), so \(C = M^e \bmod N = M^e\) as an integer. The adversary can recover \(M\) by computing the integer \(e\)-th root of \(C\) without any knowledge of the private key.
- **Determinism:** Encrypting the same message always yields the same ciphertext, enabling brute-force attacks for small message spaces (e.g., guessing passwords).

### Summary

The security of textbook RSA **rests on the conjectured hardness of integer factorization**: breaking the scheme is at least as easy as factoring the modulus \(N\). If factoring can be done efficiently, RSA is broken. Whether breaking RSA implies factoring remains an open question, but for practical purposes the schemes are considered equivalent. However, textbook RSA in its raw form has additional structural weaknesses (malleability, small-message vulnerability, determinism) that make it insecure in practice regardless of the factoring assumption. This is why real-world RSA encryption always uses randomized padding schemes such as RSAES-OAEP.
