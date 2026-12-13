# Problem 3, Question B — IND-CCA Security for PKE Schemes

## 1. The IND-CCA Security Game

Indistinguishability under Chosen Ciphertext Attack (IND-CCA) is the strongest standard notion of security for public-key encryption. It is formalized as a game played between a **challenger** and a **probabilistic polynomial-time (PPT) adversary** \(\mathcal{A}\).

The game proceeds in the following phases:

### Phase 1 — Setup and Pre-Challenge Queries

1. The challenger runs \(\text{KGen}(1^\lambda)\) to generate a key pair \((pk, sk)\), and gives \(pk\) to \(\mathcal{A}\). (The secret key \(sk\) is kept by the challenger.)

2. \(\mathcal{A}\) may issue an arbitrary number of **decryption queries**. For each query consisting of a ciphertext \(c \in \mathcal{C}\), the challenger computes \(m \leftarrow \text{Dec}_{sk}(c)\) and returns \(m\) to \(\mathcal{A}\). The adversary may adaptively choose each query based on all prior interactions (including \(pk\) and previous decryption answers).

### Phase 2 — The Challenge

3. \(\mathcal{A}\) outputs two messages \(m_0, m_1 \in \mathcal{M}_{pk}\) of equal length (i.e., \(|m_0| = |m_1|\)) and sends them to the challenger. These are called the **challenge messages**.

4. The challenger selects a bit \(b \xleftarrow{\$} \{0, 1\}\) uniformly at random, computes the challenge ciphertext \(c^* \leftarrow \text{Enc}_{pk}(m_b)\), and sends \(c^*\) to \(\mathcal{A}\).

### Phase 3 — Post-Challenge Queries

5. \(\mathcal{A}\) may continue to issue decryption queries for any ciphertext \(c\), **with the restriction that \(c \neq c^*\)** (the challenge ciphertext). This restriction prevents the adversary from trivially solving the game by decrypting the challenge directly. The adversary may choose queries adaptively based on \(c^*\) and all previous information.

### Final Step — Guess

