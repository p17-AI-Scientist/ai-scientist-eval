# Question C: Deterministic Encryption Cannot Be IND-CCA Secure

## Claim

A public key encryption (PKE) scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ in which the encryption algorithm $\text{Enc}$ is **deterministic** cannot be IND-CCA secure.

## Proof

We prove this by constructing an explicit adversary $\mathcal{A}$ that breaks IND-CCA security with advantage $1$ (i.e., with probability $1$).

### The Adversary's Strategy

Let $\mathcal{A}$ be an adversary that proceeds as follows:

**Phase 1 (Pre-Challenge):** $\mathcal{A}$ receives the public key $pk$ from the challenger. $\mathcal{A}$ makes **zero** decryption queries (though this phase is not restricted, no queries are needed).

**Phase 2 (Challenge):** $\mathcal{A}$ chooses two **distinct** messages $m_0, m_1 \in \mathcal{M}$ of equal length, and submits them to the challenger. (This is always possible as long as the message space $|\mathcal{M}| \geq 2$, which is a minimal requirement for any meaningful encryption scheme.)

The challenger selects a random bit $b \xleftarrow{\$} \{0, 1\}$ and returns the challenge ciphertext $c^* = \text{Enc}_{pk}(m_b)$.

**Phase 3 (Post-Challenge):** $\mathcal{A}$ computes $c_0 = \text{Enc}_{pk}(m_0)$ — that is, it re-encrypts $m_0$ on its own, using the public key.

Since $\text{Enc}$ is **deterministic**, encrypting the same message $m_0$ under the same public key $pk$ always produces the same ciphertext. Therefore:

$$
c_0 = \text{Enc}_{pk}(m_0) = c^* \quad \text{if and only if} \quad m_b = m_0, \text{ i.e., } b = 0
$$

$\mathcal{A}$ now compares $c_0$ with $c^*$:

- If $c_0 = c^*$, then $\mathcal{A}$ outputs $b' = 0$.
- If $c_0 \neq c^*$, then $\mathcal{A}$ outputs $b' = 1$.

**Final Step:** $\mathcal{A}$ outputs its guess $b'$.

### Why This Attack Succeeds

We verify the two possible cases:

- **Case $b = 0$:** The challenger encrypted $m_0$, so $c^* = \text{Enc}_{pk}(m_0)$. By determinism, $\mathcal{A}$'s computation yields $c_0 = \text{Enc}_{pk}(m_0) = c^*$. Thus $\mathcal{A}$ outputs $b' = 0 = b$, and wins.

- **Case $b = 1$:** The challenger encrypted $m_1$, so $c^* = \text{Enc}_{pk}(m_1)$. Since $m_0 \neq m_1$ and $\text{Enc}$ is deterministic, $c^* = \text{Enc}_{pk}(m_1) \neq \text{Enc}_{pk}(m_0) = c_0$. Thus $\mathcal{A}$ outputs $b' = 1 = b$, and wins.

In both cases, $\mathcal{A}$ outputs the correct bit $b$ with **probability 1**.

### Advantage of the Adversary

The advantage of $\mathcal{A}$ is:

$$
\text{Adv}^{\text{ind-cca}}_{\Pi}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}
$$

Since $1/2$ is a constant that is **not negligible** in the security parameter $\lambda$, the scheme is not IND-CCA secure.

## Why the Attack Does Not Violate IND-CCA Rules

One might worry that the attack violates the IND-CCA restriction that the adversary cannot query the challenge ciphertext $c^*$ for decryption. However, $\mathcal{A}$ **never calls the decryption oracle at all**. The adversary uses only:

1. The public key $pk$ (given by the challenger), which allows anyone to encrypt.
2. The deterministic nature of $\text{Enc}$, which allows the adversary to reproduce the challenge ciphertext for the message $m_0$ independently.
3. A simple equality comparison between two ciphertexts.

None of these actions are restricted by the IND-CCA game. The adversary never needs to ask the challenger to decrypt any ciphertext.

## Conclusion

Because determinism allows the adversary to re-encrypt its own challenge candidate and compare it with the actual challenge ciphertext, **any deterministic PKE scheme is trivially broken** by the IND-CCA adversary. This is why all practical PKE schemes (including RSA with proper padding like OAEP, ElGamal, and others) use **probabilistic encryption** — introducing randomness ensures that encrypting the same message produces different ciphertexts each time, preventing this replay-and-compare attack.
