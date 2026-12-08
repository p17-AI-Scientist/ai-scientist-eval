Let the encryption scheme be \(\Pi_E=(\mathrm{KGen}_E,\mathrm{Enc},\mathrm{Dec})\) and the MAC scheme be \(\Pi_M=(\mathrm{KGen}_M,\mathrm{Tag},\mathrm{Vfy})\).

## The EtM construction

Key generation:
\[
K=(K_E,K_M),\qquad K_E\leftarrow \mathrm{KGen}_E,\quad K_M\leftarrow \mathrm{KGen}_M.
\]

Encryption of a message \(M\):
\[
C\leftarrow \mathrm{Enc}_{K_E}(M),\qquad
T\leftarrow \mathrm{Tag}_{K_M}(C),
\]
and the ciphertext is
\[
(C,T).
\]
If the scheme is nonce-based and/or supports associated data, the MAC is computed on an unambiguous encoding of all public data, e.g.
\[
T\leftarrow \mathrm{Tag}_{K_M}(\langle N,A,C\rangle),
\]
and the final ciphertext includes \(N\). The proof below is written for the basic case; the nonce/associated-data case is identical provided the MAC authenticates the entire header and ciphertext.

Decryption of \((C,T)\):
\[
\text{if } \mathrm{Vfy}_{K_M}(C,T)=0 \text{ return } \bot;
\qquad
\text{otherwise return } \mathrm{Dec}_{K_E}(C).
\]
Thus EtM verifies first and decrypts only if the MAC is valid.

## Security assumptions

For generic security we assume exactly the usual security properties of the components:

1. **Encryption is IND-CPA secure.** That is, \(\Pi_E\) is indistinguishable under chosen-plaintext attack. The scheme is correct, so \(\mathrm{Dec}_{K_E}(\mathrm{Enc}_{K_E}(M))=M\) except with negligible error. If encryption is nonce-based, the adversary is nonce-respecting.

2. **MAC is strongly unforgeable under chosen-message attack (sUF-CMA).** An adversary with access to a tagging oracle \(\mathrm{Tag}_{K_M}(\cdot)\) cannot produce a pair \((X,T)\) such that
   \[
   \mathrm{Vfy}_{K_M}(X,T)=1
   \]
   and \((X,T)\) was not previously returned by the tagging oracle. Strong unforgeability allows a forgery to be a new tag on an already queried message \(X\), which is essential here.

3. The keys \(K_E,K_M\) are generated independently.

4. The encoding of the ciphertext and MAC input is injective, so there is no ambiguity in parsing or in which values are authenticated.

No privacy property of the MAC and no integrity property of the encryption scheme are required. This is the meaning of generic security: EtM works whenever the encryption is IND-CPA and the MAC is sUF-CMA.

## Confidentiality: EtM is IND-CPA

Let \(\mathcal A\) be an IND-CPA adversary against EtM. We construct an IND-CPA adversary \(\mathcal B\) against \(\Pi_E\).

The adversary \(\mathcal B\) samples a MAC key \(K_M\leftarrow \mathrm{KGen}_M\). It simulates the EtM encryption oracle for \(\mathcal A\) as follows. For every encryption query \(M\) from \(\mathcal A\), \(\mathcal B\) asks its own encryption oracle to obtain
\[
C\leftarrow \mathrm{Enc}_{K_E}(M),
\]
computes
\[
T\leftarrow \mathrm{Tag}_{K_M}(C),
\]
and returns \((C,T)\) to \(\mathcal A\). For the challenge query \((M_0,M_1)\), \(\mathcal B\) forwards it to its IND-CPA challenger, receives a challenge ciphertext \(C^*\), computes \(T^*\leftarrow \mathrm{Tag}_{K_M}(C^*)\), and returns \((C^*,T^*)\) to \(\mathcal A\). Finally \(\mathcal B\) outputs the same bit that \(\mathcal A\) outputs.

This simulation is perfect: the distribution of \((C,T)\) seen by \(\mathcal A\) is exactly the EtM distribution. Therefore
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{EtM}}(\mathcal A)
=
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi_E}(\mathcal B).
\]
Since \(\Pi_E\) is IND-CPA secure, the left-hand side is negligible. Hence EtM is IND-CPA secure.

## Integrity: EtM is INT-CTXT

Let \(\mathcal A\) be an INT-CTXT adversary against EtM. We construct an sUF-CMA forger \(\mathcal B\) against \(\Pi_M\).

The forger \(\mathcal B\) samples an encryption key \(K_E\leftarrow \mathrm{KGen}_E\). For each encryption query \(M_i\) made by \(\mathcal A\), \(\mathcal B\) computes
\[
C_i\leftarrow \mathrm{Enc}_{K_E}(M_i),
\]
queries its MAC oracle on \(C_i\) to obtain
\[
T_i\leftarrow \mathrm{Tag}_{K_M}(C_i),
\]
and returns \((C_i,T_i)\) to \(\mathcal A\). At the end, \(\mathcal A\) outputs a ciphertext \((C^*,T^*)\). If \(\mathcal A\) wins the INT-CTXT game, then
\[
\mathrm{Vfy}_{K_M}(C^*,T^*)=1
\]
and \((C^*,T^*)\) was not previously returned by the simulated encryption oracle. Therefore \((C^*,T^*)\) is a valid MAC pair that was not previously queried to the MAC oracle, so \(\mathcal B\) outputs \((C^*,T^*)\) as its forgery.

Thus, whenever \(\mathcal A\) wins, \(\mathcal B\) wins the sUF-CMA game. Hence
\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(\mathcal A)
\le
\mathrm{Adv}^{\mathrm{suf\text{-}cma}}_{\Pi_M}(\mathcal B).
\]
Since \(\Pi_M\) is sUF-CMA secure, the right-hand side is negligible, so EtM is INT-CTXT secure.

The strong unforgeability requirement is necessary: if the MAC were only UF-CMA but not sUF-CMA, an adversary could obtain a valid pair \((C,T)\) from the encryption oracle and output a different valid tag \((C,T')\) for the same ciphertext \(C\). This would be a new valid EtM ciphertext, hence an INT-CTXT win, even though it is not a standard UF-CMA forgery.

## Conclusion

We have shown
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{EtM}}(\mathcal A)
\le
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi_E}(\mathcal B_1),
\qquad
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(\mathcal A)
\le
\mathrm{Adv}^{\mathrm{suf\text{-}cma}}_{\Pi_M}(\mathcal B_2).
\]
Therefore, if \(\Pi_E\) is IND-CPA secure and \(\Pi_M\) is sUF-CMA secure, then EtM is both IND-CPA secure and INT-CTXT secure, and hence is an AE-secure scheme. Thus EtM is generically secure.
