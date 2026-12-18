```markdown
# Nonce-Based MAC Scheme

## Syntax

A nonce-based MAC scheme consists of three algorithms:

1. **Key Generation (KGen)**: A probabilistic algorithm that takes no input and outputs a key \( K \).
   \[
   K \gets \text{KGen}(1^\lambda)
   \]
   where \( \lambda \) is the security parameter.

2. **Tagging (Tag)**: A deterministic algorithm that takes a key \( K \), a message \( M \), and a nonce \( N \), and outputs a tag \( T \).
   \[
   T \gets \text{Tag}(K, M, N)
   \]

3. **Verification (Vfy)**: A deterministic algorithm that takes a key \( K \), a message \( M \), a nonce \( N \), and a tag \( T \), and outputs a binary value \( b \in \{0, 1\} \).
   \[
   b \gets \text{Vfy}(K, M, N, T)
   \]

## Correctness

A nonce-based MAC scheme must satisfy the following correctness property: for all keys \( K \) output by KGen, all messages \( M \), and all nonces \( N \), the following holds:
\[
\text{Vfy}(K, M, N, \text{Tag}(K, M, N)) = 1
\]
This means that a tag generated for a given key, message, and nonce should always verify correctly for the same key, message, and nonce.
```
