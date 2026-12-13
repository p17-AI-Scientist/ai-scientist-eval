# Problem 2 – Question A (4 points)

## Authenticated Encryption (AE)
An AE scheme consists of three PPT algorithms $(\mathsf{KeyGen},\,\mathsf{Enc},\,\mathsf{Dec})$:
- $\mathsf{KeyGen}(1^\lambda) \rightarrow k$ generates a secret key $k$ for security parameter $\lambda$.
- $\mathsf{Enc}_k(m) \rightarrow c$ encrypts a plaintext $m$ (and optional associated data) into a ciphertext $c$.
- $\mathsf{Dec}_k(c) \rightarrow m$ or $\bot$ decrypts, yielding the original message or a failure symbol.

An AE scheme is **secure** when it simultaneously satisfies:
1. **Indistinguishability under Chosen‑Plaintext Attack (IND‑CPA)** – confidentiality.
2. **Integrity of Ciphertexts (INT‑CTXT)** – authenticity.
Both are defined via games between a PPT adversary $\mathcal A$ and a challenger.

---

## 1. IND‑CPA security
### Game
1. Challenger runs $k \gets \mathsf{KeyGen}(1^\lambda)$.
2. $\mathcal A$ receives oracle access to $\mathsf{Enc}_k(\cdot)$ and may query any number of plaintexts.
3. After the query phase $\mathcal A$ outputs two equal‑length messages $(m_0,m_1)$.
4. Challenger chooses $b \gets \{0,1\}$ uniformly and returns the *challenge ciphertext* $c^* \gets \mathsf{Enc}_k(m_b)$.
5. $\mathcal A$ may continue to query the encryption oracle, with the restriction that it never asks for an encryption of $m_0$ or $m_1$ again.
6. Finally $\mathcal A$ outputs a guess $b'$.

### Advantage
The IND‑CPA advantage of $\mathcal A$ is
\[\mathrm{Adv}^{\mathrm{ind\_cpa}}_{\Pi}(\mathcal A) = \big|\Pr[ b' = b ] - 1/2\big|,\]
where the probability is over the random key, the challenger’s coin $b$, and any randomness of $\mathcal A$.

### Security requirement
An AE scheme $\Pi$ is IND‑CPA secure if for every PPT adversary $\mathcal A$ running in time $t$ and making at most $q$ encryption queries,\
\[\mathrm{Adv}^{\mathrm{ind\_cpa}}_{\Pi}(\mathcal A) \leq \varepsilon(t,q,\lambda),\]
where $\varepsilon$ is a negligible function of the security parameter $\lambda$ (i.e., it goes to $0$ faster than any inverse polynomial).

---

## 2. INT‑CTXT security (ciphertext integrity)
### Game
1. Challenger runs $k \gets \mathsf{KeyGen}(1^\lambda)$.
2. $\mathcal A$ receives oracle access to the **decryption** function $\mathsf{Dec}_k(\cdot)$.  The oracle returns $m$ if $c$ is a valid ciphertext and $\bot$ otherwise.
3. $\mathcal A$ may adaptively query the decryption oracle on any ciphertexts of its choice.
4. After the query phase $\mathcal A$ outputs a *forge* $c^{\mathrm{forge}}$.
5. The adversary **wins** iff $\mathsf{Dec}_k(c^{\mathrm{forge}}) \neq \bot$ **and** $c^{\mathrm{forge}}$ was never returned by the encryption oracle during the game (i.e., it is a *new* ciphertext).

### Advantage
The INT‑CTXT advantage of $\mathcal A$ is simply the winning probability:
\[\mathrm{Adv}^{\mathrm{int\_ctxt}}_{\Pi}(\mathcal A) = \Pr[ \mathcal A \text{ wins the game} ].\]

### Security requirement
$\Pi$ provides ciphertext integrity if for every PPT adversary $\mathcal A$ running in time $t$ and making at most $q$ decryption queries,
\[\mathrm{Adv}^{\mathrm{int\_ctxt}}_{\Pi}(\mathcal A) \leq \varepsilon'(t,q,\lambda),\]
where $\varepsilon'$ is negligible in $\lambda$.

---

## 3. Authenticated‑Encryption security
An AE scheme is **secure** when it is both IND‑CPA secure *and* INT‑CTXT secure. Formally, for any PPT adversary $\mathcal A$ that may combine both types of queries, the following holds for negligible functions $\varepsilon,\varepsilon'$:
\[\mathrm{Adv}^{\mathrm{ind\_cpa}}_{\Pi}(\mathcal A) + \mathrm{Adv}^{\mathrm{int\_ctxt}}_{\Pi}(\mathcal A) \leq \varepsilon(\lambda) + \varepsilon'(\lambda).\]
In other words, no efficient adversary can both distinguish encryptions of chosen messages and produce a valid, previously‑unseen ciphertext.

---

*The definitions above follow the standard game‑based formulations used in modern cryptography textbooks (e.g., Bellare, Rogaway, & Wagner, 2001). They capture confidentiality (IND‑CPA) and authenticity (INT‑CTXT) under polynomial‑time attacks, and their conjunction yields security for an authenticated‑encryption scheme.*