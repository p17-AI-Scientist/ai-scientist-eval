# Question B — Indistinguishability under Chosen Ciphertext Attack (IND-CCA)

## The IND-CCA Security Game

Indistinguishability under chosen ciphertext attack (IND-CCA) is the standard notion of security for public key encryption schemes. It is defined via a security game played between a *challenger* and an *adversary* $\mathcal{A}$.

### Setup

1. The challenger runs $\text{KGen}(1^\lambda)$ to generate a key pair $(pk, sk)$.
2. The challenger gives the public key $pk$ to the adversary $\mathcal{A}$.
3. The adversary $\mathcal{A}$ has access to a *decryption oracle* $\text{Dec}_{sk}(\cdot)$, which on input a ciphertext $c$ returns $\text{Dec}_{sk}(c)$.

### The Game

The game proceeds in (up to) three phases:

**Phase 1 — Chosen Ciphertext Queries:**
The adversary $\mathcal{A}$ adaptively submits ciphertexts $c^{(1)}, c^{(2)}, \dots, c^{(q_d)}$ to the decryption oracle and receives the corresponding plaintexts. Each oracle call consumes one of the adversary's $q_d$ allowed decryption queries.

**Challenge:**
1. The adversary $\mathcal{A}$ outputs two *equal-length* messages $m_0, m_1 \in \mathcal{M}$ (where $|m_0| = |m_1|$).
2. The challenger chooses a bit $b \xleftarrow{\$} \{0, 1\}$ uniformly at random.
3. The challenger computes the challenge ciphertext $c^* \leftarrow \text{Enc}_{pk}(m_b)$ and gives $c^*$ to $\mathcal{A}$.

**Phase 2 — Further Chosen Ciphertext Queries:**
The adversary $\mathcal{A}$ may continue to submit decryption queries $c^{(q_d+1)}, \dots$ to the oracle, with one important restriction:

> **Restriction (no query on the challenge ciphertext):** The adversary must **not** query the decryption oracle on the challenge ciphertext $c^*$ itself. Formally, none of the adversary's queries $c^{(i)}$ may equal $c^*$. (Some formulations additionally forbid trivial derivations of $c^*$, but the standard definition only forbids $c^*$ directly.)

The adversary outputs a guess bit $b' \in \{0, 1\}$.

### Winning Condition and Advantage

The adversary **wins** the game if $b' = b$. The adversary's **advantage** is defined as:

$$\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) = \Bigl| \Pr[b' = b] - \tfrac{1}{2} \Bigr| = \tfrac{1}{2} \Bigl| \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \Bigr|$$

The absolute value ensures the advantage is non-negative regardless of whether the adversary tends to guess $1$ when $b = 1$ or when $b = 0$.

Equivalently, using the standard formulation:

$$\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) = \frac{1}{2} \left| \Pr\big[\text{Game outputs } b'=1 \mid b=1\big] - \Pr\big[\text{Game outputs } b'=1 \mid b=0\big] \right|$$

---

## Definition of $(q_d, t, \epsilon)$-Security

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is said to be **$(q_d, t, \epsilon)$-IND-CCA-secure** if for every probabilistic polynomial-time adversary $\mathcal{A}$ that makes at most $q_d$ decryption queries and runs in time at most $t$, the adversary's advantage is bounded:

$$\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) \leq \epsilon$$

### Parameter Explanation

- **$q_d$** — The maximum number of *decryption oracle queries* the adversary is allowed to make during the game. This bounds the adaptive chosen-ciphertext power of the adversary.
- **$t$** — The maximum running time (computation time) of the adversary $\mathcal{A}$, measured in elementary steps. This includes all phases of the game.
- **$\epsilon$** — An upper bound on the adversary's advantage. In a *secure* scheme, $\epsilon$ must be a *negligible* function in the security parameter $\lambda$ (e.g., $\epsilon(\lambda) \leq \lambda^{-c}$ for any constant $c > 0$, or $\epsilon(\lambda) < 2^{-\lambda}$).

