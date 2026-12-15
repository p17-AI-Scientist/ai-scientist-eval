# Question B — Indistinguishability under Chosen Ciphertext Attack (IND-CCA)

## 1. The IND-CCA Security Game

The IND-CCA security notion is defined via a game played between a **challenger** $\mathcal{C}$ and a **probabilistic polynomial-time (PPT) adversary** $\mathcal{A}$. The game proceeds in several stages and uses two oracles available to $\mathcal{A}$:

- $\mathcal{O}_{\text{pk}}$: Returns the public key $pk$.
- $\mathcal{O}_{\text{dec}}$: Given a ciphertext $c$, returns $\text{Dec}_{sk}(c)$.

The game is denoted $\text{IND}\text{-}\mathsf{CCA}^{\mathcal{A}}_{\Pi}$.

---

### Phase 1 (Pre-Challenge)

1. **Setup.** The challenger runs $(pk, sk) \leftarrow \text{KGen}(1^\lambda)$ and gives $pk$ to $\mathcal{A}$. The secret key $sk$ is kept by the challenger.
2. **Oracle access.** The adversary $\mathcal{A}$ is allowed to submit arbitrary ciphertexts $c \in \mathcal{C}$ to the decryption oracle $\mathcal{O}_{\text{dec}}$ and receive the plaintext $\text{Dec}_{sk}(c)$ as answer. The adversary may issue at most $q_d$ decryption queries in total across the entire game. This is the **chosen ciphertext attack** capability.

### Challenge

3. **Choice of challenge messages.** The adversary $\mathcal{A}$ outputs two distinct plaintexts $m_0, m_1 \in \mathcal{M}$ of equal length, together with some state.
4. **Bit selection.** The challenger chooses a bit $b \xleftarrow{\$} \{0, 1\}$ and computes the challenge ciphertext $c^* \leftarrow \text{Enc}_{pk}(m_b)$. The ciphertext $c^*$ is sent to $\mathcal{A}$.

### Phase 2 (Post-Challenge)

5. **More oracle access.** The adversary $\mathcal{A}$ may continue to query the decryption oracle $\mathcal{O}_{\text{dec}}$, but with the following **restriction**: $\mathcal{A}$ is *not* allowed to submit $c^*$ itself to the oracle. All other ciphertexts may still be queried (up to the remaining number of allowed queries, i.e., at most $q_d$ total).

This restriction prevents the trivial win where the adversary simply decrypts $c^*$ directly. However, the adversary may still submit *modified* versions of $c^*$, which makes this a *chosen ciphertext attack* rather than a chosen plaintext attack.

### Guess

6. **Output.** The adversary $\mathcal{A}$ outputs a bit $b' \in \{0, 1\}$.

### Advantage

The adversary's advantage in the IND-CCA game is defined as:

$$\text{Adv}^{\text{ind-cca}}_{\Pi}(\mathcal{A}) = \left| \Pr\left[b' = b\right] - \frac{1}{2} \right| = \frac{1}{2} \left| \Pr\left[b' = 1 \mid b = 1\right] - \Pr\left[b' = 1 \mid b = 0\right] \right|.$$

---

## 2. Formal Definition of $(q_d, t, \epsilon)$-Security

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is said to be **$(q_d, t, \epsilon)$-IND-CCA-secure** if for every PPT adversary $\mathcal{A}$ that:

- makes at most $q_d$ decryption oracle queries, and
- runs in time at most $t$,

the following holds:

$$\text{Adv}^{\text{ind-cca}}_{\Pi}(\mathcal{A}) \leq \epsilon,$$

where $\epsilon$ is a negligible function in the security parameter $\lambda$ (i.e., $\epsilon = \text{negl}(\lambda)$).

### Interpretation of the Parameters

| Parameter | Meaning |
|-----------|---------|
| $q_d$ | Maximum number of decryption oracle queries the adversary may issue. In IND-CCA, $q_d \geq 1$ (the adversary has active access to a decryption oracle). |
| $t$ | Maximum running time of the adversary, including oracle query handling and any computation. |
| $\epsilon$ | The adversary's maximum distinguishing advantage over random guessing. If $\epsilon$ is negligible, the scheme is considered secure. |

### Comparison with Other Notions

- **IND-CPA** (chosen plaintext attack): The adversary has *no* access to a decryption oracle ($q_d = 0$). Every IND-CCA-secure scheme is automatically IND-CPA-secure, but the converse does not hold.
- **IND-CCA2** (non-adaptive vs. adaptive): The variant described above is **IND-CCA2** (adaptive), where the adversary can query the oracle both before and after seeing the challenge ciphertext (with the sole exception of the challenge ciphertext itself). The weaker **IND-CCA1** variant (also called "lunchtime attack") allows decryption oracle access only *before* the challenge, not after.

---

## 3. Why IND-CCA Security Is Important in Practice

### 3.1 Textbook RSA Is IND-CCA2-Insecure

Textbook RSA encryption $c \equiv m^e \pmod{n}$ is completely broken under IND-CCA2. An adversary can exploit its **multiplicative homomorphism**:

Given a challenge ciphertext $c^* \equiv m_b^e \pmod{n}$, the adversary computes:

$$c' \equiv 2^e \cdot c^* \equiv (2m_b)^e \pmod{n},$$

and submits $c'$ to the decryption oracle (which is allowed since $c' \neq c^*$). The oracle returns $2m_b$. From this, the adversary divides by $2$ to obtain $m_b$, and wins the game with probability $1$.

