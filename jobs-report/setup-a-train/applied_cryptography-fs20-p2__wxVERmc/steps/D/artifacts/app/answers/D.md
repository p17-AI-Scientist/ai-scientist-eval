Let \(K_E \gets \mathsf{KGen}_E(1^k)\) and \(K_M \gets \mathsf{KGen}_M(1^k)\) be independent keys. The EtM scheme is
\[
\mathsf{Enc}^{\mathrm{EtM}}_{K_E,K_M}(m)
=
\bigl(c,\;t\bigr),
\qquad
c\gets \mathsf{Enc}_{K_E}(m),
\quad
t\gets \mathsf{Tag}_{K_M}(c),
\]
and
\[
\mathsf{Dec}^{\mathrm{EtM}}_{K_E,K_M}(c,t)
=
\begin{cases}
\mathsf{Dec}_{K_E}(c), & \text{if } \mathsf{Vfy}_{K_M}(c,t)=1,\\
\bot, & \text{otherwise}.
\end{cases}
\]
For nonce-based encryption the nonce is part of \(c\) and is therefore authenticated by the MAC.

## Security assumptions

We assume:

1. \(\mathcal E=(\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) is IND-CPA-secure.
2. \(\mathcal M=(\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\) is strongly unforgeable under chosen-message attack (sEUF-CMA). If the MAC is deterministic, ordinary EUF-CMA security suffices, since a message has only one valid tag.
3. The encryption and MAC keys are sampled independently.
4. Encoding of \((c,t)\) is unambiguous, i.e. the pair is parsed uniquely.

The point of “generic security” is that no further assumptions on the component schemes are needed: any IND-CPA encryption scheme combined with any sEUF-CMA MAC yields an AE-secure EtM scheme.

## IND-CPA security of EtM

The tag is computed on the ciphertext \(c\), not on the plaintext. Since the MAC key is independent of the encryption key, the tag gives no additional information about the plaintext beyond what is already contained in \(c\).

Formally, let \(A\) be an IND-CPA adversary against EtM. Construct an IND-CPA adversary \(B\) against \(\mathcal E\) as follows. \(B\) samples its own MAC key \(K_M\). For each left-or-right query \((m_0,m_1)\), \(B\) forwards it to its own IND-CPA encryption oracle, receives \(c=\mathsf{Enc}_{K_E}(m_b)\), computes \(t=\mathsf{Tag}_{K_M}(c)\), and returns \((c,t)\) to \(A\). At the end \(B\) outputs the same bit as \(A\).

This is a perfect simulation of the EtM IND-CPA game. Hence
\[
\mathsf{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{EtM}}(A)
\le
\mathsf{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathcal E}(B).
\]
Since \(\mathcal E\) is IND-CPA-secure, the right-hand side is negligible, so EtM is IND-CPA-secure. Notice that no secrecy property of the MAC was used: the tag is a function of the already-transmitted ciphertext \(c\).

## INT-CTXT security of EtM

Let \(A\) be an INT-CTXT adversary against EtM. We sketch a reduction to the sEUF-CMA security of the MAC.

The reduction \(B\) samples the encryption key \(K_E\). It simulates encryption queries by computing
\[
c\gets \mathsf{Enc}_{K_E}(m),
\qquad
t\gets \mathsf{Tag}_{K_M}(c),
\]
using its MAC tagging oracle, and records \((c,t,m)\).

For a decryption query \((c,t)\), \(B\) checks the tag. If the tag is invalid, it returns \(\bot\). If the tag is valid and \((c,t)\) was previously produced by the encryption oracle, it returns the corresponding recorded message \(m\). If the tag is valid but \((c,t)\) was not previously produced, then \(B\) has obtained a valid MAC forgery:
- either \(c\) was never queried to the MAC oracle, so \((c,t)\) is a standard MAC forgery;
- or \(c\) was queried earlier with some tag \(t'\neq t\), so \((c,t)\) is a strong MAC forgery for a previously queried message.

Thus any valid new EtM ciphertext yields a valid new MAC pair. Since EtM decryption verifies the MAC before decrypting, a successful INT-CTXT adversary must produce exactly such a pair. Therefore
\[
\mathsf{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(A)
\le
\mathsf{Adv}^{\mathrm{seuf\text{-}cma}}_{\mathcal M}(B).
\]
Because \(\mathcal M\) is sEUF-CMA-secure, the right-hand side is negligible, so EtM is INT-CTXT-secure.

If the MAC is deterministic, the second case above cannot occur: for a fixed \(c\) there is at most one valid tag. Then ordinary EUF-CMA security suffices.

## Conclusion

Combining the two parts, EtM is both IND-CPA-secure and INT-CTXT-secure whenever the encryption scheme is IND-CPA-secure and the MAC is sEUF-CMA-secure. Hence EtM is generically AE-secure under these standard assumptions.
