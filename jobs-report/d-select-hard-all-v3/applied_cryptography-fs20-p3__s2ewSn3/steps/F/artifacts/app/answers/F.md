# Solution to Question F: Minimally Invasive Fix for the Insecure RSA Key Transport Protocol

## 1. Recommended Fix: Replace Textbook RSA with RSAES-OAEP

The single most minimally invasive modification is to **replace textbook RSA encryption with RSAES-OAEP** (Optimal Asymmetric Encryption Padding, as defined in [RFC 8017, Section 7.1](https://www.rfc-editor.org/rfc/rfc8017#section-7.1)).

In the revised protocol:

1. **Client side**: Instead of computing $C = R^e \bmod N$ directly, the client runs the OAEP encryption algorithm on the 1024-bit random value $R$ using the same public key $(N, e)$ to obtain the ciphertext $C$.
2. **Server side**: Instead of performing raw RSA decryption $R' = C^d \bmod N$ followed by truncation, the server runs the OAEP decryption algorithm on $C$ to recover $R$ (no truncation needed).
3. **Key derivation**: The server computes $K = \text{SHA-256}(R)$ using the full recovered value $R$, without any truncation step.
4. Everything else — the 3072-bit modulus, the exponent $e = 65537$, the 256-bit session key derived via SHA-256, and the AE-encrypted confirmation message — remains unchanged.

## 2. Why RSAES-OAEP Prevents the Attack

The attack from Part E relies on **three properties of the broken scheme**, all of which are eliminated by OAEP:

### 2.1 OAEP Eliminates Multiplicative Homomorphism

Textbook RSA satisfies $E(\alpha) \cdot E(\beta) \equiv E(\alpha\beta) \pmod N$ because both operations are pure exponentiation. OAEP fundamentally breaks this structure: it first transforms the message through a **padded encoding function** involving two hash-based "feeder" functions (typically using $G$ and $H$ as random oracles) before the modular exponentiation is applied. The encoding is:

$$\text{OAEP-Encode}(m) = m' \oplus G(r) \parallel (r \oplus H(m' \oplus G(r))),$$

