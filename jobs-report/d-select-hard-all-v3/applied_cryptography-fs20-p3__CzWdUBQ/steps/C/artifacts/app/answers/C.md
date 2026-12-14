# Question C – Deterministic Encryption and IND‑CCA Security

A public‑key encryption (PKE) scheme 
\(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) is **IND‑CCA secure** if no PPT adversary \(\mathcal{A}\) can win the IND‑CCA game with non‑negligible advantage.  The game gives the adversary

* the public key \(pk\),
* unlimited (polynomial) time to make at most \(q_d\) decryption queries (never on the challenge ciphertext),
* a challenge ciphertext \(c^{*}=\mathsf{Enc}(pk,m_b)\) for two messages \(m_0,m_1\) of its choice, and
* a final guess \(b'\) of the hidden bit \(b\).
The adversary wins if \(b'=b\).

If the encryption algorithm \(\mathsf{Enc}\) is **deterministic**, i.e. for a fixed public key and a fixed message it always returns the same ciphertext, the scheme cannot satisfy IND‑CCA (indeed it cannot even satisfy the weaker IND‑CPA).  The reason is that the adversary can compute the challenge ciphertext itself and compare it to the challenge it receives.

---

## Formal argument

1. **Setup.** The adversary receives the public key \(pk\) from the challenger.

2. **Choice of challenge messages.** The adversary selects two *distinct* messages \(m_0,m_1\) (the game requires equal length, which we respect).

3. **Deterministic encryption.** Because \(\mathsf{Enc}\) is deterministic, the adversary can locally evaluate
   \[c_0 = \mathsf{Enc}(pk,m_0), \qquad c_1 = \mathsf{Enc}(pk,m_1).
   \]
   This requires no oracle – the algorithm is public and runs in polynomial time.

4. **Challenge phase.** The challenger picks a random bit \(b\) and returns the challenge ciphertext
   \[c^{*}=\mathsf{Enc}(pk,m_b)\]
   to the adversary.

5. **Comparison.** The adversary simply checks which of the two locally computed ciphertexts matches the challenge:
   * If \(c^{*}=c_0\) then it outputs \(b'=0\).
   * Otherwise (by correctness of the scheme, \(c^{*}\) must equal \(c_1\)) it outputs \(b'=1\).

6. **Success probability.** The above algorithm always outputs the correct bit, i.e.
   \[\Pr[b'=b]=1.
   \]
   Consequently the adversary’s advantage is
   \[\text{Adv}^{\text{IND‑CCA}}_{\Pi,\mathcal{A}} = |1-\tfrac12| = \tfrac12,\]
   which is *non‑negligible* (in fact maximal).

Because the IND‑CCA definition demands that **any** PPT adversary have at most negligible advantage, a deterministic encryption scheme violates the definition.

---

## Intuition

Determinism leaks equality information: two encryptions of the same plaintext under the same public key produce identical ciphertexts.  In the IND‑CCA game the adversary does not need the decryption oracle at all; it can break the game by *re‑encrypting* the two challenge messages and performing a trivial equality test.  Hence deterministic PKE lacks semantic security (IND‑CPA) and therefore cannot be IND‑CCA secure.

---

**Conclusion:** A PKE scheme whose encryption algorithm is deterministic cannot be IND‑CCA secure, because an efficient adversary can always recover the hidden challenge bit by encrypting the two challenge messages itself and comparing the results with the received challenge ciphertext. This yields a distinguishing advantage of ½, contradicting the negligible‑advantage requirement of IND‑CCA security.
