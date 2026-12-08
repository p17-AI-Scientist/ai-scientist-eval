Let \(K\) be a single master key. Instead of using \(K\) directly in both CBC encryption and CBC-MAC, use a secure Key Derivation Function \(\mathrm{KDF}\) with domain separation to derive independent-looking subkeys:
\[
K_E=\mathrm{KDF}(K,\text{“EtM-enc”}),\qquad
K_M=\mathrm{KDF}(K,\text{“EtM-mac”}).
\]
The labels, context, and output lengths must be fixed unambiguously so that the two derivations are distinct. The EtM scheme then uses \(K_E\) for encryption and \(K_M\) for the MAC:
\[
C\leftarrow \mathrm{Enc}_{K_E}(M),\qquad
T\leftarrow \mathrm{Tag}_{K_M}(C),
\]
with decryption verifying \(T\) under \(K_M\) before decrypting under \(K_E\). No secret key material is reused directly in both primitives.

The security justification is as follows. If \(\mathrm{KDF}\) is a secure pseudorandom function (or a secure KDF in the appropriate sense), then the pair \((K_E,K_M)\) is computationally indistinguishable from a pair \((R_E,R_M)\) of independent random keys. Otherwise, a distinguisher between the derived keys and independent random keys would contradict the pseudorandomness of the KDF. Therefore any adversary attacking EtM with derived keys can be simulated, up to negligible advantage, in a hybrid experiment in which CBC encryption uses \(R_E\) and CBC-MAC uses \(R_M\) independently.

In that hybrid, the earlier attacks fail. For example, the value
\[
T=E_K(0^n)
\]
that was constant for the tag of \(0^n\) is no longer related to encryption under \(K_E\); with independent keys it would be replaced by an unrelated value involving \(E_{R_M}\). Likewise the forgery that used
\[
E_K(N^*)=E_K(\Delta\oplus N_1)=C^*
\]
to force the CBC-MAC chaining value to zero relied on the same block-cipher key being used in encryption and MAC. With \(K_E\neq K_M\) computationally, the encryption block
\[
C_1=E_{K_E}(\Delta\oplus N_1)
\]
gives no usable relation to the MAC chaining value \(E_{K_M}(N^*)\).

Thus, with a secure domain-separated KDF, the EtM construction is reduced to the case of independent encryption and MAC keys. Since EtM is generically secure when encryption is IND-CPA and the MAC is sUF-CMA, the derived-key version avoids the confidentiality and integrity failures of the same-key example.
