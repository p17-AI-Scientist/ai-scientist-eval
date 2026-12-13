# Problem 3 – Applied Cryptography

## Question C (2 points)

### Deterministic encryption leaks information

Assume a public‑key encryption scheme \(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) where the encryption algorithm \(\mathsf{Enc}\) is **deterministic**: for a fixed public key \(pk\) and a plaintext \(m\) the ciphertext \(c = \mathsf{Enc}_{pk}(m)\) is always the same, regardless of any internal randomness (because there is none).

### Breaking IND‑CCA (and even IND‑CPA)

Consider the standard IND‑CCA game.  The adversary receives the public key \(pk\) and may ask for the decryption of any ciphertext except the challenge ciphertext.  To win, it must distinguish whether the challenge ciphertext encrypts \(m_{0}\) or \(m_{1}\).

The adversary proceeds as follows:
1. Choose two distinct plaintexts \(m_{0}\neq m_{1}\) (both of the same length).
2. Compute the deterministic encryptions \(c_{0}=\mathsf{Enc}_{pk}(m_{0})\) and \(c_{1}=\mathsf{Enc}_{pk}(m_{1})\) using its own local implementation of \(\mathsf{Enc}\).  Because \(\mathsf{Enc}\) is deterministic, these ciphertexts are exactly the values that the challenger would produce for the two possible challenges.
3. Submit \(m_{0},m_{1}\) as the challenge messages.  The challenger flips a secret bit \(b\in\{0,1\}\) and returns the challenge ciphertext \(c^{*}=\mathsf{Enc}_{pk}(m_{b})\).
4. The adversary now simply compares \(c^{*}\) with the two previously computed ciphertexts.  If \(c^{*}=c_{0}\) it outputs \(b'=0\); otherwise it outputs \(b'=1\).

Since the encryption is deterministic, \(c^{*}=c_{b}\) with probability 1.  Hence the adversary always guesses the correct bit, i.e.
\[
\Pr[b'=b] = 1 \quad\Rightarrow\quad \text{Adv}^{\text{IND‑CCA}}_{\Pi}(\mathcal{A}) = \tfrac{1}{2}.
\]
A non‑negligible advantage (in fact, maximal) means the scheme is **not** IND‑CCA secure.  The same attack works even without any decryption queries, so the scheme also fails IND‑CPA.

### Intuition
Determinism removes the semantic security property that encryptions of the same message should be indistinguishable from encryptions of any other message.  An adversary can recognise whether a given ciphertext corresponds to a particular plaintext simply by re‑encrypting that plaintext and checking equality.  Hence any deterministic public‑key encryption scheme cannot satisfy the indistinguishability requirement of IND‑CCA (or the weaker IND‑CPA) and is therefore insecure in practice.
