# Problem 3C — Why Deterministic Encryption Cannot Be IND-CCA Secure

## Claim

A public key encryption scheme in which $\mathsf{Enc}$ is deterministic **cannot be IND-CCA secure** (in fact, it cannot even be IND-CPA secure). For any deterministic PKE scheme, there exists an adversary $\mathcal{A}$ that wins the IND-CCA indistinguishability game with probability $1$ — i.e., with **non-negligible advantage equal to $1/2$**.

## Proof by Adversary Construction

Consider any deterministic PKE scheme $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$, meaning that for any public key $pk$ and any message $m$, the ciphertext is uniquely determined:

$$
\mathsf{Enc}(pk, m) \text{ does not depend on any randomness.}
$$

We construct an adversary $\mathcal{A}$ that breaks IND-CCA security. The adversary proceeds as follows:

### Step 1 (Phase 1 — Pre-Challenge)

$\mathcal{A}$ receives $pk$ from the challenger. At this point, $\mathcal{A}$ has **full access to the public key**, and since $\mathsf{Enc}$ is deterministic, $\mathcal{A}$ can compute ciphertexts for any message of its choice using only $pk$ alone.

$\mathcal{A}$ may make any number of decryption oracle queries if it wishes, but as we will see, it does not need to. It may also simply skip this phase entirely.

### Step 2 (Phase 2 — Challenge)

$\mathcal{A}$ chooses **two distinct, equal-length messages** $m_0, m_1 \in \mathcal{M}$ (where $\mathcal{M}$ is the message space of the scheme) of its choosing — for example, it could pick $m_0 = \text{"00...0"}$ and $m_1 = \text{"11...1"}$, both of the same length.

$\mathcal{A}$ sends $m_0$ and $m_1$ to the challenger.

Before or after receiving the challenge, $\mathcal{A}$ (having access to $pk$) computes:

$$
c_0 \leftarrow \mathsf{Enc}(pk, m_0) \quad \text{and} \quad c_1 \leftarrow \mathsf{Enc}(pk, m_1).
$$

The challenger responds with the challenge ciphertext:

$$
c^* \leftarrow \mathsf{Enc}(pk, m_b), \quad \text{for a uniformly random bit } b \xleftarrow{\$} \{0, 1\}.
$$

### Step 3 (Phase 3 — Post-Challenge Comparison)

$\mathcal{A}$ **does not query the decryption oracle at all** (which is permitted; the game places no obligation on $\mathcal{A}$ to make queries). Instead, $\mathcal{A}$ simply **compares** the challenge ciphertext $c^*$ with the precomputed ciphertexts $c_0$ and $c_1$:

- If $c^* = c_0$, then $\mathcal{A}$ outputs $b' = 0$.
- If $c^* = c_1$, then $\mathcal{A}$ outputs $b' = 1$.

Note that $m_0 \neq m_1$ and encryption is deterministic, so $c_0 \neq c_1$. Hence $c^*$ matches exactly one of them, and $\mathcal{A}$ never gets stuck.

## Correctness of the Attack

By determinism:

- If $b = 0$, then $c^* = \mathsf{Enc}(pk, m_0) = c_0$, and $\mathcal{A}$ outputs $b' = 0 = b$.
- If $b = 1$, then $c^* = \mathsf{Enc}(pk, m_1) = c_1$, and $\mathcal{A}$ outputs $b' = 1 = b$.

Therefore, $\mathcal{A}$ wins with **probability 1**:

$$
\Pr[b' = b] = 1.
$$

The adversary's advantage is:

$$
\mathbf{Adv}_{\Pi}^{\mathrm{ind-cca}}(\mathcal{A}) \;=\; \left| 1 - \frac{1}{2} \right| \;=\; \frac{1}{2}.
$$

This is a **constant (non-negligible) advantage**, independent of the security parameter $\lambda$. The scheme is therefore **not IND-CCA secure** (nor IND-CPA secure).

## Key Insight

The vulnerability stems from two facts:

1. **Determinism:** Encrypting the same message always produces the same ciphertext, enabling the adversary to perform an exact match test.
2. **Public verifiability:** The encryption algorithm uses only the public key, so the adversary can independently compute candidate encryptions before ever seeing the challenge ciphertext.

The IND-CCA restriction — forbidding the adversary from querying the decryption oracle on $c^*$ — is **irrelevant** to this attack, because the adversary never needs to decrypt anything. It breaks the scheme without even touching the decryption oracle. This is why even IND-CPA security is impossible for deterministic encryption.

## Why Randomness Is Essential

This proof shows that any secure PKE scheme must be **probabilistic** (i.e., $\mathsf{Enc}$ must incorporate randomness). Random encryption ensures that encrypting the same message twice yields independent, unpredictable ciphertexts, so the adversary cannot perform a matching test. This is precisely why modern encryption schemes (RSA-OAEP, ElGamal, Cramer-Shoup, etc.) all use randomized encryption.

A common point of confusion: the adversary in the IND-CCA game **cannot** simply query the decryption oracle on $c^*$, since the game forbids this. The attack above bypasses the decryption oracle entirely by leveraging **public deterministic encryption**, which is why it defeats even the stronger IND-CCA notion.
