# Problem 3B — IND-CCA Security for PKE Schemes

## 1. The IND-CCA Security Game

IND-CCA (Indistinguishability under Chosen Ciphertext Attack) is a security notion for public key encryption defined via a game between a **challenger** and an adversary $\mathcal{A}$, played as follows.  The adversary is given a polynomial-time bound $t$ and a limit $q_d$ on decryption queries.

---

### Setup

1. The challenger runs $(\mathsf{pk}, \mathsf{sk}) \xleftarrow{\ \ }\ \mathsf{KGen}(1^\lambda)$ and gives the **public key** $\mathsf{pk}$ to $\mathcal{A}$.

### Phase 1 (Pre-challenge decryption queries)

2. $\mathcal{A}$ may issue up to $q_d$ **decryption oracle queries** $c_1, c_2, \ldots, c_{q_d} \in \mathcal{C}$.  For each query $c_i$, the challenger returns $\mathsf{Dec}_{\mathsf{sk}}(c_i)$ (or $\bot$ if decryption fails).  The challenger records all queries.

### Challenge

3. $\mathcal{A}$ outputs two equal-length messages $m_0, m_1 \in \mathcal{M}$ with $|m_0| = |m_1|$.

4. The challenger selects a **challenge bit** $b \xleftarrow{\ \ }\ \{0, 1\}$ uniformly at random and computes the challenge ciphertext $c^* = \mathsf{Enc}_{\mathsf{pk}}(m_b)$, which it sends to $\mathcal{A}$.

### Phase 2 (Post-challenge decryption queries)

5. $\mathcal{A}$ may continue to issue decryption oracle queries $c'_1, c'_2, \ldots$ (up to the remaining budget), **subject to the restriction** that no $c'_j$ may equal the challenge ciphertext $c^*$.  The challenger returns $\mathsf{Dec}_{\mathsf{sk}}(c'_j)$ for each such query.

   > **Note:** The restriction forbidding queries equal to $c^*$ is what distinguishes **IND-CCA** (strong CCA) from **IND-CCA2** (sometimes called "non-adaptive" vs. "adaptive").  In the strongest standard formulation (IND-CCA2), the adversary may query any $c'_j \neq c^*$.  The version above is the standard **IND-CCA2** game, where the adversary has access to the decryption oracle both *before* and *after* seeing $c^*$, with the sole exclusion that $c^*$ itself is not queryable.  (Some texts call the restriction-free variant "IND-CCA2" and the variant without Phase 2 "IND-CCA"; the convention used here follows Katz–Lindell, where "IND-CCA" means the adversary may query the decryption oracle adaptively even after receiving $c^*$, as long as $c^*$ itself is not queried.)

### Guess

6. $\mathcal{A}$ outputs a guess $b' \in \{0, 1\}$.

The **advantage** of $\mathcal{A}$ in the IND-CCA game is defined as:

