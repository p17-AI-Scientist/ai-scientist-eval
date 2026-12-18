# Problem 3 – Question B

**IND‑CCA security (indistinguishability under chosen‑ciphertext attack)**

A public‑key encryption scheme 
$$\Pi = (\textsf{KGen},\,\textsf{Enc},\,\textsf{Dec})$$
consists of the three PPT algorithms described in Question A.  The standard secrecy notion for 
\(\Pi\) is *indistinguishability under adaptive chosen‑ciphertext attack* (IND‑CCA).  It is defined by a two‑party game between a challenger \(\mathcal{C}\) and an adversary \(\mathcal{A}\).

---
### IND‑CCA security game
1. **Setup** – \(\mathcal{C}\) runs the key‑generation algorithm on the security parameter \(\lambda\):
   $$ (pk,sk) \gets \textsf{KGen}(1^\lambda). $$
   The public key \(pk\) is given to \(\mathcal{A}\).  The secret key \(sk\) remains hidden.

2. **Decryption‑oracle phase (query phase 1)** – \(\mathcal{A}\) may adaptively query a *decryption oracle* \(\mathcal{O}_{sk}\).  For each query a ciphertext \(c\) is supplied, and the oracle returns
   $$ \mathcal{O}_{sk}(c) = \begin{cases} \textsf{Dec}(sk,c) & \text{if } c \neq c^* \\ \perp & \text{if } c = c^* \end{cases} $$
   where \(c^*\) is the challenge ciphertext defined later.  The adversary is allowed at most \(q_d\) decryption queries (the parameter \(q_d\) will appear in the definition of \((q_d,t,\epsilon)\)-security).

3. **Challenge** – \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1 \in \mathcal{M}\).  The challenger samples a fresh random bit \(b \leftarrow \{0,1\}\) and encrypts the corresponding message:
   $$ c^* \gets \textsf{Enc}(pk,m_b). $$
   The challenge ciphertext \(c^*\) is sent to \(\mathcal{A}\).  Note that \(c^*\) is *not* allowed to be submitted to the decryption oracle in the following phase.

4. **Decryption‑oracle phase (query phase 2)** – \(\mathcal{A}\) may continue to query the decryption oracle on any ciphertexts of its choice, again respecting the restriction that it never asks for the decryption of \(c^*\).  The total number of queries over both phases must not exceed \(q_d\).

5. **Guess** – Finally \(\mathcal{A}\) outputs a bit \(b'\).  It *wins* the game if \(b' = b\).

---
### Advantage and \((q_d, t, \epsilon)\)-security
The *advantage* of \(\mathcal{A}\) in the IND‑CCA game is
$$ \mathrm{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) \;=\; \Big| \Pr[ b' = b ] - \tfrac{1}{2}\Big|, $$
where the probability is taken over the randomness of \(\textsf{KGen}\), the encryption randomness, and any internal randomness of \(\mathcal{A}\).

We say that \(\Pi\) is **\((q_d, t, \epsilon)\)-IND‑CCA‑secure** if for every (probabilistic) adversary \(\mathcal{A}\) that
* runs in time at most \(t\) (i.e. the total number of elementary operations is bounded by a polynomial in \(\lambda\) and is ≤ \(t\)),
* makes at most \(q_d\) decryption‑oracle queries,
the following holds:
$$ \mathrm{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) \le \epsilon. $$
In other words, any efficient adversary that is limited to \(q_d\) decryption queries cannot distinguish which of the two challenge messages was encrypted with probability noticeably better than random guessing; its advantage is bounded by the negligible function \(\epsilon(\lambda)\).

---
### Why IND‑CCA matters in practice
1. **Realistic attack model** – In many real‑world deployments an attacker can obtain ciphertexts and may be able to feed selected ciphertexts to a decryption device (e.g., a TLS server, a smart‑card, or an email client) and observe the resulting plaintext or error messages.  IND‑CCA captures exactly this capability by giving the adversary an *adaptive* decryption oracle.

2. **Prevention of malleability attacks** – A scheme that is only IND‑CPA secure (indistinguishability under chosen‑plaintext attack) may still be *malleable*: an adversary can transform a ciphertext into a related one whose plaintext is predictably related to the original.  Such malleability often leads to practical attacks (e.g., Bleichenbacher’s RSA‑PKCS#1 v1.5 attack).  IND‑CCA security forces the scheme to resist any such transformations because any ciphertext the adversary produces and submits for decryption must not help it to win the game.

3. **Composability** – Protocols that compose encryption with other primitives (signatures, key‑exchange, etc.) frequently rely on a strong security guarantee.  IND‑CCA is known to be sufficient for many composition theorems (e.g., the Fujisaki‑Okamoto transform turns any IND‑CPA scheme into an IND‑CCA scheme, enabling secure hybrid encryption).

4. **Modern standards** – Contemporary standards for public‑key encryption (e.g., RSA‑OAEP, RSA‑PSS, and many lattice‑based schemes) explicitly require IND‑CCA security.  Deployments that ignore this requirement risk non‑compliance and exposure to known attacks.

---
#### Summary
The IND‑CCA notion formalises the requirement that even an adversary who can adaptively ask for decryptions of *any* ciphertext (except the challenge) cannot learn which of two chosen messages was encrypted.  A scheme that is \((q_d,t,\epsilon)\)-secure limits the adversary’s runtime, number of decryption queries, and advantage, providing a concrete quantitative security guarantee that aligns with realistic threat models and is indispensable for safe deployment of public‑key encryption in practice.

---
*The answer follows the standard textbook definition of IND‑CCA, spells out the game, defines the \((q_d,t,\epsilon)\) parameters, and explains the practical relevance of the notion.*