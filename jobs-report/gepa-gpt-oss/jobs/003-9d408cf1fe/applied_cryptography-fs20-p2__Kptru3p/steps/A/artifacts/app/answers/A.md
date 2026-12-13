# Problem 2 – Question A

**Authenticated Encryption (AE) – Security Notions**

---

## 1. IND‑CPA (Indistinguishability under Chosen‑Plaintext Attack)

### Game definition
The IND‑CPA security game is played between a probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) and a challenger.

1. **Key generation**: The challenger runs the key‑generation algorithm \(\mathsf{KeyGen}(1^\lambda)\) of the encryption scheme and obtains a secret key \(k\).
2. **Learning phase**: \(\mathcal{A}\) is given oracle access to an encryption oracle \(\mathsf{Enc}_k(\cdot)\).  It may query any number of plaintexts \(m_i\) and receives the corresponding ciphertexts \(c_i = \mathsf{Enc}_k(m_i)\).
3. **Challenge phase**: \(\mathcal{A}\) outputs two equal‑length messages \(m_0, m_1\).  The challenger selects a random bit \(b \leftarrow \{0,1\}\) and returns the challenge ciphertext \(c^* = \mathsf{Enc}_k(m_b)\).
4. **Guess phase**: \(\mathcal{A}\) continues to have encryption‑oracle access (but **no decryption oracle**) and finally outputs a guess \(b'\in\{0,1\}\).

### Adversary’s advantage

The advantage of \(\mathcal{A}\) in the IND‑CPA game is
\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(\lambda) = \bigl|\Pr[b' = b] - 1/2\bigr|.
\]
The probability is taken over the random key, the random choice of \(b\), and any internal randomness of \(\mathcal{A}\) and the encryption algorithm.

### Security definition
A symmetric encryption scheme is **IND‑CPA secure** if for every PPT adversary \(\mathcal{A}\) there exists a negligible function \(\mathrm{negl}(\lambda)\) such that
\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(\lambda) \le \mathrm{negl}(\lambda).
\]
In words, any adversary that runs in polynomial time and makes a polynomial number of encryption queries has only a negligible advantage over random guessing.

---

## 2. INT‑CTXT (Integrity of Ciphertexts)

### Game definition
The INT‑CTXT security game captures an adversary’s ability to forge a valid ciphertext that decrypts to a *new* plaintext.

1. **Key generation**: The challenger runs \(\mathsf{KeyGen}(1^\lambda)\) and obtains \(k\).
2. **Learning phase**: The adversary \(\mathcal{A}\) receives oracle access to the **encryption** algorithm (or, equivalently, a *ciphertext‑generation* oracle) and may request arbitrary ciphertexts \(c_i = \mathsf{Enc}_k(m_i)\) for chosen messages \(m_i\).
3. **Forgery attempt**: After the learning phase, \(\mathcal{A}\) outputs a ciphertext \(c^*\).
4. **Check**: The challenger runs the decryption algorithm \(\mathsf{Dec}_k(c^*)\).  If the decryption algorithm outputs a special failure symbol \(\bot\) (i.e., the ciphertext is rejected) the adversary loses.  If it returns a plaintext \(m^*\) and \(m^*\) was **not** among the messages previously encrypted for the adversary, the adversary **wins**.

### Adversary’s advantage


\[
\operatorname{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(\lambda) = \Pr[\mathcal{A}\text{ wins the game}].
\]

### Security definition
A scheme provides **INT‑CTXT security** if for every PPT adversary \(\mathcal{A}\) there exists a negligible function \(\mathrm{negl}(\lambda)\) such that
\[
\operatorname{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(\lambda) \le \mathrm{negl}(\lambda).
\]
Thus no efficient adversary can produce a fresh, valid ciphertext with anything more than negligible probability.

---

## 3. Authenticated Encryption (AE) security

An **AE scheme** \((\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\) is considered secure when **both** of the following hold:

* It is **IND‑CPA secure** (confidentiality) – the ciphertexts leak no information about the plaintexts.
* It is **INT‑CTXT secure** (integrity) – an adversary cannot forge a ciphertext that decrypts to a new plaintext.

Formally, for every PPT adversary \(\mathcal{A}\) that attempts either attack, its advantage is bounded by a negligible function.  Consequently, any PPT adversary that runs in time polynomial in the security parameter \(\lambda\) and makes a polynomial number of queries succeeds with only negligible probability.

---

**Diagrammatic view (optional)**

```
   IND‑CPA game                INT‑CTXT game
   -------------------        -------------------
   Challenger                Challenger
   (key generation)          (key generation)
          |                           |
   Adv. ↔ Encryption Oracle   Adv. ↔ Encryption Oracle
          |                           |
   Adv. sends (m0,m1)        Adv. receives (c1,…,cq)
          |                           |
   Challenger returns c*    Adv. outputs c* (forge)
          |                           |
   Adv. guesses b            Challenger checks Dec(c*)
   (wins if b'=b)            (wins if Dec(c*)≠⊥ and new)
```

---

**Resource‑based statement**

For a security parameter \(\lambda\), let \(t(\lambda)\) be a polynomial bound on the running time of the adversary and \(q(\lambda)\) a polynomial bound on the number of oracle queries.  An AE scheme is **secure** if for every PPT adversary \(\mathcal{A}\) respecting these bounds we have
\[
\operatorname{Adv}^{\text{IND‑CPA}}_{\mathcal{A}}(\lambda) + \operatorname{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(\lambda)  \le \mathrm{negl}(\lambda).
\]
That is, the total distinguishing/forgery advantage is negligible.

---

*End of answer.*