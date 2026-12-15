# Problem 3B — IND-CCA Security for Public Key Encryption

## 1. The IND-CCA Security Game

IND-CCA (Indistinguishability under Chosen Ciphertext Attack) is defined as a game played between a **challenger** $\mathcal{C}$ and a **probabilistic polynomial-time adversary** $\mathcal{A}$. The game proceeds in four phases. We consider the *asymmetric* (non-adaptive) variant, which is the standard formulation for PKE schemes.

### Phase 0: Setup

The challenger runs the key-generation algorithm:

$$
(pk, sk) \leftarrow \mathsf{KGen}(1^\lambda),
$$

and gives the **public key** $pk$ to the adversary $\mathcal{A}$. The secret key $sk$ is kept by the challenger.

### Phase 1: Pre-Challenge Decryption Queries

The adversary $\mathcal{A}$ may submit **ciphertext queries** $c_1, c_2, \ldots$ of its choice to a **decryption oracle** $\mathcal{O}_{\mathsf{Dec}}(sk, \cdot)$. For each query $c_i$, the challenger returns $\mathcal{O}_{\mathsf{Dec}}(sk, c_i) = \mathsf{Dec}(sk, c_i)$, unless $c_i$ is the challenge ciphertext (which is not yet defined). The adversary records the responses.

This phase models the realistic setting where an attacker has access to a decryption service (e.g., a server that decrypts messages for authorized users, or a network device that accepts and decrypts traffic).

### Phase 2: Challenge

1. The adversary $\mathcal{A}$ outputs **two equal-length plaintexts** $m_0, m_1 \in \mathcal{M}$ of its choosing, and sends them to the challenger.
2. The challenger samples a **uniform bit** $b \xleftarrow{\$} \{0, 1\}$ and computes the **challenge ciphertext**:

   $$
   c^* \leftarrow \mathsf{Enc}(pk, m_b).
   $$

3. The challenger sends $c^*$ to $\mathcal{A}$.

### Phase 3: Post-Challenge Decryption Queries

The adversary $\mathcal{A}$ may continue to submit ciphertext queries to the decryption oracle $\mathcal{O}_{\mathsf{Dec}}(sk, \cdot)$. For each query $c_i$, the challenger returns $\mathsf{Dec}(sk, c_i)$, **with the following restriction**: $\mathcal{A}$ is **not allowed** to query the decryption oracle on the challenge ciphertext $c^*$ itself. (Other queries, including any ciphertexts derived from $c^*$ by bit-flipping, are permitted.)

This restriction is what distinguishes IND-CCA from IND-CPA: in IND-CPA, the adversary receives $c^*$ but has **no access to any decryption oracle at all**. In IND-CCA, the adversary retains decryption oracle access throughout, reflecting the far stronger adversarial capability.

### Game Output and Adversary's Win Condition

The adversary $\mathcal{A}$ outputs a **guess bit** $b' \in \{0, 1\}$. $\mathcal{A}$ **wins** the game if $b' = b$.

The **advantage** of $\mathcal{A}$ against the PKE scheme in the IND-CCA game is defined as:

