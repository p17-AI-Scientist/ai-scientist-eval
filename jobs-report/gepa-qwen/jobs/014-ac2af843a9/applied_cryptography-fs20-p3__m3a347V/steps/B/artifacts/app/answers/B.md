# Problem 3B — IND-CCA Security for Public-Key Encryption

## The IND-CCA Security Game

IND-CCA (Indistinguishability under Chosen Ciphertext Attack) is the gold standard security notion for public-key encryption. It is defined as a game played between a **challenger** and a **probabilistic polynomial-time (PPT) adversary** $\mathcal{A} = (\mathcal{A}_1, \mathcal{A}_2)$. The game proceeds in several phases:

---

### Setup Phase

The challenger runs the key generation algorithm to produce a key pair:

$$
(\mathsf{pk}, \mathsf{sk}) \xleftarrow{\ } \text{KGen}(1^\lambda)
$$

The challenger gives the public key $\mathsf{pk}$ to the adversary $\mathcal{A}$ but keeps the secret key $\mathsf{sk}$ secret.

---

### Challenge Phase

1. **Challenge preparation:** The adversary $\mathcal{A}_1$ outputs two equal-length messages $m_0, m_1 \in \mathcal{M}$ and sends them to the challenger.

2. **Challenge encryption:** The challenger chooses a bit $b \xleftarrow{\ } \{0, 1\}$ uniformly at random, computes the challenge ciphertext $c^* = \text{Enc}_{\mathsf{pk}}(m_b)$, and sends $c^*$ to $\mathcal{A}_2$.

---

### Query Phase (Decryption Oracle Access)

The adversary $\mathcal{A}_2$ is allowed to issue decryption queries to a decryption oracle $\text{Dec}_{\mathsf{sk}}(\cdot)$ with a crucial restriction:

- $\mathcal{A}_2$ may submit any ciphertext $c \in \mathcal{C}$ to the oracle, **except** $c^*$.
- For each query $c$, the oracle returns $\text{Dec}_{\mathsf{sk}}(c)$.

The adversary may issue an arbitrary (polynomially bounded) number of such queries.

---

### Guess Phase

After the query phase, the adversary $\mathcal{A}_2$ outputs a guess bit $b' \in \{0, 1\}$.

---

## Advantage and Success Probability

The **advantage** of the adversary in the IND-CCA game is defined as:

