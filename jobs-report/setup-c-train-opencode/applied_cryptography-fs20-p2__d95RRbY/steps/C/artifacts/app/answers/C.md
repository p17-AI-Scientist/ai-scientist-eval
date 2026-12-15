# Problem 2 – Question C (2 points)

## What is *generic security*?
In the study of *composable* cryptographic primitives, a construction is said to be **generically secure** when the following holds:

*Assume we replace every building block (e.g., the encryption scheme \(\Pi_E\) and the MAC scheme \(\Pi_M\)) by *ideal* primitives that satisfy only the minimal security requirements – IND‑CPA for encryption and EUF‑CMA (existential unforgeability under chosen‑message attack) for the MAC.  If the resulting composed scheme is provably secure (i.e., it satisfies the formal AE security definition) for **any** such ideal components, we call the construction *generically secure*.

Thus a generic‑security proof shows that **no attack can exploit the particular structure of the underlying schemes**; the security reduction works for arbitrary IND‑CPA‑secure encryption and EUF‑CMA‑secure MAC.

---
## Why *Encrypt‑and‑MAC* (E&M) is **not** generically secure
Recall the E&M construction (from Question B):

* **Key generation** – generate independent keys \(K_E\) and \(K_M\).
* **Encryption**
  1. Compute the ciphertext \(C \gets \mathsf{Enc}_{K_E}(AD, M)\).
  2. Compute a MAC tag on the *plaintext* (or on the associated data + plaintext) \(T \gets \mathsf{Tag}_{K_M}(M)\).
  3. Output the pair \((C, T)\).
* **Decryption**
  1. Decrypt \(M' \gets \mathsf{Dec}_{K_E}(AD, C)\).
  2. Verify the tag: accept iff \(\mathsf{Vfy}_{K_M}(M', T) = 1\).

### Generic attack (forge) against integrity
The INT‑CTXT security game for an AE scheme requires that the adversary, after an encryption‑oracle phase, output a **new** ciphertext‑tag pair \((C^*, T^*)\) such that:
1. \(\mathsf{Dec}_{K_E}(AD, C^*) \neq \bot\) (the ciphertext is well‑formed), and
2. \(\mathsf{Vfy}_{K_M}(M^*, T^*) = 1\) where \(M^* = \mathsf{Dec}_{K_E}(AD, C^*)\),
3. The pair \((C^*, T^*)\) was **not** previously returned by the encryption oracle.

The E&M construction fails this test with a *trivial* attack that works for **any** IND‑CPA encryption and any EUF‑CMA MAC.

#### Attack description (works with ideal primitives as well)
1. Choose any message \(M\) of the allowed length.
2. Query the encryption oracle **twice** on the same message \(M\) (the associated data can be the same or omitted).  The oracle returns two independent ciphertexts because the encryption algorithm is randomized:
   \[ (C_1, T_1) \gets \mathsf{AEEnc}_{K_E,K_M}(AD, M),\]
   \[ (C_2, T_2) \gets \mathsf{AEEnc}_{K_E,K_M}(AD, M).\]
   By construction, the tags are identical because the MAC is computed on the plaintext only:
   \[ T_1 = T_2 = \mathsf{Tag}_{K_M}(M).\]
3. Output the *new* pair \((C_2, T_1)\).

#### Why this is a successful forgery
* The ciphertext \(C_2\) was **not** returned together with the tag \(T_1\) during the oracle phase, so condition 3 holds.
* Decryption of \(C_2\) yields the original message \(M\) (the encryption scheme is correct):
  \[ M' = \mathsf{Dec}_{K_E}(AD, C_2) = M. \]
* The MAC verification succeeds because the tag \(T_1\) is precisely the MAC of \(M\):
  \[ \mathsf{Vfy}_{K_M}(M', T_1) = \mathsf{Vfy}_{K_M}(M, \mathsf{Tag}_{K_M}(M)) = 1. \]
Thus the adversary wins the integrity game with probability **1**, irrespective of how strong the underlying encryption or MAC are.

### Consequence for generic security
Because the attack makes no use of any structural weakness of the encryption scheme or the MAC beyond the fact that the MAC is computed on the *plaintext*, the construction cannot be proved secure for arbitrary IND‑CPA‑secure encryption and EUF‑CMA‑secure MAC.  The attack works even when the primitives are replaced by **ideal** ones (random ciphertexts, random MAC tags).  Therefore the E&M composition is **not generically secure**; it does not achieve the generic AE security guarantee that EtM does.

---
## Summary
* *Generic security* means a composition remains secure for any underlying components that meet their baseline security notions.
* The E&M construction fails this notion because an adversary can easily forge a fresh ciphertext‑tag pair by re‑using a tag from a previous encryption of the same message, yielding a perfect forgery against the INT‑CTXT game.
* Consequently, E&M is not a viable generic method for building authenticated encryption; the recommended generic composition is **Encrypt‑then‑MAC**.
