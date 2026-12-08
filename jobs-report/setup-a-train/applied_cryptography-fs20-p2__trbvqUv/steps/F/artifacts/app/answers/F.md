# Answer to Question F: Using a KDF to separate the keys

The problem in the EtM example is that CBC encryption and CBC-MAC use the **same block-cipher key** \(K\). This creates an algebraic relation between encryption and authentication:
\[
\text{CBC encryption of }0^n\text{ produced }(r,E_K(r)),
\]
while the CBC-MAC of that ciphertext collapsed to
\[
E_K(0^n),
\]
which is independent of \(r\). That constant tag broke confidentiality, and it also allowed the forgery
\[
(0^n,E_K(0^n)).
\]

A Key Derivation Function (KDF) removes this relation by deriving **computationally independent** keys for the two components from a single master key.

## Construction

Let \(K\leftarrow\{0,1\}^\lambda\) be the master key output by the AE scheme’s key-generation algorithm. Model a KDF as a pseudorandom function
\[
\mathrm{KDF}:\{0,1\}^\lambda\times\{0,1\}^*\to\{0,1\}^{2\kappa},
\]
or use two separate evaluations with distinct labels:
\[
K_E=\mathrm{KDF}(K,\text{“enc”}),\qquad
K_M=\mathrm{KDF}(K,\text{“mac”}).
\]
Equivalently, compute
\[
K_E\Vert K_M=\mathrm{KDF}(K,\text{“EtM”}),
\]
where \(\kappa\) is the block-cipher key length. The labels “enc” and “mac” are distinct and fixed; this is **domain separation**.

Then instantiate the EtM scheme of Question D as:

- Encryption uses CBC mode with key \(K_E\).
- The CBC-MAC uses key \(K_M\).
- The master key \(K\) is never used directly in either component.

## Why this fixes the example

Provided \(\mathrm{KDF}\) is a secure PRF, the derived pair \((K_E,K_M)\) is computationally indistinguishable from a pair of independent uniformly random keys. Therefore any adversary that attacks the EtM scheme with derived keys can be converted into an adversary that attacks the same EtM scheme with truly independent keys, plus a PRF distinguisher for the KDF. By the generic EtM security proof from Question D, the independent-key EtM scheme is AE-secure whenever the encryption scheme is IND-CPA and the MAC is sUF-CMA. Hence the derived-key version is also AE-secure.

Concretely, the earlier attacks no longer work:

- **Confidentiality attack fails:** the tag is now computed under \(K_M\), not \(K_E\). For a ciphertext \((r,c)\) with \(c=E_{K_E}(r)\), the CBC-MAC tag is
  \[
  T=E_{K_M}\!\left(c\oplus E_{K_M}(r)\right),
  \]
  which is not a constant independent of \(r\). Thus two encryptions of \(0^n\) no longer have the same tag, so the IND-CPA distinguishing attack based on equal tags fails.

- **Integrity attack fails:** the adversary may still learn a valid tag \(T\) for some ciphertext, but the forged ciphertext \(C^*=(0^n,T)\) is now checked under \(K_M\) while decryption uses \(K_E\). The relation
  \[
  D_K(T)=0^n
  \]
  that made the forgery valid does not hold with two independent keys. Producing a valid new tag under \(K_M\) is exactly a MAC forgery, which is hard by the sUF-CMA assumption.

Thus use of a KDF with distinct labels gives effective key separation, restores the generic-security guarantee for EtM, and prevents the same-key CBC/CBC-MAC attacks from Question E. The KDF should be a secure PRF (or HKDF-style extract-and-expand construction when the master key is not uniformly random); in this setting the master key is already a uniform key from \(\mathrm{KGen}\), so a PRF-based KDF suffices.
