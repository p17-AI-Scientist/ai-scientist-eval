# Problem 3E — Attack on the Proposed Textbook RSA Key Transport Scheme

## Scheme Recap

- Client selects $R \in_R \{0, 1\}^{1024}$, computes $C = R^e \bmod N$ (textbook RSA, $N$ is 3072-bit, $e = 2^{16} + 1$).
- Server decrypts: $R' = C^d \bmod N$ (textbook RSA).
- Server truncates $R'$ to its least significant 1024 bits: $R'_{\text{trunc}} = R' \bmod 2^{1024}$.
- Server computes $K = \text{SHA-256}(R'_{\text{trunc}})$ and AE-encrypts a fixed message $M$.
- Both client and server then use $K$ for subsequent AE-protected exchanges.

The developer claims the scheme is secure because $R$ is random, a collision-resistant hash is used, $e$ is not small, and the modulus is large. **All of these defenses are ineffective** against a chosen-ciphertext attack (CCA) exploiting the malleability of textbook RSA.

---

## The Attack

### Overview

Textbook RSA is **multiplicatively homomorphic**: for any integers $x$ and $y$ coprime to $N$,

$$
\mathsf{Dec}(d, x^e \cdot y^e \bmod N) = x \cdot y \bmod N.
$$

Combined with the fact that the server **does not authenticate the sender** of the RSA ciphertext, an adversary who can intercept and modify the network traffic can cause the server to decrypt a ciphertext of their choosing, derive a session key the adversary knows, and compromise the confidentiality of all subsequent server-to-client AE-protected traffic.

### Step-by-Step Attack

**Setup.** The adversary is a man-in-the-middle who intercepts all traffic between the client and the server. The adversary observes the client sending the RSA ciphertext $C^* = R^e \bmod N$ (where $R$ was chosen uniformly at random by the legitimate client).

**Step 1: Demonstrate the homomorphic property with a known key.**

The adversary selects a suitable value $t = 1024$ and computes:

$$
C_{1024} = (2^{1024})^e \cdot C^* \bmod N = 2^{e \cdot 1024} \cdot C^* \bmod N.
$$

The adversary sends $C_{1024}$ to the server (possibly replacing $C^*$ or in addition to it).

The server decrypts:

$$
R_{1024} = C_{1024}^d \bmod N = \big((2^{1024})^e \cdot R^e\big)^d \bmod N = (2^{1024} \cdot R)^d \bmod N \quad\text{(wait, let me recompute)}
$$

Correctly:

$$
C_{1024} = 2^{e \cdot 1024} \cdot C^* \equiv (2^{1024})^e \cdot R^e \equiv (2^{1024} \cdot R)^e \pmod{N}.
$$

Therefore:

$$
R_{1024} = C_{1024}^d \bmod N = 2^{1024} \cdot R \bmod N.
$$

Since $R < 2^{1024}$ and $N \geq 2^{3071}$ (3072-bit modulus), we have $2^{1024} \cdot R < 2^{2048} < N$. Thus:

$$
R_{1024} = 2^{1024} \cdot R \quad (\text{no modular reduction by } N \text{ is needed}).
$$

The server truncates to its least significant 1024 bits:

$$
R_{1024,\text{trunc}} = R_{1024} \bmod 2^{1024} = (2^{1024} \cdot R) \bmod 2^{1024} = 0.
$$

The server derives the session key:

$$
K_{1024} = \text{SHA-256}(0).
$$

This is a **publicly computable constant** — the adversary computes it with zero effort. The server then AE-encrypts the fixed message $M$ under $K_{1024}$ and sends $E_{1024} = \text{AE}_{K_{1024}}(M)$ to the client. The adversary intercepts this ciphertext and decrypts it using $K_{1024} = \text{SHA-256}(0)$, learning $M$.

**Step 2: Establish a known session key for a full session.**

The adversary chooses any value $R_a \in \{0, 1\}^{1024}$ (uniformly at random or arbitrarily) and computes:

$$
C_a = R_a^e \bmod N.
$$

The adversary sends $C_a$ to the server, masquerading as the client's RSA ciphertext. (The server performs no authentication of the sender — it decrypts any RSA ciphertext it receives.)

The server decrypts: $R_a' = C_a^d \bmod N = R_a$ (since $R_a < 2^{1024} < N$).

The server truncates: $R_{a,\text{trunc}} = R_a \bmod 2^{1024} = R_a$.

The server computes: $K_a = \text{SHA-256}(R_a)$.

The adversary knows $R_a$ and therefore knows $K_a = \text{SHA-256}(R_a)$.

The server AE-encrypts $M$ under $K_a$ and sends $E_a = \text{AE}_{K_a}(M)$ to the client. The adversary intercepts $E_a$ and decrypts it using the known $K_a$, learning $M$.

**Step 3: Compromise subsequent AE-protected exchanges.**

The server will now use $K_a$ for all subsequent AE-protected data exchanges (since it believes it established the key $K_a$ with the client). The adversary knows $K_a$ and can:

- **Decrypt** all server-to-client AE-encrypted traffic, reading every message the server sends.
- **Forge** valid AE ciphertexts encrypted under $K_a$ and send them to the client, impersonating the server with full integrity protection (since AE provides authenticity under the key $K_a$).
- **Modify** messages in transit (decrypt, alter, re-encrypt under $K_a$).

The legitimate client, however, uses $K = \text{SHA-256}(R)$ for AE encryption/decryption. The client will detect the session failure when the server's confirmation message decrypts to the wrong key (the AE decryption under $K$ will fail). But by this point, the attacker has already established a session with the server using a known key and can read all of the server's output.

### Why the Truncation Does Not Prevent the Attack

The developer might argue that truncating $R'$ to 1024 bits "hides" information. But truncation is a **lossy, public operation** — it does not add secrecy. An adversary who can choose the plaintext (as shown above by sending $R_a^e$) is unaffected by truncation, because the adversary already knows the full $R_a$ before the truncation even occurs. The truncation only matters for an adversary who observes a ciphertext and tries to recover $R$ — but the homomorphic property lets the adversary bypass this entirely by choosing the plaintext directly.

---

## Why the Developer's Defenses Fail

| Developer's Defense | Why It Fails |
|---|---|
| "Encrypted random values" | Textbook RSA is deterministic and malleable. The adversary can create valid RSA ciphertexts for arbitrary plaintexts without knowing any random values. |
| "Hash function for key derivation" | The hash is applied to a value the adversary can choose (or whose structure the adversary controls). Hashing does not prevent the adversary from establishing a session key they know. |
| "Avoids small $e$" | The value $e = 2^{16} + 1$ is standard for RSA, and small-exponent attacks (Hastad's, low-message) are irrelevant here because $R$ is 1024 bits and $N$ is 3072 bits. But these are not the attacks that break the scheme — the homomorphic CCA attack works regardless of the value of $e$. |
| "Large modulus" | A 3072-bit modulus prevents factoring $N$, but the attack does not require factoring. The attack exploits the protocol's lack of authentication and the algebraic structure of textbook RSA. |

---

## Practicality Analysis

**Adversary's required capabilities:**
- The ability to intercept and modify RSA ciphertexts in transit (standard man-in-the-middle capability).
- Ability to send an RSA ciphertext to the server.
- Ability to intercept the server's AE-encrypted response.

**Computational cost (per session):**
- One modular exponentiation: compute $R_a^e \bmod N$ (for the attacker-chosen $R_a$). With $e = 2^{16} + 1$ (65537), this requires $\approx 16$ modular squarings and a handful of modular multiplications on a 3072-bit modulus. Feasible in microseconds on modern hardware.
- One SHA-256 hash: compute $\text{SHA-256}(R_a)$. Negligible cost.
- For the $t = 1024$ verification step: one modular exponentiation to compute $2^{e \cdot 1024} \bmod N$ (or equivalently $(2^{1024})^e \bmod N$), and one multiplication modulo $N$. Also negligible.

**Number of queries to the server:** One (or two, if using the $t = 1024$ trick for verification). Constant — no iterative search or trial-and-error needed.

**Success probability:** 1 (deterministic attack, succeeds with certainty).

**Time to execute:** Well under one millisecond on commodity hardware.

---

## Formal CCA Perspective

From the perspective of cryptographic security notions, this scheme is **completely broken under IND-CCA**. The server acts as an **unauthenticated decryption oracle**: any party who can reach the server over the network can submit a ciphertext and have it decrypted (the server derives and uses the key for AE encryption, which the attacker can observe).

The scheme is essentially a **plaintext oracle** with a 256-bit output (the key used for AE encryption). Combined with the malleability of textbook RSA, this makes the scheme no more secure than sending $K$ in the clear.

### The Correct Fix

To make this protocol secure, the developer should use **RSA-OAEP** (Optimal Asymmetric Encryption Padding) instead of textbook RSA:

1. **OAEP provides IND-CCA security.** It introduces randomness into the encryption process (making encryption non-deterministic) and prevents the malleability that enables CCA attacks.
2. **OAEP binds the ciphertext to the public key**, preventing an attacker from creating valid ciphertexts for arbitrary plaintexts without the public key operations.
3. **The random padding** means the attacker cannot choose the plaintext $R$ — only the legitimate client (who generated $R$) can create a valid ciphertext.

With OAEP, the homomorphic property no longer applies, and an attacker who intercepts $C^*$ cannot create a related ciphertext whose decryption reveals useful information.
