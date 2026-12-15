# Answer to Question B

## IND‑CCA Security Game

Let \(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption scheme. The **indistinguishability under chosen‑ciphertext attack** (IND‑CCA) game is a two‑party interaction between a *challenger* \(\mathcal{C}\) and an *adversary* \(\mathcal{A}\). The game proceeds as follows (the security parameter is \(\lambda\)).

1. **Setup**
   - The challenger runs \((\mathsf{pk},\mathsf{sk}) \leftarrow \mathsf{KGen}(1^{\lambda})\) and gives the public key \(\mathsf{pk}\) to \(\mathcal{A}\).

2. **Phase 1 – Decryption Queries**
   - \(\mathcal{A}\) is allowed to query a *decryption oracle* \(\mathcal{O}_D\) on any ciphertext \(c\) of its choice. The oracle returns \(\mathsf{Dec}(\mathsf{sk},c)\).
   - The adversary may make at most \(q_d\) such queries (the parameter \(q_d\) will appear in the security definition).

3. **Challenge**
   - \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1 \in \mathcal{M}\).
   - The challenger samples a random bit \(b \leftarrow \{0,1\}\) and computes the *challenge ciphertext*
     \[c^* \gets \mathsf{Enc}(\mathsf{pk}, m_b).\]
   - The ciphertext \(c^*\) is sent to \(\mathcal{A}\).

4. **Phase 2 – Decryption Queries (Adaptive)**
   - \(\mathcal{A}\) may continue to query the decryption oracle on any ciphertext **except** the challenge ciphertext \(c^*\). Again the total number of queries over both phases must be ≤ \(q_d\).

5. **Guess**
   - Finally, \(\mathcal{A}\) outputs a bit \(b'\).

The adversary **wins** the game if \(b' = b\). Its *advantage* is defined as
\[
\operatorname{Adv}^{\mathsf{IND	ext{-}CCA}}_{\Pi}(\mathcal{A}) 
   = \big|\Pr[b' = b] - 1/2\big|.
\]
The probability is over the randomness of the key generation, the encryption of the challenge, and the internal randomness of \(\mathcal{A}\).

### $(q_d, t, \epsilon)$‑IND‑CCA Security

We say that \(\Pi\) is **$(q_d, t, \epsilon)$‑secure** under IND‑CCA if for **every** adversary \(\mathcal{A}\) that
* runs in time at most \(t\) (including the time spent on oracle queries), and
* makes at most \(q_d\) decryption‑oracle queries,
the following holds:

\[
\operatorname{Adv}^{\mathsf{IND	ext{-}CCA}}_{\Pi}(\mathcal{A}) \le \epsilon.
\]
In other words, any feasible adversary limited to \(q_d\) decryption queries and running within time \(t\) cannot distinguish the encryption of \(m_0\) from that of \(m_1\) with advantage larger than \(\epsilon\).  When \(\epsilon\) is a negligible function of the security parameter \(\lambda\), the scheme is said to be *IND‑CCA secure*.

## Why IND‑CCA is Important in Practice

1. **Robustness against active attacks** – In real‑world protocols an attacker often sees ciphertexts and may be able to submit crafted ciphertexts to a decryption device (e.g., a server that decrypts incoming messages). IND‑CCA guarantees that even with such adaptive decryption capabilities the attacker cannot learn any information about the underlying plaintexts.

2. **Prevention of malleability** – A scheme that is only IND‑CPA (chosen‑plaintext) secure may be *malleable*: given a ciphertext \(c\) the adversary can compute a related ciphertext \(c'\) whose plaintext is a known function of the original plaintext. Many attacks (e.g., padding‑oracle attacks on RSA‑OAEP) exploit this property. IND‑CCA security eliminates non‑trivial malleability, which is essential for composing encryption with other primitives (e.g., digital signatures, key‑exchange) in a secure way.

3. **Security of hybrid encryption** – Modern public‑key encryption is usually employed to encrypt a short symmetric key, which is then used with a symmetric‑key scheme. The overall construction is only as secure as the public‑key component; IND‑CCA ensures that an attacker cannot manipulate the encapsulated key to derive information about the symmetric ciphertexts.

4. **Compliance with standards** – Most cryptographic standards (e.g., PKCS#1 v2.2, RSA‑OAEP, RSA‑PSS) require IND‑CCA security. Implementations that fail this property are considered insecure and are rejected in security audits.

Hence, IND‑CCA is the de‑facto security benchmark for public‑key encryption schemes that are intended for deployment in adversarial environments.
