## Answer B

Let \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public-key encryption scheme with message space \(\mathcal M\).

### The IND-CCA security game

For a security parameter \(\lambda\) and an adversary \(\mathcal A\), the IND-CCA game is played as follows.

1. **Key generation.** The challenger computes
   \[
   (pk,sk)\leftarrow \mathsf{KGen}(1^\lambda)
   \]
   and sends \(pk\) to \(\mathcal A\). The secret key \(sk\) is kept by the challenger.

2. **First decryption phase.** The adversary \(\mathcal A\) may make polynomially many decryption queries. For each ciphertext \(c\) it submits, the challenger returns
   \[
   \mathsf{Dec}(sk,c)
   \]
   to \(\mathcal A\). Here \(\mathsf{Dec}\) may return a message or the error symbol \(\bot\).

3. **Challenge.** The adversary chooses two messages
   \[
   m_0,m_1\in\mathcal M
   \]
   of equal length and sends them to the challenger. The challenger samples a uniformly random bit
   \[
   b\leftarrow\{0,1\},
   \]
   computes the challenge ciphertext
   \[
   c^*\leftarrow \mathsf{Enc}(pk,m_b),
   \]
   and sends \(c^*\) to \(\mathcal A\).

4. **Second decryption phase.** The adversary may continue to make decryption queries. The only restriction is that it may not query the challenge ciphertext \(c^*\) itself. For every other ciphertext \(c\neq c^*\), the challenger returns \(\mathsf{Dec}(sk,c)\).

5. **Guess.** The adversary outputs a bit \(b'\in\{0,1\}\). It wins the game if \(b'=b\).

The advantage of \(\mathcal A\) in the IND-CCA game is
\[
\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}(\lambda)
=
\left|
\Pr[b'=1\mid b=1]
-
\Pr[b'=1\mid b=0]
\right|
=
\left|
2\Pr[b'=b]-\frac12
\right|\cdot 2
=
\left|
2\Pr[b'=b]-1
\right|.
\]
Equivalently, the scheme is secure if the adversary cannot distinguish an encryption of \(m_0\) from an encryption of \(m_1\) with non-negligible advantage, even when it has access to a decryption oracle except on the challenge ciphertext.

### Definition of \((q_d,t,\epsilon)\)-security

We say that \(\Pi\) is \((q_d,t,\epsilon)\)-IND-CCA-secure if every adversary \(\mathcal A\) that

- runs in time at most \(t\), and
- makes at most \(q_d\) decryption queries in total (including both decryption phases),

has IND-CCA advantage at most \(\epsilon\):
\[
\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}(\lambda)\le \epsilon.
\]
In the asymptotic formulation, \(\Pi\) is IND-CCA-secure if for every probabilistic polynomial-time adversary \(\mathcal A\) making at most a polynomial number of decryption queries, the advantage is negligible in \(\lambda\):
\[
\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}(\lambda)
\le \mathsf{negl}(\lambda).
\]

### Practical importance

IND-CCA security models an active attacker who can not only observe ciphertexts but also submit modified ciphertexts to the legitimate receiver and learn something from the decryption behavior. This is realistic in networked systems: an adversary may inject, modify, replay, or reorder ciphertexts and observe error messages, timing, or other responses. Such an attacker effectively has access to a decryption oracle, subject only to not submitting the exact challenge ciphertext.

IND-CPA security alone only protects against passive eavesdroppers. Many natural or textbook schemes are malleable: given an encryption of \(m\), an attacker can produce a related ciphertext, such as an encryption of \(m+1\) or a transformed plaintext. If the receiver reveals whether decryption succeeded, an attacker can mount padding-oracle or related attacks and recover plaintexts. A classical example is Bleichenbacher's attack on RSA with PKCS\#1 v1.5 padding; padding-oracle attacks on CBC-mode encryption are another. IND-CCA security rules out such attacks by ensuring that even with decryption queries, ciphertexts do not leak useful information about the plaintext and the scheme behaves non-malleably. It is therefore the appropriate security notion for public-key encryption used in practical protocols where active adversaries are possible, such as TLS, messaging, and encrypted storage.
