Let \(E_K:\{0,1\}^n\to\{0,1\}^n\) be a block cipher and fix a nonzero block \(\Delta\in\{0,1\}^n\setminus\{0^n\}\). We use the same key \(K\) for both CBC encryption and CBC-MAC.

### The EtM example

**Message space.** We restrict to one-block messages
\[
\mathcal M=\{0^n,\Delta\}.
\]
(Equivalently, use any two distinct one-block messages.) For definiteness we describe a nonce-based CBC encryption where the nonce is used as the IV. If randomized CBC is preferred, replace the nonce by a fresh random IV; the attacks below still work, with a negligible collision probability in the randomized variant.

For a message \(M\in\mathcal M\) and nonce \(N\in\{0,1\}^n\), CBC encryption gives
\[
C_0=N,\qquad C_1=E_K(M\oplus N),
\]
so the CBC ciphertext is \((C_0,C_1)=(N,C_1)\).

The EtM tag is the CBC-MAC of the ciphertext \((N,C_1)\) with zero initial IV:
\[
Z_0=E_K(N),\qquad
T=E_K(C_1\oplus Z_0).
\]
Thus the EtM ciphertext is
\[
(N,C_1,T).
\]
Decryption first verifies the CBC-MAC on \((N,C_1)\); if it is valid, it outputs
\[
M=E_K^{-1}(C_1)\oplus N.
\]
If the MAC does not verify, it outputs \(\bot\).

With independent keys, CBC encryption with a fresh IV is IND-CPA secure on this one-block message space, and CBC-MAC on fixed two-block messages is sUF-CMA secure under the PRP assumption on \(E_K\). The problem is precisely that here the same key \(K\) is used in both components.

---

## Confidentiality failure

We give an IND-CPA adversary with advantage \(1\).

First, query the encryption oracle on \(M=0^n\) with any nonce \(N_0\). It receives
\[
(N_0,\ C_1^{(0)},\ T^{(0)})
\]
where
\[
C_1^{(0)}=E_K(N_0)
\]
and
\[
T^{(0)}=E_K\bigl(C_1^{(0)}\oplus E_K(N_0)\bigr)
=E_K(E_K(N_0)\oplus E_K(N_0))
=E_K(0^n).
\]
Set
\[
D:=T^{(0)}=E_K(0^n).
\]
Notice that \(D\) is independent of \(N_0\).

Now submit the challenge plaintext pair
\[
M_0=0^n,\qquad M_1=\Delta
\]
with a fresh nonce \(N^*\), and receive \((N^*,C^*,T^*)\).

The adversary outputs
\[
b'=
\begin{cases}
0,&T^*=D,\\
1,&T^*\neq D.
\end{cases}
\]

If \(b=0\), then \(M_b=0^n\), so exactly as above,
\[
T^*=E_K(0^n)=D,
\]
and the adversary outputs \(0\).

If \(b=1\), then \(M_b=\Delta\). The ciphertext block is
\[
C^*=E_K(\Delta\oplus N^*).
\]
The tag is
\[
T^*=E_K\bigl(C^*\oplus E_K(N^*)\bigr).
\]
Since \(\Delta\neq 0^n\), we have \(\Delta\oplus N^*\neq N^*\). Because \(E_K\) is a permutation,
\[
E_K(\Delta\oplus N^*)\neq E_K(N^*),
\]
so
\[
C^*\oplus E_K(N^*)\neq 0^n.
\]
Again using injectivity of \(E_K\),
\[
T^*=E_K(C^*\oplus E_K(N^*))\neq E_K(0^n)=D.
\]
Hence the adversary outputs \(1\).

Thus
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{EtM}}(\mathcal A)=1.
\]
So the EtM construction with the same key is completely insecure for confidentiality.

---

## Integrity failure

We give an INT-CTXT adversary with advantage \(1\).

Choose distinct nonces \(N_0,N_1\) such that
\[
N_0\neq N_1,\qquad N_0\neq \Delta\oplus N_1.
\]
This is easy because only finitely many forbidden values are excluded.

First query the encryption oracle on \(M=0^n\) with nonce \(N_0\). It receives
\[
(N_0,\ E_K(N_0),\ D)
\]
where
\[
D=E_K(0^n).
\]
Next query the encryption oracle on \(M=\Delta\) with nonce \(N_1\). It receives
\[
(N_1,\ C_1,\ T_1)
\]
where
\[
C_1=E_K(\Delta\oplus N_1).
\]

Now set
\[
N^*:=\Delta\oplus N_1,\qquad C^*:=C_1,\qquad T^*:=D.
\]
We output the ciphertext
\[
(N^*,C^*,T^*).
\]

We verify that this is a valid EtM ciphertext. For MAC verification on \((N^*,C^*)\), compute
\[
Z_0=E_K(N^*)=E_K(\Delta\oplus N_1)=C_1=C^*.
\]
Therefore
\[
T'=E_K(C^*\oplus Z_0)
=E_K(C^*\oplus C^*)
=E_K(0^n)
=D=T^*.
\]
So the MAC verifies.

Also, decryption gives
\[
M=E_K^{-1}(C^*)\oplus N^*
=E_K^{-1}(E_K(\Delta\oplus N_1))\oplus(\Delta\oplus N_1)
=(\Delta\oplus N_1)\oplus(\Delta\oplus N_1)
=0^n\neq\bot.
\]
Thus \((N^*,C^*,T^*)\) decrypts successfully.

It remains to check that this ciphertext is new. It was not the answer to the \(M=\Delta\) query because
\[
N^*=\Delta\oplus N_1\neq N_1,
\]
since \(\Delta\neq 0^n\). It was not the answer to the \(M=0^n\) query because we chose \(N_0\neq \Delta\oplus N_1=N^*\). Hence \((N^*,C^*,T^*)\) is a previously unseen valid ciphertext.

Therefore
\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(\mathcal A)=1.
\]
The construction completely fails ciphertext integrity.

---

## Conclusion

Using the same key for CBC encryption and CBC-MAC in encrypt-then-MAC is not generically secure. For the restricted one-block message space
\[
\mathcal M=\{0^n,\Delta\},
\]
the EtM construction above is broken in both required senses:

- an IND-CPA adversary has advantage \(1\), using the fact that the tag of \(0^n\) is the constant \(E_K(0^n)\);
- an INT-CTXT adversary has advantage \(1\), using the same-key relation between a CBC ciphertext block and the CBC-MAC chaining values to forge a valid ciphertext for \(0^n\).

Hence EtM does not in general provide AE security when the encryption and MAC keys are reused.
