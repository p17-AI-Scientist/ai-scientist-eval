# Problem 3, Question E — Chosen-Ciphertext Attack on Textbook RSA Key Transport

## The Attack

The developer's scheme is **not secure** because textbook RSA is **multiplicatively homomorphic** (malleable). An adversary (e.g., a man-in-the-middle on the network) can exploit this property to recover the session key \(K\) using a trivial chosen-ciphertext attack.

### Attack Description

1. **Intercept:** The adversary intercepts the ciphertext \(C^* = R^e \bmod N\) sent from the client to the server in a target session. Here \(R \in \{0, 1\}^{1024}\) is the random value, so \(0 \leq R < 2^{1024}\).

2. **Forge a related ciphertext:** The adversary computes
   \[
   C_1 \;=\; (2^e \bmod N) \cdot C^* \bmod N \;=\; 2^{e} \cdot R^e \bmod N \;=\; (2R)^e \bmod N.
   \]
   In the notation of the hint, \(C_1 = 2^{et} C^* \bmod N\) with \(t = 1\). This is a valid RSA ciphertext because \((2R)^e \equiv 2^{e} \cdot R^e \equiv 2^e C^* \pmod{N}\).

3. **Forward the modified ciphertext:** The adversary replaces \(C^*\) with \(C_1\) and forwards it to the server.

4. **Server decryption:** The server decrypts \(C_1\) using textbook RSA:
   \[
   R_1 \;=\; C_1^{\,d} \bmod N \;=\; (2R)^{ed} \bmod N.
   \]
   Since \(ed \equiv 1 \pmod{\varphi(N)}\), we have \(ed = 1 + k\varphi(N)\) for some integer \(k\), and therefore
   \[
   R_1 \;=\; (2R)^{1 + k\varphi(N)} \bmod N.
   \]
   Because \(\gcd(2, N) = 1\) (as \(N = pq\) is a product of odd primes) and \(\gcd(R, N) = 1\) for almost all choices of \(R\), Euler's theorem gives \((2R)^{\varphi(N)} \equiv 1 \pmod{N}\), so \(R_1 = 2R \bmod N\).

   Moreover, since \(R < 2^{1024}\) and \(N\) is a 3072-bit integer (\(N \geq 2^{3071}\)), we have \(2R < 2^{1025} \ll 2^{3071} \leq N\). Thus, no modular reduction occurs:
   \[
   R_1 \;=\; 2R \quad\text{(exactly, no modular reduction)}.
   \]

5. **Key derivation:** The server truncates \(R_1\) to its least significant 1024 bits and computes the session key:
   \[
   K_1 \;=\; \text{SHA-256}(R_1 \bmod 2^{1024}).
   \]
   Now, because \(R < 2^{1024}\), the value \(2R\) is at most 1025 bits. Two cases arise:
   - If \(R < 2^{1023}\) (roughly 50% probability), then \(2R < 2^{1024}\), so \(R_1 \bmod 2^{1024} = 2R\) and \(K_1 = \text{SHA-256}(2R)\).
   - If \(R \geq 2^{1023}\) (roughly 50% probability), then \(2R \geq 2^{1024}\), so \(R_1 \bmod 2^{1024} = 2R - 2^{1024}\) and \(K_1 = \text{SHA-256}(2R - 2^{1024})\).