### Informal Statement

A scheme is $(q_d, t, \epsilon)$-IND-CCA-secure if no efficient adversary (running in time at most $t$ and making at most $q_d$ decryption queries) can distinguish between encryptions of two messages of its choice with probability significantly better than random guessing (which succeeds with probability $1/2$). The quantity $\epsilon$ upper-bounds how much better than random guessing the best such adversary can do.

---

## Why IND-CCA Security Is Important in Practice

### 1. Resistance to Active (Ciphertext Manipulation) Attacks

IND-CCA security is critical because it thwarts *active adversaries* who can not only observe ciphertexts but also *manipulate* them and submit modified versions to a decryption oracle (or, equivalently, observe the system's response). Without IND-CCA security, an attacker can often recover plaintexts simply by modifying a challenge ciphertext and submitting the modification to a decryption endpoint (e.g., a server that decrypts and processes messages).

### 2. Padding Oracle Attacks

The most famous practical consequence of lacking CCA security is the **padding oracle attack**. Many real-world systems (such as TLS implementations before proper protections) decrypt ciphertexts and reveal different error messages for "invalid ciphertext" vs. "valid ciphertext but bad MAC" vs. "valid message." An adversary can exploit these timing or error-message differences as a *de facto decryption oracle* to recover plaintexts byte by byte. The classic Bleichenbacher attack on RSA PKCS#1 v1.5 is a celebrated example. IND-CCA security formally rules out such attacks.

### 3. Ciphertext Malleability

A scheme that is secure only against passive (chosen-plaintext) attacks, i.e., IND-CPA, may be *malleable*: given a ciphertext $c = \text{Enc}_{pk}(m)$, an adversary can compute a different ciphertext $c' \neq c$ such that $\text{Dec}_{sk}(c')$ is related to $m$ in a predictable way. For example, in textbook RSA, $c' = c^s$ decrypts to $m^s$. This malleability can be exploited to modify encrypted values (e.g., changing an encrypted bank transfer amount from $100$ to $1000$ without knowing the plaintext). IND-CCA security guarantees *non-malleability* — an adversary cannot produce a related but valid ciphertext.

### 4. Secure Communication in the Presence of Active Eavesdroppers

In practice, network communication is rarely purely passive. An active adversary may intercept, modify, and re-inject ciphertexts on the wire. IND-CCA security ensures that even such an active adversary cannot gain any meaningful information about the plaintext. This is essential for protocols that encrypt sensitive data (financial transactions, authentication credentials, session keys) in transit.

### 5. Composition Security

Many cryptographic protocols build security on top of encryption as a primitive. For example, hybrid encryption (encrypting a symmetric key with RSA and using the symmetric key to encrypt the actual data) requires the asymmetric encryption to be IND-CCA-secure so that the composite protocol remains secure. A scheme that only satisfies IND-CPA can lead to protocol-level vulnerabilities even if the encryption itself appears "secure" against passive eavesdropping.

### 6. Real-World Threat Model

The IND-CCA threat model accurately reflects realistic adversarial capabilities:
- The adversary knows the public key (it is, by definition, public).
- The adversary can observe valid ciphertexts (they are transmitted over the network).
- The adversary can actively manipulate ciphertexts and observe how the system responds (e.g., a server may accept or reject decrypted messages, which itself leaks information).

Thus, IND-CCA security provides confidence that a PKE scheme remains secure under the most demanding and realistic conditions.

---

### Summary

IND-CCA security is the gold standard for PKE because it captures the realistic threat of an active adversary who can submit chosen ciphertexts for decryption (except the challenge ciphertext itself) and asks whether the adversary can distinguish encryptions of two messages. The $(q_d, t, \epsilon)$-security definition quantifies this: no adversary running in time $t$ with at most $q_d$ queries should have advantage greater than $\epsilon$ (a negligible function in $\lambda$). In practice, lack of IND-CCA security has led to real-world exploits, most notably padding oracle attacks, making it an essential security property for any deployed encryption scheme.
