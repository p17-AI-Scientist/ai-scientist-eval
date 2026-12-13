# Problem 3 – Question B

**Indistinguishability under Chosen‑Ciphertext Attack (IND‑CCA)**

---
### Security game
The IND‑CCA security notion is defined via an interactive game between a *challenger* \(\mathcal{C}\) and an *adversary* \(\mathcal{A}\).  The public‑key encryption scheme is the triple \((\mathrm{KGen},\mathrm{Enc},\mathrm{Dec})\).

1. **Setup**
   - The challenger runs \( (\mathsf{pk},\mathsf{sk}) \leftarrow \mathrm{KGen}(1^{\lambda}) \) where \(\lambda\) is the security parameter.
   - The public key \(\mathsf{pk}\) is given to the adversary; the secret key \(\mathsf{sk}\) is kept hidden.

2. **Phase 1 – Adaptive Decryption Queries**
   - The adversary may query a *decryption oracle* up to a total of \(q_d\) times.  For each query it supplies a ciphertext \(c\) and receives \(\mathrm{Dec}_{\mathsf{sk}}(c)\) (or \(\bot\) if the ciphertext is malformed).  The restriction is that the adversary is **not allowed** to ask the oracle to decrypt the *challenge ciphertext* that will be issued later (this rule is enforced by the game, not by the adversary).

3. **Challenge**
   - The adversary outputs two equal‑length messages \(m_0,m_1 \in \mathcal{M}\) (the message space).
   - The challenger flips a fair bit \(b \in \{0,1\}\) and computes the *challenge ciphertext* \(c^* \gets \mathrm{Enc}_{\mathsf{pk}}(m_b)\).
   - The ciphertext \(c^*\) is sent to the adversary.

4. **Phase 2 – Continued Decryption Queries**
   - The adversary may continue to query the decryption oracle (again respecting the total bound \(q_d\)) on any ciphertext *except* \(c^*\).  The oracle answers as before.

5. **Guess**
   - Finally, the adversary outputs a guess \(b' \in \{0,1\}\) for the hidden bit.

The **advantage** of \(\mathcal{A}\) in this game is
\[
\mathrm{Adv}^{\mathrm{IND-CCA}}_{\mathcal{A}}(\lambda) \,=\, \big|\Pr[ b' = b ] - \tfrac{1}{2}\big|,
\]
where the probability is taken over the randomness of the key generation, encryption, the coin flip \(b\), and any internal randomness used by \(\mathcal{A}\).

---
### \((q_d, t, \epsilon)\)-security
A PKE scheme is said to be **\((q_d, t, \epsilon)\)-IND‑CCA secure** if **every** probabilistic polynomial‑time adversary \(\mathcal{A}\) that
* runs in time at most \(t\) (measured in elementary operations on a RAM model), and
* makes at most \(q_d\) queries to the decryption oracle during the whole game
satisfies
\[
\mathrm{Adv}^{\mathrm{IND-CCA}}_{\mathcal{A}}(\lambda) \le \epsilon(\lambda).
\]
In other words, no efficient adversary with limited decryption capability can distinguish which of the two challenge messages was encrypted with probability noticeably better than random guessing.  The function \(\epsilon\) is required to be *negligible* in the security parameter \(\lambda\) for a scheme that is considered secure.

---
### Why IND‑CCA matters in practice
1. **Robustness against active attacks** – In many realistic environments an attacker can obtain ciphertexts and feed them to a decryption device (e.g., a server that decrypts incoming messages).  IND‑CCA guarantees that even if the attacker can adaptively request decryptions of *any* ciphertext other than the challenge, the ciphertext still hides the underlying plaintext.

2. **Prevention of malleability‑based exploits** – Schemes that are only IND‑CPA secure (indistinguishability under chosen‑plaintext attack) are often *malleable*: an adversary can transform a ciphertext into a related one and learn something about the plaintext from the decryption of the transformed ciphertext.  IND‑CCA eliminates this class of attacks; a classic example is the RSA PKCS#1 v1.5 padding oracle attack, which breaks IND‑CPA schemes but is thwarted when the scheme satisfies IND‑CCA.

3. **Composition safety** – Cryptographic protocols (e.g., hybrid encryption, key‑exchange, signatures combined with encryption) frequently compose multiple primitives.  IND‑CCA security is a strong enough guarantee that the encryption component can be safely used as a building block without leaking information when combined with other operations.

4. **Real‑world standards** – Modern standards (e.g., RSA‑OAEP, RSA‑PSS, ElGamal with a hash‑based proof, and lattice‑based schemes such as Kyber) are required to achieve IND‑CCA security because implementations are expected to resist adaptive chosen‑ciphertext attacks that arise from side‑channel or network‑level interactions.

---
**In summary**, IND‑CCA defines a game where an adversary with bounded decryption power must not be able to tell which of two messages was encrypted.  A scheme that is \((q_d, t, \epsilon)\)-secure limits the adversary’s advantage to a negligible \(\epsilon\) even when it runs for time \(t\) and asks up to \(q_d\) decryption queries.  This strong notion is essential for practical security, preventing adaptive attacks, malleability exploits, and ensuring safe composition of cryptographic protocols.
