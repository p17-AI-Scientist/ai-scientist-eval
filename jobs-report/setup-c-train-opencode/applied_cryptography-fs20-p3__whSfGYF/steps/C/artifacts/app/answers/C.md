# Answer to Problem 3 (C)

A public‑key encryption scheme 
\(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) is **deterministic** when the encryption algorithm does not use any randomness: for a given public key \(\mathsf{pk}\) and a message \(m\) the ciphertext is uniquely defined,
\[
    c = \mathsf{Enc}_{\mathsf{pk}}(m).
\]

## Why determinism contradicts IND‑CCA security

IND‑CCA (indistinguishability under adaptive chosen‑ciphertext attack) requires that an adversary, even after having access to a decryption oracle, cannot distinguish which of two challenge messages \(m_0,m_1\) was encrypted, except with negligible advantage.  Determinism breaks this requirement for the following reason.

### Attack outline
1. The adversary receives the public key \(\mathsf{pk}\) from the challenger.
2. It chooses two distinct messages \(m_0\neq m_1\) and sends them to the challenger.
3. The challenger encrypts the chosen bit \(b\) and returns the challenge ciphertext
   \(c^{*}=\mathsf{Enc}_{\mathsf{pk}}(m_{b})\).
4. Because encryption is deterministic, the adversary can **re‑encrypt** *both* candidate messages on its own (the public key is known):
   \[ c_0 = \mathsf{Enc}_{\mathsf{pk}}(m_0), \quad c_1 = \mathsf{Enc}_{\mathsf{pk}}(m_1). \]
5. The adversary now simply compares the challenge ciphertext with the two locally computed ciphertexts.  Exactly one of the equalities holds, namely
   \(c^{*}=c_b\).  Hence the adversary can recover the hidden bit \(b\) with probability 1.
6. The decryption oracle is not even needed; the attack succeeds with zero queries.  Consequently the adversary’s advantage is
   \[ \Pr[b'=b] - \tfrac12 = 1 - \tfrac12 = \tfrac12, \]
   which is *non‑negligible* for any security parameter.

### Formal contradiction
The IND‑CCA security definition demands that for every PPT adversary \(\mathcal{A}\) making at most \(q_d\) decryption queries,
\[ \text{Adv}^{\text{IND‑CCA}}_{\Pi,\mathcal{A}}(\lambda) = \big|\Pr[b'=b] - \tfrac12\big| \le \epsilon(\lambda) \]
for a negligible \(\epsilon\).  The deterministic adversary described above achieves advantage \(1/2\), which violates the definition for any negligible \(\epsilon\).  Therefore a deterministic encryption scheme cannot satisfy the IND‑CCA definition.

---
**Conclusion**
Deterministic public‑key encryption leaks the exact ciphertext‑to‑message mapping, allowing an adversary to recover the challenge bit simply by re‑encrypting the challenge messages.  This trivial distinguishing attack shows that any deterministic PKE scheme fails the IND‑CCA security notion.
