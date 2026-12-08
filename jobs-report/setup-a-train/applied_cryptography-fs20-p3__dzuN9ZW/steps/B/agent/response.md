

### Question B

**IND-CCA Security Game**
The indistinguishability under chosen ciphertext attack (IND-CCA) security of a PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is defined via a security experiment $\text{Exp}_\Pi^{\text{ind-cca}}(\mathcal{A})$ between a challenger $\mathcal{C}$ and a probabilistic polynomial-time (PPT) adversary $\mathcal{A}$:
1. **Setup:** $\mathcal{C}$ runs $(pk, sk) \leftarrow \text{KGen}(1^\lambda)$. $\mathcal{C}$ sends the public key $pk$ to $\mathcal{A}$ and retains $sk$.
2. **Phase 1 (Adaptive Decryption Queries):** $\mathcal{A}$ may issue any number of decryption queries $c_i$. For each query $c_i$, $\mathcal{C}$ computes $m_i \leftarrow \text{Dec}_{sk}(c_i)$ and returns $m_i$ to $\mathcal{A}$.
3. **Challenge:** $\mathcal{A}$ submits two plaintexts of equal length, $m_0, m_1 \in \mathcal{M}$. $\mathcal{C}$ chooses a random bit $b \xleftarrow{\$} \{0,1\}$, computes the challenge ciphertext $c^* \leftarrow \text{Enc}_{pk}(m_b)$, and sends $c^*$ to $\mathcal{A}$.
4. **Phase 2:** $\mathcal{A}$ continues to query the decryption oracle on any ciphertext $c_j \neq c^*$. $\mathcal{C}$ returns $\text{Dec}_{sk}(c_j)$ for each query. Querying $c^*$ directly is strictly forbidden.
5. **Guess:** $\mathcal{A}$ outputs a bit $b'$. $\mathcal{A}$ wins if $b' = b$. The experiment outputs $1$ if $\mathcal{A}$ wins, and $0$ otherwise.

**$(q_d, t, \epsilon)$-Security Definition**
A PKE scheme $\Pi$ is said to be $(q_d, t, \epsilon)$-secure under IND-CCA if for every PPT adversary $\mathcal{A}$ with running time bounded by $t$ and restricted to at most $q_d$ total decryption queries (across Phase 1 and Phase 2), the adversary's advantage satisfies:
$$
\text{Adv}_\Pi^{\text{ind-cca}}(\mathcal{A}) = \left| \Pr\left[ \text{Exp}_\Pi^{\text{ind-cca}}(\mathcal{A}) = 1 \right] - \frac{1}{2} \right| \le \epsilon.
$$
Here, $q_d$ bounds the adaptive oracle access, $t$ bounds the computational complexity, and $\epsilon$ is a negligible function (or a small concrete bound). The condition ensures that no efficient adversary can distinguish the encryption of $m_0$ from $m_1$ with probability significantly better than random guessing, even when granted active decryption oracle access prior to and after the challenge.

**Practical Importance**
IND-CCA security is essential in practice for three main reasons:
1. **Defense Against Adaptive Attacks:** Real-world systems often leak plaintext information indirectly through implementation flaws, side-channel timings, or protocol-level feedback (e.g., distinguishing valid from invalid ciphertexts via error messages). IND-CCA formally accounts for this by granting the adversary a decryption oracle, guaranteeing that active ciphertext manipulation yields no useful information about the challenge plaintext.
2. **Prevention of Malleability:** Basic schemes like textbook RSA are malleable: an attacker can algebraically modify a ciphertext $c$ to produce $c'$ such that $\text{Dec}(c')$ is predictably related to $\text{Dec}(c)$. IND-CCA implies non-malleability, ensuring that any modification to a ciphertext results in an independent plaintext (or deterministic decryption failure), thereby neutralizing algebraic and bit-flipping attacks.
3. **Secure Protocol Composition:** Encryption is rarely used in isolation; it is embedded in interactive protocols (TLS, SSH, secure messaging). If a scheme only satisfies IND-CPA, an attacker can exploit protocol interactions to mount CCA attacks (e.g., by tricking a server into decrypting a modified version of a challenge ciphertext). IND-CCA ensures the primitive remains secure when composed within adversarially-controlled, multi-round environments, providing robust guarantees for deployed cryptographic infrastructure.