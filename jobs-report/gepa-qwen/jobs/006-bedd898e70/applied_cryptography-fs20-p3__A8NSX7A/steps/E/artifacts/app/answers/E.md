# Question E: Malleability Attack on the RSA Key Transport Protocol

## 1. Attack Overview

The scheme is fundamentally broken due to the **multiplicative malleability** of textbook RSA. An adversary who intercepts the RSA ciphertext $C^* = R^e \bmod N$ can construct a modified ciphertext $C'$ such that the server derives a session key that is entirely **known to the adversary**. This completely compromises the confidentiality of all subsequent communications.

## 2. The Attack

### 2.1 Setup

Let the target session's ciphertext be $C^*$, where:
$$C^* = R^e \bmod N$$
and $R \in \{0, 1\}^{1024}$ is the 1024-bit random value selected by the client.

### 2.2 Step 1: Construct a Malleated Ciphertext

The adversary computes:
$$C' = (2^{e \cdot 1024} \cdot C^*) \bmod N$$

Equivalently, since $2^{e \cdot 1024} = (2^{1024})^e$:
$$C' = ((2^{1024})^e \cdot C^*) \bmod N$$

This requires exactly **one** modular multiplication modulo $N$, which is negligible in cost.

### 2.3 Step 2: Server Decryption

The server decrypts $C'$ using textbook RSA:
$$R' = (C')^d \bmod N$$

By the multiplicative property of RSA:
$$R' \equiv \left((2^{1024})^e \cdot C^*\right)^d \equiv (2^{1024})^{ed} \cdot (C^*)^d \pmod{N}$$

Since $(C^*)^d \equiv R \pmod{N}$ and $2^{ed} \equiv 2 \pmod{N}$ (because $ed \equiv 1 \pmod{\phi(N)}$ and $\gcd(2, N) = 1$, so $2^{ed} = 2^{1+k\phi(N)} \equiv 2 \cdot (2^{\phi(N)})^k \equiv 2 \cdot 1^k \equiv 2 \pmod{N}$ by Euler's theorem), we obtain:
$$R' \equiv 2^{1024} \cdot R \pmod{N}$$

### 2.4 Step 3: No Modular Reduction Occurs

Since $R$ is a 1024-bit integer, we have $R < 2^{1024}$. Therefore:
$$2^{1024} \cdot R < 2^{1024} \cdot 2^{1024} = 2^{2048}$$

The RSA modulus $N$ is 3072 bits, so $N \geq 2^{3071}$. Since $2^{2048} \ll N$:
$$2^{1024} \cdot R < N$$

Hence the modular reduction by $N$ has **no effect**:
$$R' = 2^{1024} \cdot R \quad\text{(exact integer equality)}$$

### 2.5 Step 4: LSB 1024-Bit Truncation Yields Zero

The server truncates $R'$ to its least significant 1024 bits:
$$R'_{\text{trunc}} = R' \bmod 2^{1024} = (2^{1024} \cdot R) \bmod 2^{1024} = 0$$

Since $R' = 2^{1024} \cdot R$ is a multiple of $2^{1024}$, its least significant 1024 bits are all zero.

### 2.6 Step 5: Session Key Is a Known Constant

The server computes:
$$K = \text{SHA-256}(0^{1024})$$
where $0^{1024}$ denotes the 1024-bit value consisting of 128 zero bytes.

**This value is completely known and publicly computable** — no secret information is needed. The adversary can compute:
$$K = \text{SHA-256}(0\|0\|\dots\|0)\quad\text{(128 zero bytes)}$$

The server then sends back $E_K(M_{\text{confirm}})$ and uses $K$ for all subsequent data exchanges. Since the adversary knows $K$, it can:
- Decrypt the confirmation message (verifying the attack succeeded).
- Decrypt **all subsequent communications** between client and server.
- Forge messages and inject them into the session.

## 3. Why This Attacks "K for Any Session"

For **every** session, the adversary can intercept the original ciphertext $C^*$, apply the same malleation with $t = 1024$, and force the server to derive $K = \text{SHA-256}(0^{1024})$ — a fixed, publicly known value. The adversary "recovers" the session key that the server actually uses, breaking confidentiality for every session.

(Note: if the protocol sends the original $C^*$ to the server while the adversary's modified $C'$ is sent separately, the adversary can simply intercept and **replace** $C^*$ with $C'$ before it reaches the server, ensuring the server always uses the compromised key.)

## 4. Generalisation

The attack generalises to any $t$ such that $t \geq 1024$. For any such $t$:
- $R' = 2^t \cdot R \bmod N = 2^t \cdot R$ (no mod $N$ reduction since $2^t \cdot R < N$).
- $R'_{\text{trunc}} = (2^t \cdot R) \bmod 2^{1024} = 0$ (since $2^t \cdot R$ is a multiple of $2^{1024}$ for $t \geq 1024$).
- $K = \text{SHA-256}(0^{1024})$ regardless of the original $R$.

## 5. Practicality and Efficiency Analysis

### 5.1 Practicality

The attack is **trivially practical** for any adversary who can observe the network traffic:

1. **Interception**: The adversary passively observes $C^*$ on the wire — no active manipulation needed.
2. **Malleation**: One modular multiplication $2^{e \cdot 1024} \cdot C^* \bmod N$ — takes microseconds on any modern computer.
3. **Substitution**: The adversary replaces $C^*$ with $C'$ on the wire (or sends $C'$ directly if acting as a man-in-the-middle).
4. **No interaction needed**: The attack requires only one round-trip (the server's confirmation message), which the adversary can use to verify success.

### 5.2 Efficiency

| Operation | Cost |
|---|---|
| Compute $2^{e \cdot 1024} \bmod N$ | One modular exponentiation with known exponent, or precomputation |
| Modular multiplication $2^{e \cdot 1024} \cdot C^* \bmod N$ | ~3072-bit modular multiplication, $\approx O(1)$ |
| Total additional cost per session | **Constant time** — negligible |
| Round-trips required | **Zero** (the attacker can replace $C^*$ before the server even sees it) |
| Knowledge of $K$ | **Immediate** — $K = \text{SHA-256}(0^{1024})$ is a constant |

The attack requires no more than **one modular multiplication** per session and takes **effectively zero time**. The session key $K$ is known to the adversary instantly, without any computation.

### 5.3 Comparison to the Developer's Claims

| Developer's Claim | Why It Fails |
|---|---|
| "Encrypts random values" | Randomness of $R$ is irrelevant; malleability makes $R$ irrelevant |
| "Hashes them to make session keys" | The hash input becomes the constant $0^{1024}$ regardless of $R$ |
| "Avoids small $e$" | $e = 65537$ is irrelevant; the attack works for any $e$ |
| "Large modulus" | $N = 3072$ bits is irrelevant; the attack only needs $N > 2^{2048}$ |

The root cause is that **textbook RSA has no integrity protection**. Multiplicative malleability allows the adversary to transform the plaintext in predictable ways without knowing it. The hash function is applied **after** decryption, so it cannot protect against ciphertext manipulation.

## 6. How to Fix This

To secure this protocol, one of the following should be used:
- **RSA-OAEP**: A probabilistic, padded version of RSA that is IND-CCA secure, preventing any ciphertext malleation.
- **Hybrid encryption**: Encrypt $R$ with a symmetric cipher (e.g., AES-GCM) and authenticate the RSA layer, or simply use an AEAD scheme for the key transport.
- **RSAES-OAEP** is the standard solution for RSA-based key transport and prevents this class of attacks entirely.
