# Question B: IND-CCA Security

## Security game

Let \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public-key encryption scheme. The IND-CCA game is played between a challenger \(\mathcal C\) and an adversary \(\mathcal A\) as follows.

1. **Key generation.** On input security parameter \(1^\lambda\), the challenger runs
   \[
   (pk,sk)\leftarrow \mathsf{KGen}(1^\lambda)
   \]
   and sends the public key \(pk\) to \(\mathcal A\).

2. **Pre-challenge decryption queries.** The adversary may adaptively submit ciphertexts \(c\) to a decryption oracle, which returns
   \[
   \mathsf{Dec}(sk,c)
   \]
   (or \(\bot\) on failure).

3. **Challenge.** At some point \(\mathcal A\) outputs two plaintexts \(m_0,m_1\) of equal length. The challenger samples a uniformly random bit
   \[
   b\overset{\$}{\leftarrow}\{0,1\},
   \]
   computes the challenge ciphertext
   \[
   c^*\leftarrow \mathsf{Enc}(pk,m_b),
   \]
   and sends \(c^*\) to \(\mathcal A\).

4. **Post-challenge decryption queries.** The adversary may continue to make adaptive decryption queries, with the single restriction that it is not allowed to query the challenge ciphertext \(c^*\) itself.

5. **Guess.** Eventually \(\mathcal A\) outputs a bit \(b'\). The adversary wins if
   \[
   b'=b.
   \]

The adversary’s **IND-CCA advantage** is defined by
\[
\mathsf{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi,\mathcal A}(\lambda)
=
\left|
\Pr[b'=1\mid b=1]
-
\Pr[b'=1\mid b=0]
\right|
=
2\Pr[b'=b]-\frac12.
\]
Equivalently, the scheme is secure if the winning probability is at most \(1/2+\varepsilon\), where \(\varepsilon\) is small.

## Definition of \((q_d,t,\varepsilon)\)-security

We say that \(\Pi\) is \((q_d,t,\varepsilon)\)-**IND-CCA secure** if for every adversary \(\mathcal A\) that

- runs in time at most \(t\), and
- makes at most \(q_d\) decryption-oracle queries in total,

we have
\[
\mathsf{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi,\mathcal A}(\lambda)\le \varepsilon.
\]
Here \(q_d\), \(t\), and \(\varepsilon\) may be functions of the security parameter \(\lambda\). In the usual asymptotic formulation, a scheme is IND-CCA secure if every probabilistic polynomial-time adversary making polynomially many decryption queries has advantage \(\varepsilon(\lambda)=\mathsf{negl}(\lambda)\).

## Practical importance

IND-CCA models an **active attacker** who can obtain decryptions of ciphertexts of its choice, except for the challenge ciphertext. This is realistic in many settings: an attacker may interact with a server or protocol that decrypts received ciphertexts and exposes success/failure behavior, error messages, timing information, or subsequent protocol messages. Such an attacker can often modify a ciphertext and observe how the receiver reacts.

This matters because many otherwise natural RSA-based schemes are **malleable**: an attacker can modify a ciphertext in a controlled way to produce a related plaintext. A classical example is RSA with PKCS\#1 v1.5 padding, which is vulnerable to Bleichenbacher-style padding-oracle attacks when decryption failures are observable. IND-CCA security rules out such attacks by guaranteeing that even with access to a decryption oracle, the adversary cannot distinguish encryptions of two messages.

Thus IND-CCA security is important in practice because it protects confidentiality not only against passive eavesdroppers, but also against active adversaries who can influence or probe the decryption process. It is also the appropriate notion when encryption is used inside larger protocols, where chosen-ciphertext attacks frequently arise.
