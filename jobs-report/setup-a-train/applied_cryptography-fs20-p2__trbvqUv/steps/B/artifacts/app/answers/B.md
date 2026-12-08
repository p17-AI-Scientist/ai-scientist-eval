Let  
\[
\Pi_E=(\mathrm{KGen}_E,\mathrm{Enc},\mathrm{Dec})
\]
be a symmetric encryption scheme and  
\[
\Pi_M=(\mathrm{KGen}_M,\mathrm{Tag},\mathrm{Vfy})
\]
be a MAC. The composed AE scheme uses independent keys: run
\[
K_E\leftarrow \mathrm{KGen}_E(1^\lambda),\qquad
K_M\leftarrow \mathrm{KGen}_M(1^\lambda),
\]
and output \(K=(K_E,K_M)\). If associated data/nonces are supported, they are included in the MAC input and/or encryption input as specified below; for simplicity I write the plain-message case.

## 1. Encrypt-then-MAC (EtM)

Encryption:
\[
\mathrm{AE\text{-}Enc}_{K_E,K_M}(m):
\quad
C\leftarrow \mathrm{Enc}_{K_E}(m),\quad
T\leftarrow \mathrm{Tag}_{K_M}(C),
\quad \text{output }(C,T).
\]
The MAC is computed on the ciphertext \(C\) (and on associated data, if any).

Decryption:
\[
\mathrm{AE\text{-}Dec}_{K_E,K_M}(C,T):
\quad
\text{if } \mathrm{Vfy}_{K_M}(C,T)=0 \text{ return }\bot;
\]
otherwise compute \(m\leftarrow \mathrm{Dec}_{K_E}(C)\) and return \(m\) (or \(\bot\) if \(\mathrm{Dec}\) fails).

Thus EtM verifies the tag before decrypting. This is the standard “authenticate the ciphertext” composition.

Security intuition: If \(\mathrm{Enc}\) is IND-CPA and the MAC is strongly unforgeable under chosen-message attack (sUF-CMA), then EtM is AE-secure. Privacy follows because the tag is a deterministic function of the ciphertext already given to the adversary. Integrity follows because any valid ciphertext/tag pair not produced by the encryption oracle yields either a MAC forgery on a new ciphertext or a new tag on a previously seen ciphertext, contradicting sUF-CMA.

## 2. MAC-then-Encrypt (MtE)

Encryption:
\[
\mathrm{AE\text{-}Enc}_{K_E,K_M}(m):
\quad
T\leftarrow \mathrm{Tag}_{K_M}(m),\quad
C\leftarrow \mathrm{Enc}_{K_E}(m\Vert T),
\quad \text{output }C.
\]
The tag is computed on the plaintext \(m\) and then encrypted together with \(m\). The encoding \(m\Vert T\) must be unambiguous, e.g. using a fixed-length tag or an explicit length.

Decryption:
\[
\mathrm{AE\text{-}Dec}_{K_E,K_M}(C):
\quad
m\Vert T\leftarrow \mathrm{Dec}_{K_E}(C).
\]
If decryption fails or parsing fails, return \(\bot\). Otherwise check
\[
\mathrm{Vfy}_{K_M}(m,T)=1;
\]
if so return \(m\), else return \(\bot\).

Security intuition: MtE is not generically AE-secure from only IND-CPA encryption and an sUF-CMA MAC. The reason is that integrity is checked only after decryption, and the ciphertext itself is not authenticated. If the encryption scheme admits a new ciphertext decrypting to the same plaintext \(m\Vert T\), then that new ciphertext is valid and was not output by the encryption oracle. Thus MtE requires extra assumptions on the encryption scheme, such as ciphertext unforgeability, non-malleability, or IND-CCA security. Under sufficiently strong encryption assumptions and an sUF-CMA MAC, MtE can be secure; confidentiality follows from IND-CPA of \(\mathrm{Enc}\) because the MAC tag is inside the encrypted plaintext.

## 3. Encrypt-and-MAC (E\&M)

Encryption:
\[
\mathrm{AE\text{-}Enc}_{K_E,K_M}(m):
\quad
C\leftarrow \mathrm{Enc}_{K_E}(m),\quad
T\leftarrow \mathrm{Tag}_{K_M}(m),
\quad \text{output }(C,T).
\]
The ciphertext and the MAC of the plaintext are computed independently and sent together.

Decryption:
\[
\mathrm{AE\text{-}Dec}_{K_E,K_M}(C,T):
\quad
m\leftarrow \mathrm{Dec}_{K_E}(C)
\]
(or return \(\bot\) if decryption fails). Then check
\[
\mathrm{Vfy}_{K_M}(m,T)=1.
\]
If the check succeeds return \(m\), otherwise return \(\bot\).

Security intuition: E\&M is not generically AE-secure. If the MAC is deterministic, then equal plaintexts produce equal tags, so repeated-message queries can immediately break IND-CPA even if \(\mathrm{Enc}\) itself is IND-CPA. Also, the MAC authenticates the plaintext, not the ciphertext; a malleable ciphertext that decrypts to the same plaintext can be combined with the original valid tag to create a new valid ciphertext, breaking INT-CTXT. E\&M can be made secure only under additional assumptions, such as a private/randomized MAC and a strongly non-malleable or CCA-secure encryption scheme.

## Summary

| Composition | Encryption step | MAC input | Decryption order |
|---|---|---|---|
| EtM | \(C=\mathrm{Enc}(m)\), output \((C,T)\) | ciphertext \(C\) | verify tag, then decrypt |
| MtE | \(T=\mathrm{Tag}(m)\), output \(C=\mathrm{Enc}(m\Vert T)\) | plaintext \(m\) | decrypt, then verify tag |
| E\&M | \(C=\mathrm{Enc}(m)\), \(T=\mathrm{Tag}(m)\), output \((C,T)\) | plaintext \(m\) | decrypt, then verify tag |

Among the three, EtM is the robust generic composition: IND-CPA encryption plus an sUF-CMA MAC gives an AE-secure scheme. MtE and E\&M are not secure for arbitrary IND-CPA encryption and MAC schemes without additional assumptions.