This demonstrates that IND-CPA security (which textbook RSA accidentally satisfies against passive eavesdroppers) is *insufficient* — an active adversary with decryption oracle access breaks the scheme trivially.

### 3.2 Padding Oracle Attacks

Many real-world implementations of RSA use padding schemes (e.g., PKCS#1 v1.5) that include structural checks during decryption. An adversary can exploit error messages or timing differences to learn whether a submitted ciphertext has valid padding — a **padding oracle**.

The Bleichenbacher attack (1998) on SSL/TLS exploited exactly this: by submitting carefully crafted modified ciphertexts to a server (which acts as a decryption oracle) and observing whether the server returns a "bad padding" error or proceeds further, the adversary can recover the plaintext of a target ciphertext through a binary-search-like process in time roughly $O(2^{16})$ for 1024-bit RSA.

This is precisely an IND-CCA2 attack — the server provides decryption oracle access (via error messages) and the adversary distinguishes encrypted messages.

### 3.3 Real-World Consequences

- **Man-in-the-middle attacks:** An active adversary positioned between a sender and receiver can intercept ciphertexts, modify them, and have the receiver decrypt the modified versions, revealing information about the original plaintext.
- **Data tampering detection:** Without IND-CCA2 security, there is no guarantee that a ciphertext has not been tampered with. An attacker could flip bits in a ciphertext to cause specific, predictable changes in the decrypted plaintext (as with textbook RSA's homomorphic property).
- **Key exchange and authentication:** PKE schemes are often used within larger protocols (e.g., TLS key exchange, digital envelopes). If the underlying PKE lacks IND-CCA2 security, the entire protocol may be compromised even if every other component is sound.

### 3.4 Semantic Security Is Not Enough

IND-CPA (semantic security) guarantees that an eavesdropper who only sees ciphertexts cannot learn anything about the plaintexts. But this assumes the adversary is *passive*. In practice, adversaries are often *active* — they can interact with the system, submit crafted inputs, and observe responses. IND-CCA2 is the minimal notion that protects against such active attacks.

For this reason, modern cryptographic practice mandates IND-CCA2-secure encryption schemes. Practical RSA implementations achieve this through randomized padding schemes like **OAEP** (Optimal Asymmetric Encryption Padding), which has been proven IND-CCA2-secure in the random oracle model. For non-RSA schemes, encryption constructions such as **KEM/DEM** (Key Encapsulation / Data Encapsulation) frameworks with appropriate integrity checks are used.

---

## Summary

A PKE scheme is $(q_d, t, \epsilon)$-IND-CCA-secure if no PPT adversary making at most $q_d$ decryption queries in time $t$ can distinguish encryptions of two chosen messages with advantage greater than $\epsilon$. IND-CCA2 is crucial in practice because active adversaries with access to decryption oracles (even side-channel leakage from them) can trivially break schemes that only satisfy the weaker IND-CPA notion, as demonstrated by textbook RSA's homomorphic malleability and padding oracle attacks like Bleichenbacher's.