$$
\mathbf{Adv}_{\Pi}^{\mathrm{ind-cca}}(\mathcal{A}) \;=\; \left| \Pr[b' = b] - \frac{1}{2} \right| \;=\; \frac{1}{2} \left| \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \right|.
$$

Equivalently, using the standard convention:

$$
\mathbf{Adv}_{\Pi}^{\mathrm{ind-cca}}(\mathcal{A}) \;=\; \frac{1}{2} \Big( \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \Big)
$$

and the absolute-value formulation captures that a good adversary should be able to distinguish $b = 0$ from $b = 1$ with non-negligible bias in either direction.

---

## 2. $(q_d, t, \epsilon)$-Security

A PKE scheme $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ is said to be **$(q_d, t, \epsilon)$-secure under IND-CCA** if for **every** probabilistic polynomial-time adversary $\mathcal{A}$ that:

- runs in **at most time $t$** (wall-clock time including all oracle interactions),
- makes at most **$q_d$ decryption oracle queries** across both Phase 1 and Phase 3,

the following holds:

$$
\mathbf{Adv}_{\Pi}^{\mathrm{ind-cca}}(\mathcal{A}) \;\leq\; \epsilon.
$$

In words: no computationally bounded adversary making at most $q_d$ decryption queries can distinguish, with advantage better than $\epsilon$, which of two chosen messages was encrypted under the public key.

Typically, $\epsilon$ is required to be a **negligible function** in the security parameter $\lambda$, i.e., $\epsilon(\lambda) \leq \mathrm{negl}(\lambda)$, where a function is negligible if for every positive polynomial $p(\cdot)$, there exists $N$ such that for all $\lambda > N$, $\mathrm{negl}(\lambda) < 1/p(\lambda)$. The parameters $q_d$ and $t$ are typically polynomial in $\lambda$.

---

## 3. Why IND-CCA Security Is Important in Practice

IND-CPA security (indistinguishability under chosen-plaintext attack) is necessary but **insufficient** for secure real-world deployment of public key encryption. IND-CCA is the gold standard for the following reasons:

### 3.1 Adaptive Chosen-Ciphertext Attacks Are Realistic

In many systems, an attacker can interact with a decryption oracle. For example:

- In **TLS**, a server decrypts incoming client messages (Finished messages use keys derived from a symmetric secret, but the initial key exchange uses RSA or Diffie-Hellman). An attacker who can observe the server's response (accepted vs. rejected) effectively has a decryption oracle.
- In **email encryption** (e.g., PGP/SMIME), an attacker may submit crafted ciphertexts and observe whether decryption succeeds or fails.
- In **digital signature systems** with related keys or key-update mechanisms, adaptive queries are natural.

A classic and devastating example is **Bleichenbacher's attack** (1998) on RSA PKCS#1 v1.5 padding, which allowed an attacker to decrypt arbitrarily large messages by querying an oracle that reported whether a decrypted ciphertext had valid PKCS#1 padding. This attack was used to compromise real-world systems including the OpenSSL library and Microsoft's SChannel. IND-CCA-secure encryption (e.g., RSA-OAEP) was designed to prevent exactly this class of attacks.

### 3.2 Active Attacks Can Transform Ciphertexts

Many encryption schemes are **malleable**: an attacker can transform a ciphertext $c = \mathsf{Enc}(pk, m)$ into another ciphertext $c'$ that decrypts to a related message $m' = f(m)$, without knowing $m$ or $sk$. For example:

- **RSA textbook encryption** is multiplicatively homomorphic: given $c = m^e \bmod N$, an attacker can compute $c' = c \cdot 2^e \bmod N = (2m)^e \bmod N$, which decrypts to $2m$.
- If an attacker can observe whether $c'$ was decrypted successfully (a "padding oracle"), they can iteratively recover the entire plaintext.

A scheme that is IND-CPA secure may still be malleable and thus vulnerable to adaptive chosen-ciphertext attacks. IND-CCA security **implies non-malleability** (formally, NM-CCA, non-malleability under chosen-ciphertext attack), which means an adversary cannot produce a new ciphertext $c' \neq c^*$ that decrypts to a message related to the challenge plaintext.

### 3.3 Padding Oracle and Side-Channel Vulnerabilities

Practical encryption implementations often leak information through error messages, timing differences, or cache behavior. Without IND-CCA security, these leaks can be exploited as oracles. IND-CCA-secure constructions (e.g., RSA-OAEP, ECIES, hybrid schemes with AES-GCM + authenticated KEM) are designed to be **ciphertext-authenticated**, so that any tampered ciphertext is rejected without leaking useful information about the plaintext or key.

### 3.4 Defense in Depth

IND-CCA is a **minimal security requirement** for any PKE scheme deployed in a system where an attacker might influence ciphertext processing. If a scheme only provides IND-CPA security, system designers must take additional care to ensure no decryption oracle is accessible to unauthenticated attackers — a difficult guarantee to maintain across complex systems (web servers, databases, email clients, TLS stacks, etc.).

In summary, IND-CCA security ensures that **even an adversary with full access to a decryption oracle** (except for the challenge ciphertext itself) cannot learn any information about which of two chosen messages was encrypted. This is the appropriate security notion for any PKE scheme used in practice, as real-world attackers are active, adaptive, and well-resourced.
