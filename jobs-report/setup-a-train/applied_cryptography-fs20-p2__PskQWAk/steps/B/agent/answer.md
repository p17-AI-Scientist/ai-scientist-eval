Let the encryption scheme be \(\Pi_E=(\mathrm{KGen}_E,\mathrm{Enc},\mathrm{Dec})\) and the MAC scheme be \(\Pi_M=(\mathrm{KGen}_M,\mathrm{Tag},\mathrm{Vfy})\). For the composed scheme, key generation is
\[
K=(K_E,K_M),\qquad K_E\leftarrow \mathrm{KGen}_E,\quad K_M\leftarrow \mathrm{KGen}_M.
\]
Below, if associated data \(A\) is supported, it is included in the MAC input in the natural way: for EtM, the tag is computed over \((A,C)\); for MtE and E\&M, the tag is computed over \((A,M)\). The descriptions below omit \(A\) for simplicity.

### Encrypt-then-MAC (EtM)

Encryption:
\[
C\leftarrow \mathrm{Enc}_{K_E}(M),\qquad
T\leftarrow \mathrm{Tag}_{K_M}(C),
\]
and the ciphertext is \((C,T)\).

Decryption of \((C,T)\):
\[
\text{if } \mathrm{Vfy}_{K_M}(C,T)=0 \text{ return } \bot;
\quad
\text{else return } \mathrm{Dec}_{K_E}(C).
\]

The MAC is applied to the ciphertext, so the receiver first verifies the MAC and only then decrypts. If \(\Pi_E\) is IND-CPA secure and \(\Pi_M\) is strongly unforgeable under chosen-message attack (sUF-CMA), then EtM gives an AE scheme. Intuitively, any new valid ciphertext would either reuse an old ciphertext or yield a MAC forgery on a new ciphertext, and confidentiality follows from the IND-CPA security of the encryption.

### MAC-then-Encrypt (MtE)

Encryption:
\[
T\leftarrow \mathrm{Tag}_{K_M}(M),\qquad
C\leftarrow \mathrm{Enc}_{K_E}(M\Vert T),
\]
and the ciphertext is \(C\) (the tag is placed inside the encrypted plaintext).

Decryption of \(C\):
\[
M'\Vert T'\leftarrow \mathrm{Dec}_{K_E}(C).
\]
If decryption fails or parsing fails, return \(\bot\). Otherwise check
\[
\mathrm{Vfy}_{K_M}(M',T')=1;
\]
if not, return \(\bot\); if yes, return \(M'\).

Here the plaintext is authenticated before being encrypted, so the receiver must first decrypt and then verify the MAC. MtE is not generically AE-secure from only IND-CPA encryption and a secure MAC: additional properties on the encryption scheme are needed to rule out ciphertext malleability, and implementation must avoid padding-oracle leakage because decryption occurs before verification.

### Encrypt-and-MAC (E\&M)

Encryption:
\[
C\leftarrow \mathrm{Enc}_{K_E}(M),\qquad
T\leftarrow \mathrm{Tag}_{K_M}(M),
\]
and the ciphertext is \((C,T)\).

Decryption of \((C,T)\):
\[
M'\leftarrow \mathrm{Dec}_{K_E}(C).
\]
If decryption fails, return \(\bot\). Otherwise check
\[
\mathrm{Vfy}_{K_M}(M',T)=1;
\]
if not, return \(\bot\); if yes, return \(M'\).

Here the tag is computed independently on the plaintext and the ciphertext is just the encryption of the plaintext; the tag is not computed over the ciphertext. This composition is not generically secure as AE: a deterministic MAC may leak information about the plaintext and break IND-CPA, and the tag does not authenticate the ciphertext itself, so ciphertext integrity is not guaranteed without stronger assumptions on the MAC and encryption.