\[
\mathsf{Adv}_{\mathsf{PKE},\,\mathcal{A}}^{\mathsf{ind\text{-}cca}}(\lambda)
\;=\;
\Big|\,
\Pr\!\big[b' = b\big]\;-\;\tfrac{1}{2}\,
\Big|
\;=\;
\tfrac{1}{2}\,\Big|\,
\Pr\!\big[b' = b\big]\;-\;\Pr\!\big[b' \neq b\big]\,
\Big|.
\]

Equivalently,

\[
\mathsf{Adv}_{\mathsf{PKE},\,\mathcal{A}}^{\mathsf{ind\text{-}cca}}(\lambda)
\;=\;
\frac{1}{2}\cdot
\Big|\,
\Pr\!\Big[\,\mathsf{Game}_1 \Rightarrow \text{true}\,\Big]
\;-\;
\Pr\!\Big[\,\mathsf{Game}_0 \Rightarrow \text{true}\,\Big]
\Big|,
\]

where $\mathsf{Game}_b$ denotes the game with challenge bit $b$, and "true" means $\mathcal{A}$ outputs $b$.

---

## 2. What It Means to Be $(q_d, t, \epsilon)$-Secure

A PKE scheme $\mathsf{PKE} = (\mathsf{KGen},\ \mathsf{Enc},\ \mathsf{Dec})$ is said to be **$(q_d, t, \epsilon)$-secure under IND-CCA** if for every adversary $\mathcal{A}$ running in time at most $t$ and making at most $q_d$ decryption queries,

\[
\mathsf{Adv}_{\mathsf{PKE},\,\mathcal{A}}^{\mathsf{ind\text{-}cca}}(\lambda) \;\leq\; \epsilon(\lambda),
\]

where $\epsilon(\lambda)$ is a **negligible function** in the security parameter $\lambda$ (i.e., for every positive polynomial $p(\cdot)$, there exists $\lambda_0$ such that for all $\lambda > \lambda_0$, $\epsilon(\lambda) < 1/p(\lambda)$).

The three parameters capture:

| Parameter | Meaning |
|---|---|
| $q_d$ | Maximum number of decryption oracle queries the adversary may issue (including both pre- and post-challenge phases) |
| $t$ | The running time (computation + oracle query time) of the adversary $\mathcal{A}$ |
| $\epsilon$ | The maximum advantage achievable by any such efficient adversary; the scheme is secure when $\epsilon$ is negligible |

A scheme is **IND-CCA secure** (unqualified) if it is $(\mathrm{poly}(\lambda), \mathrm{poly}(\lambda), \mathrm{negl}(\lambda))$-secure — i.e., secure against all polynomial-time adversaries making any polynomial number of decryption queries.

---

## 3. Why IND-CCA Security Matters in Practice

IND-CCA security is the gold-standard notion for public key encryption because it protects against the most realistic and dangerous attack scenarios.  Its importance in practice stems from several critical observations.

### 3.1. Textbook RSA Is Correct but Not IND-CCA Secure

Textbook RSA — where encryption is the deterministic computation $c = m^e \bmod n$ — is perfectly correct but utterly vulnerable.  The deterministic nature of encryption allows an adversary to:

- **Perform exhaustive search:** Since encryption is deterministic, the adversary can encrypt candidate messages and compare against the challenge ciphertext $c^*$.
- **Exploit multiplicative homomorphism:** In RSA, $\mathsf{Enc}(m_1 \cdot m_2) = \mathsf{Enc}(m_1) \cdot \mathsf{Enc}(m_2) \bmod n$.  An adversary can construct a related ciphertext, query the decryption oracle, and recover information about the original message.

Both attacks are precisely captured by the IND-CCA model, which grants the adversary a decryption oracle even after receiving the challenge.

### 3.2. Padding Oracle Attacks

In real-world implementations, public key encryption is often used in protocols (e.g., TLS, S/MIME) where the system provides feedback about whether decryption succeeded.  **Padding oracle attacks** exploit this:

- An attacker submits modified ciphertexts and observes whether the decryption server returns a "padding error" or "decryption success" response.
- Even a single bit of information (whether the padding is valid) leaks enough to recover the plaintext bit by bit.
- The IND-CCA model captures this because it allows the adversary to query the decryption oracle with adversarially crafted ciphertexts and learn their plaintexts.

A famous example is the **Vaudenay attack** on PKCS#1 v1.5 padding, which broke the encryption in TLS 1.0 and 1.1.

### 3.3. Ciphertext Malleability and Protocol-Level Attacks

A scheme that is secure only against **chosen plaintext attacks** (IND-CPA) but not IND-CCA may be **malleable**: an adversary can transform a ciphertext $c$ into a different ciphertext $c'$ that decrypts to a related (or even identical) message.  In protocol-level contexts, this enables:

- **Chosen-ciphertext attacks on signatures:** A protocol may use the encryption scheme in a way where the adversary can obtain decryptions of ciphertexts of their choice (e.g., through an error channel).
- **Biham–Chen–Joux–Paterson–Rothblum–Rosenthal attacks** on key exchange protocols: Malleable encryption allows an active man-in-the-middle to modify ciphertexts and correlate decryptions across sessions.

### 3.4. Active Adversaries Are the Norm

The IND-CCA model assumes an **active adversary** who can interact with the decryption oracle — this is a realistic assumption because:

- In networked systems, an attacker can intercept, modify, and re-submit ciphertexts.
- In many protocols, ciphertexts are relayed through servers that perform decryption (e.g., message brokers, cloud storage systems), meaning the adversary can always mount chosen-ciphertext attacks by submitting crafted ciphertexts.

In contrast, IND-CPA assumes a **passive adversary** who can only observe encryptions, which is far too weak for most practical scenarios.

### 3.5. The Practical Response: CCA-Secure Constructions

The gap between IND-CPA and IND-CCA security is closed by combining a base IND-CPA secure scheme with a **non-malleability** mechanism.  Standard approaches include:

- **RSA-OAEP** (Optimal Asymmetric Encryption Padding): Provides provable IND-CCA2 security in the random oracle model.
- **PKE-then-PRF or PKE-with-MAC** paradigms: Encrypt first, then authenticate the ciphertext using a MAC (e.g., in the Encrypt-then-MAC paradigm).
- **KEM/DEM (Key Encapsulation / Data Encapsulation) framework:** Use encryption to securely encapsulate a symmetric key, then use the key with an authenticated symmetric encryption scheme (which is naturally IND-CCA2 secure when using authenticated encryption).

These constructions are widely deployed in practice (e.g., TLS 1.3 uses KEM-based key exchange with OAEP in DHKEM).

---

## Summary

| Notion | Adversary's Power | Protects Against |
|---|---|---|
| **IND-CPA** | Chosen plaintext (observe encryptions of chosen messages) | Passive eavesdropping |
| **IND-CCA** | Chosen ciphertext (observe encryptions + adaptive decryption queries) | Active adversaries, padding oracles, malleability attacks |

IND-CCA is the standard notion because it accounts for active adversaries who can manipulate and query the decryption oracle — a realistic threat model in virtually all practical applications of public key encryption.
