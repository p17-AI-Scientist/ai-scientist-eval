Use a Key Derivation Function (KDF) to derive two independent-looking keys from a single master key, with domain separation between the encryption and MAC components.

Let \(K\) be the master key. Choose a KDF
\[
\mathsf{KDF}:\{0,1\}^k\times\{0,1\}^*\to\{0,1\}^{2n}
\]
modeled as a secure pseudorandom function, or use a standard construction such as HKDF. Derive
\[
K_E=\mathsf{KDF}(K,\text{“enc”}),\qquad
K_M=\mathsf{KDF}(K,\text{“mac”}),
\]
where “enc” and “mac” are distinct, fixed labels. If a salt or context is available, it may be included as
\[
K_E=\mathsf{KDF}(K,\text{salt},\text{“enc”}),\qquad
K_M=\mathsf{KDF}(K,\text{salt},\text{“mac”}).
\]
Then use \(K_E\) only for CBC encryption and \(K_M\) only for CBC-MAC.

The earlier attack exploited the relation
\[
T=\mathsf{CBC\text{-}MAC}_K(R\|C)
=
E_K\bigl(E_K(R)\oplus C\bigr),
\]
while
\[
C=E_K(m\oplus R),
\]
so the same block-cipher key appeared in both computations. In particular, encrypting \(0^n\) gave
\[
T=E_K(0^n),
\]
which let the adversary recognize encryptions of \(0^n\) and also forge a valid ciphertext.

After key derivation, the ciphertext is instead
\[
C=E_{K_E}(m\oplus R),
\qquad
T
=
\mathsf{CBC\text{-}MAC}_{K_M}(R\|C)
=
E_{K_M}\bigl(E_{K_M}(R)\oplus C\bigr).
\]
The relation \(T=E_K(0^n)\) no longer holds, because \(T\) is computed under \(K_M\) while \(C\) is computed under \(K_E\). Since \(K_E\) and \(K_M\) are derived with distinct labels, a secure KDF makes them computationally independent. Therefore the distinguisher based on comparing tags of \(0^n\) and \(1^n\) no longer works, and the forged ciphertext \((0^n,T,T)\) is not valid except with negligible probability.

Thus the KDF provides key separation. Under the assumption that the KDF is a secure PRF and the derived keys are used independently, the EtM composition is back within the setting of the generic security result: the encryption component is IND-CPA under \(K_E\), and the MAC component is sEUF-CMA under \(K_M\). Hence the attacks from the same-key example are prevented.