$$
\text{Adv}^{\text{ind-cca}}_{\Pi, \mathcal{A}}(\lambda) = \Big| \Pr[b' = b] - \tfrac{1}{2} \Big| = \frac{1}{2} \, \Big| \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \Big|
$$

Equivalently, one can write:

$$
\text{Adv}^{\text{ind-cca}}_{\Pi, \mathcal{A}}(\lambda) = \frac{1}{2} \, \Big| \Pr[b' = b \mid b = 0] - \Pr[b' = b \mid b = 1] \Big|
$$

---

## $(q_d, t, \epsilon)$-Security

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is said to be **$(q_d, t, \epsilon)$-secure under IND-CCA** if for every PPT adversary $\mathcal{A}$ that:

- issues **at most $q_d$** decryption oracle queries during the query phase, and
- runs in **at most time $t$** (including the time to execute all algorithms, make queries, and produce its guess),

the following holds:

$$
\text{Adv}^{\text{ind-cca}}_{\Pi, \mathcal{A}}(\lambda) \leq \epsilon(\lambda)
$$

where $\epsilon(\lambda)$ is a negligible (or, in a parameterized definition, suitably small) function of the security parameter $\lambda$.

### Breaking Down the Parameters

| Parameter | Meaning |
|-----------|---------|
| **$q_d$** | Maximum number of decryption queries the adversary is permitted to make. In *CCA2* (non-adaptive vs. adaptive), the queries may be made *adaptively* — i.e., each subsequent query may depend on the answers to all prior queries and on the challenge ciphertext $c^*$. |
| **$t$** | The total running time (computational complexity) of the adversary. This measures the adversary's computational power and bounds the feasibility of any attack. |
| **$\epsilon$** | The adversary's advantage. If $\epsilon$ is negligible, the adversary cannot do significantly better than random guessing. A small $\epsilon$ means the scheme is information-theoretically or computationally indistinguishable under the given attack model. |

### Relation to IND-CPA

When $q_d = 0$ (the adversary has no decryption oracle access), the IND-CCA game collapses to the **IND-CPA** (indistinguishability under chosen-plaintext attack) game. Thus, IND-CCA is strictly stronger than IND-CPA, since any adversary that breaks IND-CPA can be viewed as a special case of an IND-CCA adversary with $q_d = 0$.

---

## Why IND-CCA Matters in Practice

The IND-CCA notion is critically important for several practical reasons:

### 1. **Resistance to Active (Ciphertext Manipulation) Attacks**

In a real-world setting, an adversary does not merely observe ciphertexts — they may actively **intercept and modify** them. If a scheme is IND-CCA-secure, an adversary who can choose ciphertexts for decryption (except the challenge itself) still cannot distinguish the encryption of $m_0$ from $m_1$. This thwarts **active attacks** where the adversary alters a captured ciphertext and observes the system's response.

### 2. **Protection Against Chosen-Ciphertext Attacks (e.g., Padding Oracle Attacks)**

Many practical cryptosystems are built using padding schemes (e.g., PKCS#1 v1.5, used in TLS for decades). If the encryption scheme is not IND-CCA-secure, an attacker can exploit **differences in error messages** returned by the decryption routine (e.g., "invalid padding" vs. "decryption failed") to iteratively recover plaintexts — this is the famous **Bleichenbacher padding oracle attack** on RSA. IND-CCA security abstracts away such side-channel information by giving the adversary a decryption oracle that returns only the decrypted message (or a uniform failure symbol), and even with this power, the adversary gains no advantage.

### 3. **Ciphertext Malleability is Ruled Out**

A scheme that is IND-CCA-secure must be **non-malleable**: given a ciphertext $c$ encrypting some message $m$, the adversary cannot produce a related ciphertext $c'$ that decrypts to a message related to $m$. Malleability can lead to catastrophic protocol-level failures. For example, in a bidding protocol, an attacker might modify a ciphertext representing a \$1,000 bid into one representing \$10,000, and a server that blindly decrypts it would accept the forged bid.

### 4. **Composability in Real Protocols**

In practice, encryption is almost never used in isolation; it is embedded within larger protocols (TLS, IPsec, OTR messaging, etc.). IND-CCA security provides a **strong abstraction** that composes well within these protocols. If the encryption component is IND-CCA-secure, then protocols built using it inherit strong confidentiality guarantees even when an attacker can trigger decryptions of related messages (e.g., re-encryption of received ciphertexts, protocol-level acknowledgments, or error-condition feedback).

### 5. **The Difference Between CCA1 and CCA2**

- **CCA1 (Lunchtime attack):** The adversary's decryption queries are made *before* receiving the challenge ciphertext.
- **CCA2 (Full CCA):** The adversary's decryption queries are made *both before and after* receiving the challenge ciphertext (adaptively), except on the challenge itself.

IND-CCA2 is the standard notion and is necessary because many real-world protocols allow decryption queries even after the adversary has seen a target ciphertext (e.g., in replay attacks, or when the adversary modifies a ciphertext of interest and submits it for decryption). A scheme secure only under CCA1 would be vulnerable to these post-challenge attacks.

---

## Summary

| Concept | Definition |
|---------|------------|
| **IND-CCA game** | Challenger encrypts one of two chosen messages; adversary tries to guess which, with access to a decryption oracle (excluding the challenge ciphertext). |
| **$(q_d, t, \epsilon)$-secure** | No adversary running in time $t$ and making $q_d$ queries achieves advantage $> \epsilon$. |
| **Why it matters** | Thwarts active attacks, padding oracle attacks, ensures non-malleability, and composes safely in real-world protocols. |
