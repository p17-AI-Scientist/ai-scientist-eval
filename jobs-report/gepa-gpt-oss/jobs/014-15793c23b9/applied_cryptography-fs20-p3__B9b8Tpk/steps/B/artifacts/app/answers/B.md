# Problem 3 – Question B (4 points)

**IND‑CCA security (indistinguishability under chosen‑ciphertext attack)**

---
### Security game
The IND‑CCA game is a two‑party interaction between a *challenger* \(\mathcal{C}\) and an *adversary* \(\mathcal{A}\).  The game proceeds as follows, where the public‑key encryption scheme is \(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) and the security parameter is \(\lambda\).

1. **Setup.**
   The challenger runs the key‑generation algorithm
   \[ (pk,sk) \gets \mathsf{KGen}(1^{\lambda}) \]
   and gives the public key \(pk\) to the adversary.  The secret key \(sk\) is kept hidden.

2. **Decryption‑oracle phase (Phase 1).**
   The adversary may adaptively query a *decryption oracle* \(\mathcal{O}_{\text{dec}}\) up to a total of \(q_{d}\) times.  On a query \(c\) the challenger replies with
   \[ \mathcal{O}_{\text{dec}}(c) = \begin{cases}
        \mathsf{Dec}(sk,c) & \text{if } c \neq c^{*} \
        \bot & \text{if } c = c^{*}
      \end{cases} \]
   where \(c^{*}\) (defined in step 3) is the *challenge ciphertext* that will be generated later.  The restriction \(c \neq c^{*}\) prevents the trivial attack of decrypting the challenge ciphertext.

3. **Challenge.**
   The adversary selects two equal‑length messages \(m_{0}, m_{1} \in \mathcal{M}\).  The challenger picks a random challenge bit \(b \gets \{0,1\}\) and computes the *challenge ciphertext*
   \[ c^{*} \gets \mathsf{Enc}(pk, m_{b}) .\]
   The ciphertext \(c^{*}\) is returned to \(\mathcal{A}\).  At this point the adversary no longer has access to the encryption oracle (the standard IND‑CCA definition forbids further encryption queries), but the decryption oracle from Phase 1 remains available, again with the prohibition \(c = c^{*}\).

4. **Decryption‑oracle phase (Phase 2).**
   The adversary may continue to submit at most the remaining decryption queries (still respecting the total bound \(q_{d}\)).  The challenger answers as in Phase 1.

5. **Guess.**
   Finally, the adversary outputs a guess \(b'\in\{0,1\}\).  It wins the game if \(b' = b\).

---
### Advantage and \((q_{d}, t, \epsilon)\)-security
The *advantage* of an adversary \(\mathcal{A}\) in the IND‑CCA game is
\[
\operatorname{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) = \bigl|\Pr[ b' = b ] - \tfrac12\bigr|,
\]
where the probability is taken over the randomness of the key generation, the encryption algorithm, the adversary's internal randomness, and any random choices made by the challenger.

We say that the encryption scheme \(\Pi\) is **\((q_{d}, t, \epsilon)\)-IND‑CCA‑secure** if **every** (possibly unbounded) probabilistic polynomial‑time adversary \(\mathcal{A}\) that
* runs in time at most \(t\) (measured in elementary operations on a RAM model), and
* makes at most \(q_{d}\) decryption‑oracle queries
satisfies
\[
\operatorname{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) \le \epsilon.
\]
In words: no efficient adversary limited to \(q_{d}\) decryption queries can distinguish which of the two challenge messages was encrypted with probability noticeably better than random guessing, where “noticeably” is bounded by \(\epsilon\).

---
### Why IND‑CCA matters in practice
1. **Robustness against active attacks.**  In many realistic settings an attacker can obtain ciphertexts and may be able to submit modified ciphertexts to a decryption device (e.g., a server that decrypts incoming messages).  IND‑CCA guarantees that even with such *chosen‑ciphertext* capabilities the attacker learns essentially no information about the underlying plaintext.

2. **Prevention of malleability‑based attacks.**  Schemes that are only IND‑CPA secure (indistinguishability under chosen‑plaintext attack) can be *malleable*: an adversary can transform a ciphertext into another valid ciphertext whose plaintext is related to the original one (e.g., RSA without padding).  IND‑CCA security forces the decryption oracle to be useless, which eliminates classic attacks such as the Bleichenbacher padding oracle attack on RSA‑PKCS#1 v1.5.

3. **Composition safety.**  Many higher‑level protocols (e.g., hybrid encryption, key‑exchange, secure email) use public‑key encryption as a building block.  When the underlying scheme is IND‑CCA secure, the security proofs of the larger protocol can treat the encryption primitive as a black‑box that remains secure even when the surrounding protocol provides the adversary with decryption capabilities (e.g., error messages, re‑encryption).

4. **Real‑world standards.**  Most practical standards (e.g., RSA‑OAEP, RSA‑PSS, ElGamal with appropriate hashing, CCA‑secure variants of lattice‑based schemes) are explicitly required to achieve IND‑CCA security because it is the strongest notion that is still achievable without resorting to heavyweight constructions such as fully homomorphic encryption.

---
**In summary**, the IND‑CCA game formalises the strongest realistic notion of confidentiality for public‑key encryption.  A scheme that is \((q_{d}, t, \epsilon)\)-secure under this definition resists any efficient adversary that can adaptively query a decryption oracle up to \(q_{d}\) times, guaranteeing that the adversary’s advantage stays below \(\epsilon\).  This property is essential for protecting against active attacks, preventing malleability, and enabling secure composition of cryptographic protocols.
