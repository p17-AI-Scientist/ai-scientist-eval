Let \(E_K:\{0,1\}^n\to\{0,1\}^n\) be a secure block cipher, and let the same key \(K\) be used for both CBC encryption and CBC-MAC. Consider the restricted message space of exactly one-block messages
\[
\mathcal M=\{0,1\}^n,
\]
and in particular the attacks use \(0^n\) and \(1^n\).

For a one-block message \(m\in\{0,1\}^n\), CBC encryption with a random IV \(R\gets\{0,1\}^n\) gives the two-block ciphertext
\[
c=(R,C),\qquad C=E_K(m\oplus R).
\]
The EtM construction authenticates this ciphertext using CBC-MAC with the same key \(K\) and zero initial vector. Since \(c\) has exactly two blocks, the tag is
\[
T
=
\mathsf{CBC\text{-}MAC}_K(R\|C)
=
E_K\bigl(E_K(R)\oplus C\bigr).
\]
Thus the EtM ciphertext is
\[
(R,\;C,\;T).
\]

The component schemes meet the usual security notions: CBC encryption with a random IV on fixed-length one-block messages is IND-CPA if \(E_K\) is a secure PRP, and CBC-MAC on fixed-length two-block messages is EUF-CMA if \(E_K\) is a secure PRP/PRF. Nevertheless, because the same key is used in both components, the composed EtM scheme is not AE-secure.

## Confidentiality failure

Observe first that for the message \(m=0^n\), we have
\[
C=E_K(0^n\oplus R)=E_K(R),
\]
so the CBC-MAC tag is
\[
T
=
E_K\bigl(E_K(R)\oplus E_K(R)\bigr)
=
E_K(0^n).
\]
Hence every encryption of \(0^n\) has tag \(E_K(0^n)\), independent of the IV.

An IND-CPA adversary proceeds as follows:

1. Query the encryption oracle on \(0^n\), obtaining a ciphertext with tag
   \[
   T_0=E_K(0^n).
   \]
2. Ask the left-or-right challenge on
   \[
   m_0=0^n,\qquad m_1=1^n,
   \]
   and receive challenge ciphertext \((R^*,C^*,T^*)\).
3. If \(T^*=T_0\), output \(0\); otherwise output \(1\).

If the challenge bit is \(b=0\), then \(m_b=0^n\), so the tag is always \(T_0\). Thus the adversary is always correct.

If the challenge bit is \(b=1\), then \(m_b=1^n\) and
\[
T^*
=
E_K\bigl(E_K(R^*)\oplus E_K(1^n\oplus R^*)\bigr).
\]
For this to equal \(T_0=E_K(0^n)\), since \(E_K\) is a permutation we would need
\[
E_K(R^*)\oplus E_K(1^n\oplus R^*)=0^n,
\]
i.e.
\[
E_K(R^*)=E_K(1^n\oplus R^*).
\]
Again by injectivity of \(E_K\), this gives
\[
R^*=1^n\oplus R^*,
\]
which is impossible for binary strings because \(1^n\neq 0^n\). Therefore \(T^*\neq T_0\) whenever \(b=1\).

So the adversary distinguishes the two cases perfectly and has IND-CPA advantage \(1\). Thus the EtM scheme fails confidentiality.

## Integrity failure

Now query the encryption oracle on \(0^n\) once more. It returns
\[
(R,\;C,\;T),
\qquad
C=E_K(R),
\qquad
T=E_K(0^n).
\]
The adversary now forges the ciphertext
\[
c^*=(0^n,\;T),
\qquad
t^*=T.
\]
In other words, it submits the EtM ciphertext
\[
(0^n,\;T,\;T).
\]
Check validity:

- CBC-MAC on \(c^*=0^n\|T\) is
  \[
  E_K\bigl(E_K(0^n)\oplus T\bigr)
  =
  E_K(T\oplus T)
  =
  E_K(0^n)
  =
  T.
  \]
  So the tag \(t^*\) is valid.
- CBC decryption of \(c^*\) gives
  \[
  D_K(T)\oplus 0^n
  =
  D_K(E_K(0^n))
  =
  0^n.
  \]
  So \(c^*\) is a valid encryption of \(0^n\).

The forged ciphertext is new unless the encryption oracle happened to choose \(R=0^n\). That event has probability \(2^{-n}\). Therefore the INT-CTXT adversary wins with probability at least
\[
1-2^{-n},
\]
which is non-negligible. Hence the EtM scheme also fails integrity.

Thus, with the same key reused between CBC encryption and CBC-MAC, the EtM composition fails to provide AE security: it is neither IND-CPA secure nor INT-CTXT secure.
