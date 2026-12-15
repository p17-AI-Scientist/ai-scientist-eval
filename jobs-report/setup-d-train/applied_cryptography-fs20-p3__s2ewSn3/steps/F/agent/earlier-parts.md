# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 6

## Question E (10 points)

A developer proposes to use the textbook RSA-based encryption scheme in a protocol to transport a 256-bit session key $K$ from a client to a remote server over a network. The developer knows he should avoid small $e$ and also use a hash function to break up algebraic relationships. So he proceeds as follows. The client selects $R$ uniformly at random from $\{0, 1\}^{1024}$, interprets $R$ as a 1024-bit integer, and then computes an RSA ciphertext $C$ via $C = R^e \bmod N$. Here $N$ is a 3072-bit RSA modulus and $e = 2^{16} + 1$. Ciphertext $C$ is then sent to the server over the network. The server uses textbook RSA decryption on $C$ to recover an integer $R'$, truncates $R'$ to its least significant 1024 bits, and sets the key $K$ to the 256-bit value SHA-256($R'$). The server then uses $K$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message that is sent back to the client; this message is intended to confirm that the server has successfully obtained the session key. The key $K$ is also used to protect subsequent exchanges of data between the client and server.

The developer claims that his scheme is secure because it encrypts random values, hashes them to make the session keys using a collision-resistant hash function, avoids small $e$, and uses a large modulus.

Disprove this claim by describing a practical attack that recovers $K$ for any session. Your answer should include a discussion of the practicality and an analysis of the efficiency of your attack. (Hint: let $C^*$ denote the RSA ciphertext in a target session and consider the server's behaviour when receiving ciphertexts of the form $2^{et}C^* \bmod N$ for suitable values of $t$.)

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 6

# Solution to Question E: RSA Session Key Transport Attack

## 1. The Attack

The scheme is broken by exploiting two properties:

- **The multiplicative homomorphism of textbook RSA**: For any integer $\alpha$, RSA satisfies $\text{RSA}(\alpha \bmod N) = \alpha^e \bmod N$, and thus if we multiply a ciphertext $C^*$ by $\alpha^e \bmod N$, the decrypted result is $\alpha \cdot R \bmod N$.
- **The gap between the message size and the modulus size, combined with the truncation step**: Since $R < 2^{1024}$ and $N$ is a 3072-bit number, the attacker can choose a multiplier that pushes the decrypted value past the 1024-bit truncation boundary in a deterministic way.

### Detailed Steps

**Step 1 — Intercept the target ciphertext.**
The attacker observes $C^* = R^e \bmod N$ transmitted from the client, where $R \in [0, 2^{1024})$ is a 1024-bit random integer and $N$ is a 3072-bit RSA modulus.

**Step 2 — Compute a manipulated ciphertext.**
The attacker chooses $t = 1024$ and sets $\alpha = 2^t = 2^{1024}$. The attacker computes

$$C' = \alpha^e \cdot C^* \bmod N = 2^{1024e} \cdot C^* \bmod N.$$

Since $\alpha = 2^{1024}$ is a publicly known power of 2, computing $\alpha^e \bmod N$ requires only $O(\log e)$ modular multiplications with a 3072-bit modulus — trivial on any modern computer.

**Step 3 — Send $C'$ to the server.**
The attacker sends $C'$ to the server in place of (or in addition to) the original ciphertext.

**Step 4 — Server decrypts.**
The server performs textbook RSA decryption:

$$R' = (C')^{d} \bmod N.$$

By the multiplicative property of RSA:

$$R' = (\alpha^e \cdot C^*)^d \bmod N = \alpha \cdot (C^*)^d \bmod N = \alpha \cdot R \bmod N = 2^{1024} \cdot R \bmod N.$$

**Step 5 — No modular reduction occurs.**
Since $R < 2^{1024}$, we have:

$$2^{1024} \cdot R < 2^{1024} \cdot 2^{1024} = 2^{2048}.$$

Since $N$ is a 3072-bit number, $N > 2^{3071}$. Therefore:

$$2^{2048} < 2^{3071} < N,$$

which means $2^{1024} \cdot R < N$ unconditionally. Hence:

$$R' = 2^{1024} \cdot R \pmod N \implies R' = 2^{1024} \cdot R \quad \text{(exact equality, no modular reduction)}.$$

**Step 6 — Server truncates to 1024 bits.**
The server truncates $R'$ to its least significant 1024 bits:

$$R'' = R' \bmod 2^{1024} = (2^{1024} \cdot R) \bmod 2^{1024} = 0.$$

This is because $2^{1024} \cdot R$ is an integer multiple of $2^{1024}$, so its remainder modulo $2^{1024}$ is exactly 0.

**Step 7 — Server computes the session key.**
The server computes:

$$K = \text{SHA-256}(R'') = \text{SHA-256}(0).$$

The input "0" to SHA-256 is the 1024-bit integer 0, which is 128 zero bytes. The hash value is therefore a **known constant**:

$$K = \text{SHA-256}(\underbrace{00\ldots0}_{128\text{ bytes}}) = \mathtt{38723a2e5e8a17aa7950dc008209944e898f69a7bd10a23c839d341e935fd5ca}.$$

**Step 8 — Attacker recovers $K$.**
The attacker already knows $K = \text{SHA-256}(0)$ because it is a publicly computable constant. The attacker can:

- Decrypt the AE-encrypted confirmation message sent back by the server.
- Compute $K$ for any subsequent data exchanges.
- Fully compromise the session.

## 2. Efficiency Analysis

### Attacker's computational cost
- Computing $\alpha^e \bmod N = 2^{1024e} \bmod N$: This requires modular exponentiation with exponent $e = 2^{16} + 1 = 65537$. Using the square-and-multiply method, this takes $O(\log e) = 16$ squarings plus the number of 1-bits in $e$ (which is 2) multiplications, i.e., approximately **18 modular multiplications** of 3072-bit numbers.
- Multiplying $\alpha^e \cdot C^* \bmod N$: **One** additional modular multiplication.
- Total: ~19 modular multiplications of 3072-bit numbers, each costing $O(3072^2) \approx 10^7$ bit operations. The total is on the order of $10^8$ bit operations, which takes **microseconds** on a modern CPU.

### Communication cost
- The attacker needs to send one additional ciphertext $C'$ to the server: **one extra round-trip**.

### Server's cost
- The server performs one RSA decryption on a 3072-bit ciphertext: standard textbook RSA decryption, which takes $O(\log d)$ modular exponentiations. This is the normal cost for any session and is not amplified by the attack.

## 3. Practicality

The attack is **highly practical**:

1. **The attacker only needs to observe the public parameters** $(N, e)$ and intercept the ciphertext $C^*$. No knowledge of the private key is required.
2. **The computation is trivial** — 19 modular multiplications on 3072-bit numbers completes in microseconds.
3. **The attack succeeds with probability 1** (100% reliable). Unlike probabilistic attacks, there is no chance of failure because $R < 2^{1024}$ guarantees $2^{1024} \cdot R < N$ unconditionally.
4. **A single interaction with the server suffices** — the attacker sends $C'$ once, and the server immediately derives the compromised key.
5. **The attack applies to any session** — given any target ciphertext $C^*$, the same procedure recovers the (modified-session) key deterministically.

## 4. Why the Developer's Security Arguments Fail

The developer claims security based on four points, each of which fails to address the attack:

1. **"Encrypts random values"**: True that $R$ is random, but the attacker manipulates $R$ via the multiplicative property to produce a deterministic value (0) after truncation. The randomness of $R$ is irrelevant because the attacker never needs to invert RSA on the original $R$.

2. **"Collision-resistant hash function"**: SHA-256 is indeed collision-resistant, but the attack does not rely on finding collisions or inverting the hash. The attacker forces the hash input to be a **known constant** ($0$). Collision resistance is orthogonal to the problem — the attacker never needs to distinguish between inputs that hash to the same value.

3. **"Avoids small $e$"**: The exponent $e = 65537$ is standard and adequate for conventional RSA security. However, this attack does **not** exploit small $e$ at all. The multiplicative homomorphism holds for any public exponent. The attack would work identically with $e = 3$, $e = 65537$, or any other exponent.

4. **"Uses a large modulus"**: The 3072-bit modulus provides conventional RSA security against factoring. But the attack exploits the **disproportion between the message size (1024 bits) and the modulus size (3072 bits)**, combined with the truncation step. The large modulus ensures that textbook RSA decryption of the manipulated ciphertext involves no modular reduction, which is precisely what allows the truncation to deterministically zero out the result. If the message $R$ were padded to fill the full modulus (e.g., via OAEP), this attack would not apply.

## 5. Summary

The fundamental flaw is that textbook RSA's multiplicative homomorphism allows an attacker to scale the plaintext by any factor $\alpha$ without knowing the original plaintext. Combined with the truncation to 1024 bits (far less than the 3072-bit modulus), the attacker can choose $\alpha = 2^{1024}$ so that $2^{1024} \cdot R < N$ (no modular wrap-around) while $2^{1024} \cdot R \equiv 0 \pmod{2^{1024}}$ (deterministic truncation output). The hash function cannot rescue the scheme, because it hashes a known value. A proper randomized padding scheme such as RSAES-OAEP would prevent the attacker from constructing valid ciphertexts with predictable decrypted values, and would not truncate the decrypted message, thereby eliminating this vulnerability.