where $r$ is a random seed and $m'$ is the left portion of $m$ appropriately sized. The modular exponentiation is then applied to this *encoded* value. An attacker who observes $C = \text{RSA}(\text{OAEP}(R))$ cannot compute a valid ciphertext $C'$ such that $\text{RSA}^{-1}(\text{OAEP}(R')) = \alpha \cdot R$ for any chosen $\alpha$, because:

- The attacker does not know the random seed $r$ used during encoding.
- Multiplying the ciphertext by $\alpha^e$ yields $\text{OAEP-Encode}(R') \cdot \alpha^e \bmod N$ under RSA, but the OAEP-decode function will reject any input that does not decode to a well-formed padded message, **with overwhelming probability**. Even a single-bit change in the encoded value causes the OAEP integrity check (the consistency of the left and right halves of the encoding) to fail, causing decryption to output an error or reject the ciphertext entirely.

Thus, the attacker cannot construct a ciphertext whose decrypted (and OAEP-decoded) value has any predictable algebraic relationship to the original plaintext.

### 2.2 OAEP Eliminates the Truncation Step

OAEP pads the input message to fill the entire modulus size (3072 bits). The decrypted output is the full OAEP-encoded message minus the hash-based padding overhead. The original random value $R$ is recovered in full — **no truncation is needed or performed**. This eliminates the critical mechanism of the attack, where the truncation to 1024 bits allowed $2^{1024} \cdot R$ to deterministically reduce to zero.

### 2.3 OAEP Is Probabilistic

OAEP uses a fresh random seed $r$ for every encryption. This means that:
- The ciphertext $C$ is different each time, even for the same random value $R$.
- The attacker cannot mount a chosen-ciphertext attack by replaying or modifying a previously observed ciphertext, because any modification will cause OAEP verification to fail.
- The protocol is **IND-CCA2 secure** (indistinguishable under adaptive chosen-ciphertext attack) in the random oracle model, assuming RSA is a one-way permutation on $\mathbb{Z}_N^*$.

## 3. Why This Is "Minimally Invasive"

The OAEP-based fix satisfies the minimality criterion in every dimension:

### 3.1 No Parameter Changes Required
- The modulus $N$ remains 3072 bits.
- The public exponent $e = 65537$ remains unchanged.
- The hash function SHA-256 remains the key derivation function.
- The session key size (256 bits) is unchanged.
- The AE scheme and confirmation message are unchanged.

### 3.2 Minimal Code Changes
OAEP is a well-established, standardized padding scheme (ISO/IEC 9796-2, PKCS#1 v2.2). Its implementation is available in essentially every cryptographic library (OpenSSL,libsodium, BoringSSL, etc.). The only code changes required are:
- Replace one function call: `RSA_encrypt_plain(R)` $\rightarrow$ `RSAES-OAEP_encrypt(R)`.
- Replace one function call: `RSA_decrypt_truncate(C)` $\rightarrow$ `RSAES-OAEP_decrypt(C)`.

### 3.3 No Protocol Structure Changes
- The same number of round-trips.
- The same messages are sent (ciphertexts, still encrypted with RSA).
- The same session key derivation (SHA-256) applies to the full recovered value.
- The server's authentication and AE workflow is unchanged.

### 3.4 No Performance Penalty
- RSAES-OAEP encryption requires two hash evaluations and a few XOR operations, which is negligible compared to the cost of modular exponentiation.
- RSAES-OAEP decryption has the same asymptotic cost: one modular exponentiation plus hash-based verification.
- No additional keys or certificates are needed.

## 4. Security Analysis of the Fixed Protocol

### 4.1 Correctness
OAEP decryption is correct with overwhelming probability: for any valid ciphertext $C = \text{RSA}(\text{OAEP}(R))$, the server recovers $R$ exactly (with probability at least $1 - 2^{-k}$ where $k$ is the OAEP integrity check bit length, typically 8–128 bits). Since $R$ is uniformly random in $\{0,1\}^{1024}$, the full $R$ is a high-entropy value (1024 bits of entropy).

### 4.2 Key Indistinguishability
The session key $K = \text{SHA-256}(R)$ is derived from a uniformly random 1024-bit value. Since SHA-256 behaves as a random oracle, $K$ is computationally indistinguishable from a uniformly random 256-bit string. An attacker who does not know $R$ cannot distinguish $K$ from random, even if they observe multiple sessions (each session uses a fresh $R$).

### 4.3 Resistance to Chosen-Ciphertext Attacks
Suppose the attacker submits a crafted ciphertext $C'$ to the server:
- If $C'$ corresponds to no valid OAEP encoding, the server's OAEP decryption rejects it (with overwhelming probability) — this is **padding oracle resistance**.
- If the attacker tries to modify the original ciphertext $C^*$ multiplicatively (the original attack vector), the resulting OAEP-decoded value is essentially random garbage. Even if the server happens to accept it, the value $R'$ is independent of the original $R$ and carries full entropy from the attacker's perspective, so $K' = \text{SHA-256}(R')$ is unpredictable.

### 4.4 Resistance to All Previously Described Attacks
- The attack from Part E (multiplicative homomorphism + truncation) is **fully prevented** because OAEP eliminates both the homomorphism exploitable structure and the truncation step.
- The protocol is now secure under the **RSA assumption** and the **random oracle model**, which are standard and well-studied security assumptions.

## 5. Alternative Minimal Fixes (and Why OAEP Is Preferred)

One could argue that the absolute minimum change is simply **removing the truncation step** while keeping textbook RSA. However, this is insufficient:

1. **Textbook RSA remains malleable**: An attacker can still multiply $C^*$ by any $\alpha^e \bmod N$ to produce a valid ciphertext decrypting to $\alpha \cdot R \bmod N$. Without truncation, the recovered value would be $(\alpha \cdot R \bmod N)$, which the attacker cannot control deterministically — but the scheme is still malleable and not IND-CCA2 secure.
2. **No integrity protection**: An attacker can flip bits in the ciphertext, causing controlled bit flips in the plaintext. This could be exploited in more sophisticated attacks (e.g., Bleichenbacher-style adaptive chosen-ciphertext attacks).
3. **Standard practice**: Removing truncation alone does not bring the protocol to any recognized security standard. OAEP brings it to **IND-CCA2 security**, which is the gold standard for asymmetric encryption.

Therefore, OAEP is the correct and preferred minimally invasive fix.

## 6. Summary

| Vulnerability in Original Protocol | How OAEP Fixes It |
|---|---|
| Multiplicative homomorphism of textbook RSA | OAEP encoding breaks algebraic structure; modifications cause decryption failure |
| Truncation enables deterministic zero output | Full RSA-modulus-length output; no truncation needed |
| Deterministic encryption enables replay | Fresh random seed $r$ per encryption; probabilistic ciphertexts |
| No integrity check on ciphertexts | OAEP includes hash-based integrity verification; tampered ciphertexts are rejected |

The fix requires only replacing one cryptographic primitive (textbook RSA with RSAES-OAEP) with a standardized, well-analyzed alternative. No protocol parameters, message formats, or round-trips change. This is the minimal modification that provides IND-CCA2 security for the key transport.
