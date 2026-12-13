# Problem 3E — Chosen-Ciphertext Attack on the Proposed RSA Key-Transport Protocol

## 1. Overview of the Proposed Scheme

The protocol works as follows:

1. The client chooses a 1024-bit random value $R \xleftarrow{\$} \{0, 1\}^{1024}$.
2. The client computes the RSA ciphertext $C = R^e \bmod N$, where $N$ is a 3072-bit RSA modulus and $e = 2^{16} + 1 = 65537$.
3. The client sends $C$ to the server.
4. The server decrypts: $R' = C^d \bmod N$, truncates $R'$ to its least significant 1024 bits, and sets $K = \mathsf{SHA\text{-}256}(R'_{\text{trunc}})$.
5. The server sends back $\mathsf{AE}(K, \text{fixed\_msg})$ to confirm key establishment.
6. Both parties use $K$ for subsequent data exchanges.

The developer claims this is secure because $R$ is random, SHA-256 is collision-resistant, $e$ is large, and $N$ is large.

## 2. The Attack: Multiplicative Blinding to Force a Known Key

The scheme is **not** secure. We describe a practical chosen-ciphertext attack that allows an adversary on the network to recover the session key derived by the server.

### 2.1 The Homomorphic Vulnerability

Textbook RSA has a **multiplicative homomorphic property**:

$$
\mathsf{Enc}(pk, m_1) \cdot \mathsf{Enc}(pk, m_2) \bmod N \;=\; (m_1^e \cdot m_2^e) \bmod N \;=\; (m_1 \cdot m_2)^e \bmod N \;=\; \mathsf{Enc}(pk, m_1 \cdot m_2).
$$

In particular, for any integer $s$, multiplying a ciphertext by $s^e \bmod N$ multiplies the underlying plaintext by $s \bmod N$ after decryption.

### 2.2 Attack Procedure

Let $C^*$ denote the RSA ciphertext in a target session (i.e., $C^* = R^e \bmod N$ for the client's randomly chosen $R$). The attacker proceeds as follows:

1. **Intercept** $C^*$ from the network.

2. **Choose** $t = 1024$ (this is a "suitable" value, explained below).

3. **Compute** the blinding factor and forged ciphertext:
   $$
   s \;=\; 2^{e \cdot 1024} \bmod N, \qquad C' \;=\; s \cdot C^* \bmod N.
   $$
   Since both $s$ and $C^*$ are 3072-bit integers, computing $C'$ requires only **one** modular multiplication. The result $C'$ is a valid-looking 3072-bit ciphertext.

4. **Replace** $C^*$ with $C'$ and forward it to the server (man-in-the-middle), or simply send $C'$ to the server independently.

5. **The server processes $C'$:**
   $$
   \begin{aligned}
   R' &\leftarrow (C')^d \bmod N \\
   &= \bigl((2^{e \cdot 1024} \bmod N) \cdot (R^e \bmod N)\bigr)^d \bmod N \\
   &= (2^{e \cdot 1024} \cdot R^e)^d \bmod N \\
   &= 2^{e \cdot 1024 \cdot d} \cdot (R^e)^d \bmod N.
   \end{aligned}
   $$
   Since $e \cdot d \equiv 1 \pmod{\phi(N)}$, we have $e \cdot d = 1 + k \cdot \phi(N)$ for some integer $k$. By Euler's theorem, since $\gcd(2, N) = 1$ (as $N = pq$ for odd primes), $2^{\phi(N)} \equiv 1 \pmod{N}$, and therefore:
   $$
   2^{e \cdot 1024 \cdot d} \equiv 2^{(1 + k \cdot \phi(N)) \cdot 1024} \equiv 2^{1024} \cdot (2^{\phi(N)})^{1024 \cdot k} \equiv 2^{1024} \pmod{N}.
   $$
   Thus:
   $$
   R' \equiv 2^{1024} \cdot R \pmod{N}.
   $$
   Since $R < 2^{1024}$ (it is a 1024-bit integer), we have $2^{1024} \cdot R < 2^{1024} \cdot 2^{1024} = 2^{2048}$. Because $N$ is a 3072-bit integer, $N > 2^{3071}$. Hence $2^{1024} \cdot R < 2^{2048} < N$, and the modular reduction is vacuous:
   $$
   R' = 2^{1024} \cdot R.
   $$

6. **The server truncates $R'$ to its least significant 1024 bits:**
   $$
   R'_{\text{trunc}} \;=\; R' \bmod 2^{1024} \;=\; (2^{1024} \cdot R) \bmod 2^{1024}.
   $$
   Since $2^{1024} \cdot R$ is divisible by $2^{1024}$ (it is $R$ multiplied by a power of two with exponent $\geq 1024$), we have:
   $$
   R'_{\text{trunc}} \;=\; 0.
   $$

7. **The server computes the session key:**
   $$
   K_{\text{server}} \;=\; \mathsf{SHA\text{-}256}(R'_{\text{trunc}}) \;=\; \mathsf{SHA\text{-}256}(0).
   $$
   $\mathsf{SHA\text{-}256}(0)$ is a publicly known constant (it equals `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). The attacker knows this value with zero computation.

8. **The server sends** $\mathsf{AE}(K_{\text{server}}, \text{fixed\_msg})$ back to the client. If the attacker is in a man-in-the-middle position, the attacker intercepts this message and **decrypts it** using the known key $K_{\text{server}} = \mathsf{SHA\text{-}256}(0)$.

9. **For all subsequent exchanges** protected by the session key, the server uses $K_{\text{server}} = \mathsf{SHA\text{-}256}(0)$. The attacker can **decrypt any server→client AE-encrypted traffic** and **forge authenticated messages** sent to the server using this key.

### 2.3 Why the Client's Key Is Different

The client, having chosen $R$ independently, computes $K_{\text{client}} = \mathsf{SHA\text{-}256}(R)$, which is a completely different (and unknown-to-the-attacker) key. The client and server will have a key mismatch after the attacker's intervention. However, the attacker has still **compromised the session** by:

- Learning $K_{\text{server}}$, which is the key the server actually uses.
- Decrypting all server→client AE-encrypted data.
- Sending authenticated messages to the server impersonating the client.
- Potentially performing a man-in-the-middle attack by intercepting and relaying messages (crafting valid AE encryptions to the client using a key the attacker does not know, and invalid ones the client would detect, or manipulating the protocol flow).

In any case, the server's communications are fully compromised, and the attacker has successfully **recovered the session key as used by the server** for any session.

## 3. Analysis of Efficiency

The attack is **extremely efficient**:

| Operation | Complexity |
|-----------|------------|
| Compute $s = 2^{e \cdot 1024} \bmod N$ | $O(\log(e \cdot 1024))$ modular multiplications (binary exponentiation on a 3072-bit modulus) |
| Compute $C' = s \cdot C^* \bmod N$ | **1** modular multiplication of two 3072-bit integers |
| Total computational cost | **Negligible** — a few microseconds on modern hardware |

The attack requires:
- **One** intercepted ciphertext $C^*$.
- **One** forged ciphertext $C'$ sent to the server.
- **No** factorization of $N$.
- **No** knowledge of $e \cdot d$ or any secret parameters.
- **No** reliance on implementation weaknesses.

## 4. Why the Developer's Reasoning Is Flawed

The developer claims security rests on four pillars:

1. **"It encrypts random values."** While $R$ is random, the randomness is irrelevant because the attacker does not need to invert SHA-256 or guess $R$. The attacker exploits the algebraic structure of RSA to force the server to hash a **known value** (zero), bypassing the need to recover $R$ entirely.

2. **"Hashing with a collision-resistant hash function."** Collision resistance is irrelevant here. The attacker does not seek a collision. The attacker causes the server to hash the value $0$, for which the hash output is publicly computable. Preimage resistance is also irrelevant — the attacker never needs to invert SHA-256.

3. **"Avoids small $e$."** The value $e = 65537$ avoids small-exponent attacks (like Hastad's broadcast attack). But this attack works for **any** value of $e$, including large ones. The vulnerability is in the **multiplicative homomorphism** of RSA, not in the choice of $e$.

4. **"Uses a large modulus."** A 3072-bit modulus makes factoring and small-message attacks infeasible. But this attack does not factor $N$ and does not exploit small messages — it exploits the algebraic malleability of textbook RSA.

## 5. Correct Fix

The scheme can be made secure by:

- **Using a randomized padding scheme** such as RSA-OAEP for the RSA encryption of $R$. RSA-OAEP is provably IND-CCA secure, which prevents the attacker from computing a related ciphertext that decrypts to a known value.
- Alternatively, using a proper key encapsulation mechanism (KEM) like RSA-OAEP or a Diffie–Hellman-based key exchange instead of textbook RSA.