6. \(\mathcal{A}\) outputs a bit \(b' \in \{0, 1\}\) as its guess.

### Success and Advantage

\(\mathcal{A}\) **wins** the game if \(b' = b\). The **advantage** of \(\mathcal{A}\) in the IND-CCA game is defined as:

\[
\text{Adv}^{\text{ind-cca}}_{\Pi}(\mathcal{A}) \;=\; \Bigl|\,\Pr[b' = b] \;-\; \tfrac{1}{2}\Bigr| \;=\; \frac{1}{2} \, \Bigl|\,\Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0]\Bigr|.
\]

The term \(\frac{1}{2}\) is the advantage of a random guess; a scheme is secure if no efficient adversary can achieve advantage significantly better than \(1/2\).

Equivalently, the advantage can be written as:

\[
\text{Adv}^{\text{ind-cca}}_{\Pi}(\mathcal{A}) \;=\; \frac{1}{2} \, \Bigl|\,\Pr[\text{game returns } 1 \mid b = 0] - \Pr[\text{game returns } 1 \mid b = 1]\Bigr|,
\]

emphasizing that the ciphertext distributions for \(m_0\) and \(m_1\) must be computationally indistinguishable.

---

## 2. Definition of \((q_d, t, \epsilon)\)-Security

A PKE scheme \(\Pi = (\text{KGen}, \text{Enc}, \text{Dec})\) is said to be **\((q_d, t, \epsilon)\)-IND-CCA-secure** if for **every** PPT adversary \(\mathcal{A}\) that makes at most \(q_d\) decryption queries and runs in time at most \(t\), we have:

\[
\text{Adv}^{\text{ind-cca}}_{\Pi}(\mathcal{A}) \;\leq\; \epsilon.
\]

Here:

- **\(q_d\)** is an upper bound on the number of decryption queries (adaptive chosen-ciphertext queries) that \(\mathcal{A}\) is allowed to make across both Phases 1 and 3.
- **\(t\)** is an upper bound on the total running time of \(\mathcal{A}\) (including key generation, query processing, and the final guess).
- **\(\epsilon\)** is a negligible function (or, more generally, a very small non-negligible quantity) representing the maximum advantage any such adversary can achieve. Ideally, \(\epsilon\) is **negligible** in the security parameter \(\lambda\), meaning it decreases faster than the inverse of any polynomial in \(\lambda\).

In other words: **no efficient adversary making at most \(q_d\) decryption queries within time \(t\) can distinguish an encryption of \(m_0\) from an encryption of \(m_1\) with probability better than \(1/2 + \epsilon\).**

---

## 3. Why IND-CCA Security is Important in Practice

IND-CCA security is critical in practice for several interconnected reasons:

### (a) Resistance to Active Tampering

A scheme secure only under **indistinguishability under chosen-plaintext attack** (IND-CPA) protects against passive eavesdroppers but offers **no protection** against an active attacker who can modify ciphertexts and observe the results. Many real-world protocols expose decryption oracles (e.g., error messages, side-channel leakage), allowing an adversary to mount active attacks. IND-CCA explicitly models and thwarts such attacks.

### (b) Protection Against Ciphertext-Modification (Malleability) Attacks

Without IND-CCA security, an adversary may be able to **modify** a ciphertext \(c\) into a related ciphertext \(c'\) and learn information about the underlying plaintext through the decryption oracle. Classic examples include:

- **RSA malleability:** Given \(c = m^e \bmod n\), computing \(c' = (s^e \cdot c) \bmod n\) yields \(\text{Dec}(c') = s \cdot m \bmod n\). This allows a chosen-ciphertext attacker to recover the plaintext of any other ciphertext.
- **Padding oracle attacks:** In protocols like SSL/TLS, an attacker sends slightly modified ciphertexts to a server and observes whether the server reports a padding error. This **padding oracle** provides a decryption oracle with far fewer queries than a full oracle would, breaking confidentiality (the Vaudenay attack on CBC mode).

### (c) Real-World Protocol Security

In practice, encryption is rarely used in isolation. It is combined with authentication, integrity checks, and key exchange protocols. If the encryption layer itself is not IND-CCA-secure, the entire protocol can be vulnerable. Notable real-world consequences include:

- **POODLE attack (2014):** Exploited CBC-mode encryption's lack of IND-CCA security in SSLv3.
- **ROBOT attack (2017):** Exploited RSA PKCS#1 v1.5 decryption oracles to recover session keys.
- **DROWN attack (2016):** Used leakage from legacy SSLv2 to decrypt connections protected by RSA.

### (d) Forward Secrecy and Key Compromise Scenarios

In systems with long-term key pairs, IND-CCA ensures that even if an adversary has been passively recording encrypted traffic, they cannot later exploit active decryption capabilities (e.g., through compromised intermediaries or protocol bugs) to retroactively decrypt captured messages.

### (e) The RSA Lesson

The textbook RSA encryption (without any padding or hashing) is trivially malleable and completely broken under IND-CCA. This is why **practical RSA encryption** always uses randomized, IND-CCA-secure padding schemes such as **RSAES-OAEP** (Optimal Asymmetric Encryption Padding), which has been proven IND-CCA-secure in the random-oracle model.

---

## Summary

IND-CCA security is the gold-standard notion for public-key encryption. It guarantees that an adversary who can obtain decryptions of any ciphertexts of their choice (except the challenge itself) still cannot distinguish encryptions of two equal-length messages. The parameters \((q_d, t, \epsilon)\) quantify the adversary's resource bounds and the scheme's residual vulnerability. In practice, IND-CCA security is essential because real-world environments almost always expose more information than passive eavesdropping alone — and a PKE scheme that fails under chosen-ciphertext attacks can be catastrophically broken.
