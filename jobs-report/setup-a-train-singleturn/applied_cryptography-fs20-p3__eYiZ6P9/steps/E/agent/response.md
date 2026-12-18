

# Solution to Question E

## Attack Description
The developer's claim that the scheme is secure is fundamentally flawed. The primary security failure is that **the server holds the private decryption key $d$**, meaning it can trivially recover the plaintext $R^*$ and subsequently the session key $K$ for any session. 

The attack is straightforward:
1. The server receives the target ciphertext $C^*$.
2. Using its private key $d$, the server computes the textbook RSA decryption: 
   $R' = (C^*)^d \bmod N$.
3. Since $C^* = (R^*)^e \bmod N$, Euler's theorem guarantees that $R' = R^*$.
4. The server then computes $K = \text{SHA-256}(R')$ exactly as specified in the protocol.

The server now possesses the exact session key $K$. The developer's reliance on hashing random values provides zero protection against a party that can perform RSA decryption, which the server inherently can.

## Analysis of the Hint & Multiplicative Homomorphism
The hint directs attention to the **multiplicative homomorphism** property of textbook RSA. For any integer $t$, if an adversary (or the server itself) modifies the ciphertext in transit to $C_t = 2^{et}C^* \bmod N$, the server's decryption will yield:
$$
R_t = (C_t)^d \bmod N = \left(2^{et} \cdot (R^*)^e\right)^d \bmod N = 2^{etd} \cdot R^* \bmod N
$$
Since $ed \equiv 1 \pmod{\phi(N)}$, this simplifies to:
$$
R_t = 2^t R^* \bmod N
$$
When the server truncates $R_t$ to its least significant 1024 bits, it computes:
$$
K_t = \text{SHA-256}\left( (2^t R^*) \bmod 2^{1024} \right)
$$
This demonstrates that the scheme is **malleable**. An attacker who can manipulate the ciphertext can force the server to derive a predictable, related key $K_t$ instead of $K$. While the direct decryption above already breaks secrecy, the malleability shown by the hint reveals that even if the server were somehow restricted from computing $K$ directly (which it isn't), it would still be vulnerable to related-key attacks. Modifying $C$ predictably alters $K$, breaking the independence of session keys and potentially allowing an attacker to authenticate as the server or decrypt subsequent messages if the AE scheme is used in a specific construction.

## Practicality and Efficiency
- **Practicality**: The attack requires exactly zero interaction beyond intercepting or receiving a single target ciphertext $C^*$. It works deterministically for **any session** with a 100% success rate. It completely bypasses the developer's intended defenses (randomness, hash functions, large modulus) because they operate on a value that is mathematically trivial to invert for the key owner.
- **Efficiency**: RSA decryption using the private exponent $d$ requires modular exponentiation, which has a time complexity of $O(\log^3 N)$. For a 3072-bit modulus, this operation takes microseconds on standard modern hardware. The attack is computationally negligible, making it perfectly practical and scalable to millions of sessions instantly.

## Conclusion
The scheme fails the most basic requirement of a key transport protocol: it provides no secrecy against the server itself. Textbook RSA should never be used for key encapsulation without randomized padding (such as OAEP) or in contexts where the server must be cryptographically bound to the client's actual contribution. The developer's claim is disproven by this trivial, highly efficient, and universal attack.