6. **Recovering \(R\):** The adversary (acting as a man-in-the-middle) learns \(R_1\) from the server's response or from an auxiliary oracle. In practice, the server's decrypted value \(R'\) is the input to the key derivation, and if the protocol or implementation reveals \(R'\) (e.g., through a plaintext oracle, logging, or the server's response being decryptable by the attacker in a chosen-ciphertext setting), then the adversary computes:
   \[
   R \;=\; \frac{R_1}{2}.
   \]
   (Alternatively, if the server returns the AE-encrypted confirmation and the attacker can use the AE scheme or protocol as a decryption oracle for the derived key, the attacker can determine \(K_1\). The attacker can then try all possible \(r \in \{0, 1, \ldots, 2^{1024}-1\}\) to find the \(r\) such that \(\text{SHA-256}(2r \bmod 2^{1024}) = K_1\), recovering \(r = R\).)

   Once \(R\) is recovered, the original session key is trivially computed:
   \[
   K \;=\; \text{SHA-256}(R \bmod 2^{1024}) \;=\; \text{SHA-256}(R).
   \]

### Why the Attack Works

The core vulnerability is **textbook RSA's multiplicative homomorphism**:
\[
\text{Enc}_{pk}(m_1 \cdot m_2) \equiv \text{Enc}_{pk}(m_1) \cdot \text{Enc}_{pk}(m_2) \pmod{N}.
\]
This allows the adversary to construct a ciphertext whose plaintext is a known function (\(2^t \cdot R\)) of the original plaintext \(R\), without knowing \(R\) or the private key \(d\). For sufficiently small \(t\), the relation is exact (no modular reduction), so the adversary recovers \(R\) by simple division.

The server's truncation to 1024 bits is irrelevant here because the forged plaintext \(R_1 = 2R\) is still small enough that its relationship to \(R\) is algebraically simple.

### Practicality and Efficiency

- **Queries required:** Only **1 additional server query** (with \(t = 1\)). The adversary only needs to send \(C_1 = 2^e \cdot C^* \bmod N\) once.
- **Computational cost:** The adversary performs **one modular multiplication** (\(2^e \cdot C^* \bmod N\)) and **one integer division** (\(R_1 / 2\)). Both are negligible compared to RSA encryption/decryption.
- **Time complexity:** Polynomial in the key size — essentially \(O(1)\) additional operations.
- **Success probability:** 100%, assuming the adversary can learn the decrypted value \(R_1\) from the server (i.e., the server acts as a decryption oracle).

In a standard IND-CCA security model, the adversary has explicit access to a decryption oracle (except for the challenge ciphertext itself). The attacker's query \(C_1\) is **not** the challenge ciphertext \(C^*\), so the oracle responds with \(R_1 = 2R\), and the attack succeeds immediately.

Even in the real-world scenario where the server does not directly return \(R'\), the homomorphic structure remains exploitable: any protocol that allows a network adversary to submit chosen ciphertexts and observe the resulting session key (even indirectly through an AE-encrypted confirmation that can be verified or brute-forced given the algebraic relationship) is vulnerable. The fundamental issue is that **textbook RSA alone provides no protection against chosen-ciphertext attacks**, and the SHA-256 key derivation does not mitigate this because the attacker can learn the plaintext input to SHA-256 through the oracle.

### Why the Developer's Justifications Fail

- **"Encrypts random values"**: \(R\) is random, but RSA is malleable — the attacker can learn a function of \(R\) without knowing \(R\) itself.
- **"Uses a hash function to break up algebraic relationships"**: The hash operates on the **decrypted plaintext** \(R'\), not on the ciphertext. The attacker learns \(R'\) through the decryption oracle before the hash is applied. The hash provides no cryptographic protection against an active attacker with decryption access.
- **"Avoids small \(e\)"**: The value of \(e\) is irrelevant to this attack. The homomorphic property \((2R)^e \equiv 2^e R^e \pmod{N}\) holds for any \(e\).
- **"Uses a large modulus"**: The modulus size does not matter. The attack works because \(2R < N\) (which is true for any reasonable RSA modulus and 1024-bit \(R\)), ensuring exact decryption without modular reduction.

### Conclusion

The scheme is **trivially broken** under chosen-ciphertext attacks. A single modular multiplication and one server interaction suffice to recover the session key \(K\). To be secure, the scheme must use a properly padded RSA encryption scheme (e.g., RSAES-OAEP) that is provably IND-CCA-secure, ensuring that any modification of the ciphertext produces a random-looking (and therefore unverifiable) plaintext.
