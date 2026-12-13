# Question B: IND-CCA Security for PKE Schemes

## 1. The IND-CCA Security Game

IND-CCA (Indistinguishability under Chosen Ciphertext Attack) security is defined via a game played between a **challenger** and an **adversary** $\mathcal{A}$. The adversary is modeled as a probabilistic polynomial-time (PPT) algorithm with oracle access. The game proceeds in four phases:

### Phase 0: Setup

1. The challenger runs the key generation algorithm $\text{KGen}(1^\lambda)$ to obtain a public/secret key pair $(\mathsf{pk}, \mathsf{sk})$.
2. The challenger gives the **public key** $\mathsf{pk}$ to $\mathcal{A}$, while keeping $\mathsf{sk}$ secret.

### Phase 1: Adaptive Chosen Ciphertext Queries (Pre-Challenge)

$\mathcal{A}$ may issue an arbitrary number of **decryption queries**. For each query $c_i \in \mathcal{C}$, the challenger computes $m_i = \text{Dec}(\mathsf{sk}, c_i)$ and returns $m_i$ to $\mathcal{A}$. The adversary may use the responses to tailor subsequent queries. All queries are recorded.

### Phase 2: Challenge (Encryption Oracle)

1. $\mathcal{A}$ submits two equal-length messages $m_0, m_1 \in \mathcal{M}$ of its choice to the challenger.
2. The challenger selects a uniformly random bit $b \in \{0, 1\}$, computes the **challenge ciphertext** $c^* = \text{Enc}(\mathsf{pk}, m_b)$, and sends $c^*$ to $\mathcal{A}$.
3. $\mathcal{A}$ may continue to issue decryption queries as in Phase 1, **subject to a critical restriction**: $\mathcal{A}$ is **forbidden** from querying $c^*$ itself. All other decryption queries are answered normally: the challenger returns $\text{Dec}(\mathsf{sk}, c_i)$ for each query $c_i \neq c^*$.

### Phase 3: Guess

$\mathcal{A}$ outputs a guess $b' \in \{0, 1\}$ for the challenge bit $b$.

### Winning Condition

The adversary **wins** the game if $b' = b$. Otherwise, the adversary loses.

---

## 2. Formal $(q_d, t, \epsilon)$-Security Definition

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is said to be **$(q_d, t, \epsilon)$-IND-CCA secure** if for every probabilistic polynomial-time adversary $\mathcal{A}$ running in time at most $t$ and making at most $q_d$ decryption oracle queries, the following advantage is bounded:

$$
\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) \;=\; \Big|\,\Pr[b' = b]\;-\;\tfrac{1}{2}\,\Big|\; \leq\; \epsilon
$$

More explicitly, the advantage is defined as:

$$
\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) \;=\; \Bigg|\,\Pr\Big[\begin{matrix}(\mathsf{pk}, \mathsf{sk}) \xleftarrow{\$} \text{KGen}(1^\lambda)\\ b \xleftarrow{\$} \{0,1\}\\ m_0, m_1 \xleftarrow{\mathcal{A}^{\text{Dec}_{\mathsf{sk}}}} \\ c^* = \text{Enc}(\mathsf{pk}, m_b)\\ b' \xleftarrow{\mathcal{A}^{\text{Dec}_{\mathsf{sk}}}}\end{matrix} b' = b\,\Bigg]\;-\;\tfrac{1}{2}\,\Bigg|
$$

where:

- **$q_d$** is the maximum number of decryption oracle queries the adversary is allowed to make (across both Phase 1 and Phase 2, with the restriction that $c^*$ is never queried). This captures the adversary's access to a chosen-ciphertext oracle.
- **$t$** is the maximum running time (computational complexity) of $\mathcal{A}$.
- **$\epsilon$** is the **advantage** of $\mathcal{A}$ — a negligible upper bound on how much better $\mathcal{A}$ performs compared to random guessing (which achieves advantage 0, i.e., $\Pr[b' = b] = \tfrac{1}{2}$).

Equivalently, the scheme is IND-CCA secure if for all PPT adversaries:

$$
\Pr[b' = b] \;\leq\; \tfrac{1}{2} + \epsilon
$$

where $\epsilon$ is a **negligible function** in the security parameter $\lambda$ (i.e., $\epsilon(\lambda) < 1/p(\lambda)$ for every polynomial $p$ and sufficiently large $\lambda$).

---

## 3. Why IND-CCA Security Matters in Practice

### 3.1 Passive Attacks Are Not Enough

IND-CPA (indistinguishability under chosen *plaintext* attack) security guarantees confidentiality against eavesdroppers who can only encrypt messages but not decrypt them. However, many real-world attacks exploit the **decryption capability** of the legitimate party — for example, when an attacker can trick a server into decrypting chosen ciphertexts. IND-CCA subsumes IND-CPA and protects against these more powerful attacks.

### 3.2 Padding Oracle Attacks

A famous practical vulnerability is the **padding oracle attack** (Vaudenay, 2002). When encrypting with modes like CBC, the server typically decrypts a ciphertext and returns different error messages depending on whether the padding is valid or invalid. Even though the attacker does not learn the plaintext directly, the server's responses act as a **decryption oracle**, leaking enough information to decrypt any ciphertext. IND-CCA security formally rules out this threat by allowing the adversary to query a decryption oracle in the security definition.

### 3.3 Textbook RSA Is Not IND-CCA Secure

Textbook RSA (raw exponentiation) is deterministic: encrypting the same message always produces the same ciphertext. This immediately breaks IND-CPA (and hence IND-CCA): the adversary simply encrypts its own test messages and compares. Even probabilistic variants must be carefully designed (e.g., RSA-OAEP) to achieve IND-CCA security. In practice, using an IND-CCA-secure scheme prevents such structural weaknesses from being exploitable.

### 3.4 Malleability

Without IND-CCA security, ciphertexts may be **malleable** — an attacker can modify a ciphertext $c$ to produce $c'$ such that $\text{Dec}(\mathsf{sk}, c')$ is meaningfully related to $\text{Dec}(\mathsf{sk}, c)$, even without knowing the plaintext. For example, in textbook RSA, multiplying a ciphertext by $2^e \bmod n$ yields a ciphertext that decrypts to $2 \cdot m \bmod n$. An attacker who can then query the decryption oracle can recover $m$. IND-CCA security guarantees **non-malleability**: no efficient adversary can produce a related but different valid ciphertext.

### 3.5 Real-World Consequences

IND-CCA security is critical in protocols such as:

- **TLS/HTTPS**: An attacker who can inject modified ciphertexts into a TLS session and observe the server's behavior (e.g., through error messages or timing side-channels) could potentially decrypt traffic.
- **Digital signatures and authenticated protocols**: If the underlying encryption is not IND-CCA, attacks on encryption can cascade into forgery or authorization bypass.
- **Cloud encryption services**: Users often rely on servers to decrypt data on their behalf; IND-CCA ensures that malicious queries to the decryption service cannot leak information about other users' data.

In summary, IND-CCA security is the **gold standard** for encryption security because it captures the most powerful realistic threat model: an adversary who can both choose plaintexts for encryption *and* choose ciphertexts for decryption (while the challenge ciphertext remains protected). Any scheme that is not IND-CCA secure may appear secure in isolation but become vulnerable when deployed in complex, interactive protocols.
