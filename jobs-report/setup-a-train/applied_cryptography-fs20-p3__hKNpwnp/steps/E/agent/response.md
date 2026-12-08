

## Problem 3, Question E

The developer's claim that the scheme is secure is false. The use of textbook RSA, which is multiplicatively malleable, combined with a deterministic truncation of the decrypted value, allows an attacker to completely bypass the secrecy of the session key $K$. 

### 1. The Attack Description

The attacker can recover the session key $K$ by exploiting the homomorphic property of textbook RSA. The attack proceeds as follows:

1.  **Interception:** The attacker observes the client's transmission of the ciphertext $C^* = R^e \bmod N$.
2.  **Ciphertext Modification:** The attacker computes a modified ciphertext $C_{att}$ by multiplying $C^*$ by $(2^{2048})^e \bmod N$:
    $$ C_{att} \equiv (2^{2048})^e \cdot C^* \equiv 2^{2048e} \cdot R^e \equiv (R \cdot 2^{2048})^e \pmod N $$
    The attacker sends $C_{att}$ to the server instead of $C^*$.
3.  **Server Decryption:** The server decrypts $C_{att}$ using textbook RSA to recover:
    $$ R' = (C_{att})^d \equiv R \cdot 2^{2048} \pmod N $$
4.  **Key Derivation and Recovery:** The server truncates $R'$ to its least significant 1024 bits, computes $K = \text{SHA-256}(R' \bmod 2^{1024})$, and sends back an authenticated response. Because the attacker knows the structure of $R'$, they can deterministically predict the exact value of $K$ without needing to decrypt $C_{att}$ directly.

### 2. Mathematical Analysis of the Attack

We analyze the value of $R' \bmod 2^{1024}$ to determine the possible values of $K$.
*   The message $R$ is a 1024-bit integer, so $0 \le R < 2^{1024}$.
*   The modulus $N$ is a 3072-bit integer, so $2^{3071} \le N < 2^{3072}$.

When the server computes $R' = (R \cdot 2^{2048}) \bmod N$, the value $R \cdot 2^{2048}$ is strictly bounded by:
$$ 0 \le R \cdot 2^{2048} < 2^{1024} \cdot 2^{2048} = 2^{3072} $$
Since $N \ge 2^{3071}$, it follows that $2N > 2^{3072}$. Therefore, $R \cdot 2^{2048}$ can never exceed $2N$. This means that when taking the modulo $N$, the result $R'$ can only fall into one of two cases:
1.  **Case 1:** $R \cdot 2^{2048} < N$. In this case, no wrap-around occurs, and $R' = R \cdot 2^{2048}$.
2.  **Case 2:** $N \le R \cdot 2^{2048} < 2N$. In this case, $R' = R \cdot 2^{2048} - N$.

In both cases, we can determine $R'$ modulo $2^{1024}$:
*   In **Case 1**, $R' = R \cdot 2^{2048}$. Since $2048 \ge 1024$, $2^{2048}$ is a multiple of $2^{1024}$, so $R' \equiv 0 \pmod{2^{1024}}$.
*   In **Case 2**, $R' = R \cdot 2^{2048} - N$. Again, $R \cdot 2^{2048} \equiv 0 \pmod{2^{1024}}$, so $R' \equiv -N \pmod{2^{1024}}$.

Consequently, the truncated value $R' \bmod 2^{1024}$ can only ever be one of two known constants: $0$ or $(-N) \bmod 2^{1024}$.

### 3. Key Recovery and Verification

The attacker computes the two candidate session keys:
$$ K_0 = \text{SHA-256}(0) \quad \text{and} \quad K_1 = \text{SHA-256}((-N) \bmod 2^{1024}) $$
When the server responds with an Authenticated Encryption (AE) ciphertext, the attacker simply attempts to decrypt it using $K_0$ and $K_1$. The correct key will successfully decrypt the message and verify the authentication tag, revealing the exact session key $K$ used for the protocol.

### 4. Practicality and Efficiency

*   **Practicality:** The attack is extremely practical. It requires only a single chosen-ciphertext manipulation. The attacker does not need to solve any hard mathematical problems; they only need to intercept the network traffic and perform a simple modular multiplication to forge the input to the server.
*   **Efficiency:** The computational cost is negligible.
    *   Generating $C_{att}$ requires one modular exponentiation and one modular multiplication in $\mathbb{Z}_N$.
    *   Computing the candidate keys requires at most two SHA-256 hash computations.
    *   Recovering $K$ requires at most two AE decryptions (or one, if the attacker can distinguish valid decryptions by structure alone).
    
All these operations take milliseconds on modern hardware. The scheme fails to provide confidentiality because the truncation step maps the entire large space of possible decrypted values into a tiny set of only two possible keys, completely neutralizing the entropy of the original random message $R$.