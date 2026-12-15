# Problem 3 – Applied Cryptography

## Question B (4 points)

**IND‑CCA security (indistinguishability under chosen‑ciphertext attack).**

---

### The IND‑CCA security game

The game is played between a *challenger* **C** and an *adversary* **A**.  All algorithms are probabilistic polynomial‑time unless otherwise noted.

1. **Setup.**
   - The challenger runs the key‑generation algorithm of the public‑key encryption scheme:\
     \[(\mathsf{pk},\mathsf{sk}) \gets \mathsf{KGen}(\lambda)\]
   - The public key \(\mathsf{pk}\) is given to **A**; the secret key \(\mathsf{sk}\) is kept secret.

2. **Pre‑challenge phase.**
   - **A** may query two oracles:
     * **Encryption oracle** \(\mathcal{E}(\cdot)\): on input a message \(m\in\mathcal{M}\) the challenger returns \(c = \mathsf{Enc}_{\mathsf{pk}}(m)\).
     * **Decryption oracle** \(\mathcal{D}(\cdot)\): on input a ciphertext \(c\) the challenger returns \(\mathsf{Dec}_{\mathsf{sk}}(c)\).
   - **A** is allowed at most \(q_E\) encryption queries and \(q_D\) decryption queries in this phase.  (For the definition below we only bound the *post‑challenge* decryption queries, denoted \(q_d\); the pre‑challenge queries are unrestricted but must be polynomial in \(\lambda\).)

3. **Challenge.**
   - **A** outputs two equal‑length challenge messages \(m_0, m_1 \in \mathcal{M}\).
   - The challenger samples a random bit \(b \gets \{0,1\}\) and computes the challenge ciphertext
     \[c^* \gets \mathsf{Enc}_{\mathsf{pk}}(m_b).\]
   - The ciphertext \(c^*\) is sent to **A**.  **A** is **not** allowed to query the decryption oracle on \(c^*\) (or on any ciphertext that is trivially related to it, e.g. a ciphertext that decrypts to the same plaintext).  This restriction is enforced by aborting the game if the adversary makes such a query.

4. **Post‑challenge phase.**
   - **A** may continue to query the encryption oracle (optional) and may query the decryption oracle on any ciphertext **except** \(c^*\) (and any ciphertext that the challenger deems a trivial modification of \(c^*\)).
   - The number of *allowed* decryption queries after the challenge is bounded by \(q_d\).

5. **Guess.**
   - Finally, **A** outputs a bit \(b'\).
   - The adversary *wins* the game if \(b' = b\).

The advantage of **A** in this game is defined as
\[
\mathrm{Adv}^{\text{ind‑cca}}_{\mathcal{E}}(A) = \big|\Pr[\text{A wins}] - 1/2\big|,
\]
where the probability is over the randomness of \(\mathsf{KGen}\), the encryption algorithm, and the internal randomness of the adversary.

---

### $(q_d, t, \epsilon)$‑security definition

Let \(\mathcal{E}= (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption scheme.  We say that \(\mathcal{E}\) is **$(q_d, t, \epsilon)$‑IND‑CCA‑secure** if for **every** probabilistic polynomial‑time adversary \(A\) that:

* runs in time at most \(t\),
* makes at most \(q_d\) decryption queries **after** the challenge (the total number of encryption queries is unrestricted but must be polynomial in \(\lambda\)),

the following holds:
\[
\mathrm{Adv}^{\text{ind‑cca}}_{\mathcal{E}}(A) \le \epsilon.
\]
In words: no adversary that respects the time bound \(t\) and the post‑challenge decryption‑query bound \(q_d\) can distinguish the encryption of \(m_0\) from the encryption of \(m_1\) with advantage larger than the negligible function \(\epsilon(\lambda)\).

When we write “the scheme is *IND‑CCA‑secure*” without explicit parameters, we implicitly mean that for every polynomial \(q_d\) and every polynomial time bound \(t\) there exists a negligible \(\epsilon(\lambda)\) satisfying the definition.

---

### Why IND‑CCA security matters in practice

1. **Adaptive chosen‑ciphertext attacks occur in real protocols.**
   Many practical systems (e.g., TLS, PGP, hybrid encryption) expose decryption oracles to honest users: a receiver decrypts any ciphertext it receives.  An attacker can therefore gather decryption answers on ciphertexts of its own choosing *after* seeing a challenge ciphertext.  IND‑CCA captures precisely this strongest realistic attack model.

2. **Prevents malleability and message‑recovery attacks.**
   A scheme that is only IND‑CPA‑secure (chosen‑plaintext) may be *malleable*: from a ciphertext \(c\) an adversary can construct a related ciphertext \(c'\) whose plaintext is a predictable transformation of the original (e.g., RSA without padding).  By allowing decryption of such related ciphertexts, an IND‑CCA adversary can recover the original plaintext, breaking confidentiality.  IND‑CCA security eliminates this class of attacks.

3. **Composability.**
   In a larger protocol a PKE scheme is often used as a building block (e.g., to encrypt a symmetric key).  IND‑CCA guarantees that even if the surrounding protocol inadvertently gives the attacker a decryption oracle (through error messages, padding‑oracle leaks, etc.), the confidentiality of the encrypted key remains intact.  This property is essential for *composable* security proofs.

4. **Real‑world standards.**
   Modern standards (e.g., RSA‑OAEP, RSA‑PSS, ElGamal with CCA‑secure padding, hybrid schemes such as KEM‑DEM constructions) are required to achieve IND‑CCA.  Deploying a scheme lacking this guarantee can lead to practical attacks such as the *Bleichenbacher* padding oracle attack on RSA‑PKCS#1 v1.5.

In summary, IND‑CCA is the strongest standard notion of confidentiality for public‑key encryption.  It models the most powerful realistic adversary, ensures resistance against malleability and oracle‑based attacks, and therefore provides the assurance needed for secure deployment of encryption in actual systems.
