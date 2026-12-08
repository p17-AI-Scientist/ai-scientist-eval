

# Question A: Security Definitions for Authenticated Encryption

Let $\Pi = (\mathcal{K}, \mathcal{E}, \mathcal{D})$ denote an Authenticated Encryption (AE) scheme, where $\mathcal{K}$ is the key generation algorithm, $\mathcal{E}$ is the encryption algorithm, and $\mathcal{D}$ is the deterministic decryption algorithm. We assume a security parameter $\lambda$. Adversaries are probabilistic polynomial-time (PPT) algorithms unless otherwise stated.

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

**IND-CPA Game:** The game $\text{Game}_{\Pi, \mathcal{A}}^{\text{ind-cpa}}$ between a challenger and an adversary $\mathcal{A}$ proceeds as follows:
1. The challenger generates a key $k \leftarrow \mathcal{K}(1^\lambda)$.
2. A secret bit $b \xleftarrow{\$} \{0, 1\}$ is chosen uniformly at random.
3. $\mathcal{A}$ is given access to a **left-or-right encryption oracle** $\mathcal{E}_{k, b}(\cdot, \cdot)$ that operates as follows:
   - On input a pair of equal-length messages $(m_0, m_1)$, the oracle returns $c \leftarrow \mathcal{E}_k(m_b)$.
   - $\mathcal{A}$ may submit polynomially many queries to this oracle.
4. $\mathcal{A}$ outputs a guess $b' \in \{0, 1\}$.
5. $\mathcal{A}$ wins if $b' = b$.

**Advantage:** The IND-CPA advantage of $\mathcal{A}$ against $\Pi$ is defined as:
\[
\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr\left[b' = b\right] - \frac{1}{2} \right|
\]
where the probability is taken over the randomness of key generation, the choice of $b$, and the internal coins of $\mathcal{A}$.

## 2. INT-CTXT Security (Integrity of Ciphertexts)

**INT-CTXT Game:** The game $\text{Game}_{\Pi, \mathcal{A}}^{\text{int-ctxt}}$ between a challenger and an adversary $\mathcal{A}$ proceeds as follows:
1. The challenger generates a key $k \leftarrow \mathcal{K}(1^\lambda)$.
2. $\mathcal{A}$ is given access to a **standard encryption oracle** $\mathcal{E}_k(\cdot)$ that returns $\mathcal{E}_k(m)$ on input any message $m$ of $\mathcal{A}$'s choice.
3. $\mathcal{A}$ may submit polynomially many queries to this oracle and keeps a record of all ciphertexts $c$ returned by the oracle (denoted $\mathcal{C}_{\text{out}}$).
4. $\mathcal{A}$ outputs a pair $(m^*, c^*)$.
5. $\mathcal{A}$ wins if:
   - $\mathcal{D}_k(c^*) = m^* \neq \bot$ (the ciphertext is valid and decrypts correctly), **and**
   - $c^* \notin \mathcal{C}_{\text{out}}$ (the ciphertext is *fresh*, i.e., not previously returned by the encryption oracle).

**Advantage:** The INT-CTXT advantage of $\mathcal{A}$ against $\Pi$ is defined as:
\[
\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = \Pr\left[\mathcal{A} \text{ wins the INT-CTXT game}\right]
\]

## 3. Security of an AE Scheme in Terms of Adversary Resources

An AE scheme $\Pi$ is considered **secure** if it simultaneously satisfies both IND-CPA and INT-CTXT security. Formally, security is quantified by bounding the advantages of all adversaries in terms of the computational and query resources they consume.

Let the resources consumed by an adversary $\mathcal{A}$ be parameterized as:
- $t$: running time (including all oracle interactions),
- $q_{\mathcal{E}}$: total number of encryption oracle queries,
- $\sigma$: total length (in bits) of all messages submitted to the encryption oracle.

$\Pi$ is **secure** if for all PPT adversaries $\mathcal{A}$, the advantages satisfy:
\[
\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) \leq \text{negl}(\lambda) \quad \text{and} \quad \text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) \leq \text{negl}(\lambda)
\]
where $\text{negl}(\lambda)$ denotes a negligible function in the security parameter $\lambda$, and the negligibility is uniform over all adversaries running in time $t(\lambda)$, making at most $q_{\mathcal{E}}(\lambda)$ queries, and submitting at most $\sigma(\lambda)$ bits of plaintext. In practice, this means that no efficient adversary can distinguish encrypted messages with probability significantly better than random guessing, nor can it forge a valid new ciphertext with non-negligible probability, regardless of the polynomial number of encryption operations it is permitted to observe.