## Question C

Suppose \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) is a PKE scheme whose encryption algorithm \(\mathsf{Enc}\) is deterministic. Assume the message space contains at least two distinct messages of the same length, which is the usual setting for an IND-CCA security definition. We show that \(\Pi\) cannot be IND-CCA secure by giving an explicit adversary \(\mathcal A\) with advantage \(1\).

The adversary proceeds as follows.

1. Receive the public key \(\mathsf{pk}\) from the challenger.
2. Choose two distinct messages \(m_0\neq m_1\) of equal length.
3. Send \((m_0,m_1)\) as the challenge messages.
4. Receive the challenge ciphertext
   \[
   c^*=\mathsf{Enc}_{\mathsf{pk}}(m_b),
   \]
   where \(b\leftarrow\{0,1\}\) is the challenger's hidden bit.
5. Since \(\mathsf{Enc}\) is deterministic and \(\mathsf{pk}\) is public, compute
   \[
   c_0=\mathsf{Enc}_{\mathsf{pk}}(m_0).
   \]
6. If \(c^*=c_0\), output \(b'=0\); otherwise output \(b'=1\).

This adversary makes no decryption queries, so in particular it never queries the forbidden challenge ciphertext \(c^*\). It therefore is a valid IND-CCA adversary.

We now analyze its success probability. Because encryption is deterministic,
\[
c^*=\mathsf{Enc}_{\mathsf{pk}}(m_b).
\]
If \(b=0\), then \(c^*=c_0\), so the adversary outputs \(b'=0=b\). If \(b=1\), then
\[
c^*=\mathsf{Enc}_{\mathsf{pk}}(m_1).
\]
By correctness, \(\mathsf{Dec}_{\mathsf{sk}}(\mathsf{Enc}_{\mathsf{pk}}(m_i))=m_i\) for \(i=0,1\). Hence \(\mathsf{Enc}_{\mathsf{pk}}(m_0)\neq\mathsf{Enc}_{\mathsf{pk}}(m_1)\); otherwise decrypting the common ciphertext would have to yield both \(m_0\) and \(m_1\), contradicting \(m_0\neq m_1\). Therefore \(c^*\neq c_0\), so the adversary outputs \(b'=1=b\).

Thus \(\mathcal A\) always outputs the correct bit, and its IND-CCA advantage is
\[
\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}
=
\left|2\Pr[b'=b]-1\right|
=
\left|2\cdot 1-1\right|
=
1.
\]
Since this advantage is non-negligible, \(\Pi\) is not IND-CCA secure. Intuitively, deterministic encryption leaks equality: anyone can re-encrypt a candidate message using the public key and compare the result with the challenge ciphertext. Therefore IND-CCA security requires randomized encryption.
