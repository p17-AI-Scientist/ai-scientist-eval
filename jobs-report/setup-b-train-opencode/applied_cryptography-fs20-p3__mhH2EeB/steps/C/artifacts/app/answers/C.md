# Problem 3C — Deterministic Encryption Cannot Be IND-CCA Secure

## Short Answer

A PKE scheme in which encryption is deterministic cannot achieve IND-CCA security because the adversary can **distinguish encryptions of two chosen messages with probability 1** simply by re-encrypting each candidate message and comparing with the challenge ciphertext. This trivial attack requires **no decryption queries at all** and works even against the weaker notion of IND-CPA.

## Rigorous Proof

Let $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ be a PKE scheme in which encryption is **deterministic**. By definition, for every public key $pk$ and every message $m \in \mathcal{M}$, the encryption algorithm satisfies:

$$
\mathsf{Enc}(pk, m) \text{ is a deterministic function of } pk \text{ and } m.
$$

That is, for any fixed $pk$ and $m$, running $\mathsf{Enc}(pk, m)$ always produces the **same** ciphertext.

### The IND-CCA Adversary

We construct a specific adversary $\mathcal{A}$ that breaks IND-CCA security with advantage $1/2$ (i.e., wins with probability $1$):

**Phase 1 (Setup):** $\mathcal{A}$ receives $pk$ from the challenger. No decryption queries are made.

**Phase 2 (Challenge):** $\mathcal{A}$ outputs any two distinct, equal-length messages $m_0 \neq m_1 \in \mathcal{M}$ and sends them to the challenger.

The challenger selects $b \xleftarrow{\$} \{0, 1\}$ and returns the challenge ciphertext:

$$
c^* = \mathsf{Enc}(pk, m_b).
$$

**Phase 3 (Post-challenge):** $\mathcal{A}$ makes no decryption queries (none are needed).

**Phase 4 (Guess):** $\mathcal{A}$ computes both possible challenge ciphertexts independently:

$$
c_0 = \mathsf{Enc}(pk, m_0) \quad \text{and} \quad c_1 = \mathsf{Enc}(pk, m_1).
$$

Because encryption is deterministic, if $b = 0$ then $c^* = c_0$ with probability $1$, and if $b = 1$ then $c^* = c_1$ with probability $1$.

$\mathcal{A}$ then simply checks which of $c_0, c_1$ equals $c^*$ and outputs:

$$
b' = \begin{cases}
0 & \text{if } c^* = c_0, \\
1 & \text{if } c^* = c_1.
\end{cases}
$$

### Analysis

Since encryption is deterministic and $m_0 \neq m_1$, the two encryptions $c_0$ and $c_1$ are distinct (otherwise the scheme would fail correctness, as two different messages would map to the same ciphertext, making decryption ambiguous). Therefore, exactly one of $c_0 = c^*$ or $c_1 = c^*$ holds. Hence:

$$
\Pr[\,b' = b\,] = 1.
$$

The adversary's advantage is therefore:

$$
\mathbf{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi, \mathcal{A}} \;=\; \bigl| \Pr[\,b' = b\,] - \tfrac{1}{2} \bigr| \;=\; \bigl| 1 - \tfrac{1}{2} \bigr| \;=\; \tfrac{1}{2}.
$$

Since $1/2$ is a **constant** (and certainly not a negligible function of the security parameter $\lambda$), $\Pi$ is **not** $(q_d, t, \epsilon)$-IND-CCA-secure for any negligible $\epsilon$, regardless of how large $q_d$ or $t$ are.

### Why This Attack Is So Powerful

This attack works because deterministic encryption leaks **exact equality information** about plaintexts. An adversary who observes a ciphertext can tell whether the underlying plaintext equals any message of their choosing. This is fundamentally incompatible with **semantic security** (IND-CPA), which requires that an adversary learn *nothing* about the plaintext beyond its length. The IND-CCA game subsumes IND-CPA (by allowing zero decryption queries), so deterministic encryption fails IND-CCA even without using the decryption oracle.

### Connection to Randomized Encryption

This result motivates why all secure PKE schemes must use **randomized encryption**. By incorporating fresh randomness for each encryption, the scheme ensures that $\mathsf{Enc}(pk, m)$ is a **randomized algorithm**: encrypting the same message $m$ twice under the same public key produces independent, uniformly distributed ciphertexts from the ciphertext space. This prevents the adversary from identifying the challenge ciphertext by re-encryption and is essential for achieving any meaningful indistinguishability guarantee.
