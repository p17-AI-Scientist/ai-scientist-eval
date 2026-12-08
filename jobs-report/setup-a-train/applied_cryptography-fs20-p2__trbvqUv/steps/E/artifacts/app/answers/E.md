# Answer to Question E: EtM with the same key for CBC encryption and CBC-MAC

Let \(E_K:\{0,1\}^n\to\{0,1\}^n\) be a block cipher with key \(K\). Consider the following EtM scheme, in which the **same key \(K\)** is used both for CBC-mode encryption and for CBC-MAC.

## Restricted message space

The EtM scheme supports one-block messages only:
\[
\mathcal M=\{0^n,1^n\}.
\]

For a message \(m\in\{0,1\}^n\):

- **CBC encryption with a random IV:** choose \(r\leftarrow\{0,1\}^n\) uniformly, compute
  \[
  c=E_K(m\oplus r),
  \]
  and set
  \[
  C=(r,c).
  \]
  Decryption is the usual CBC decryption:
  \[
  m=D_K(c)\oplus r.
  \]

- **CBC-MAC over the ciphertext \(C=(r,c)\):** using IV \(0^n\), compute
  \[
  t_1=E_K(r\oplus 0^n)=E_K(r),
  \]
  \[
  t_2=E_K(c\oplus t_1)=E_K(c\oplus E_K(r)).
  \]
  The tag is
  \[
  T=t_2=E_K\bigl(c\oplus E_K(r)\bigr).
  \]

- **EtM encryption:** output \((C,T)=\bigl((r,c),T\bigr)\).

- **EtM decryption:** first verify \(T\) as a CBC-MAC on \(C\). If verification fails, return \(\bot\). Otherwise CBC-decrypt \(C\) and return the resulting message.

With independent keys, CBC encryption with a random IV is IND-CPA secure for this fixed-length message space, and CBC-MAC is sUF-CMA secure for fixed-length two-block messages. The component schemes therefore meet the appropriate standard security notions. The point of the example is that using the **same key** in both components destroys AE security.

---

## 1. Failure of confidentiality: IND-CPA attack

We show that the above EtM scheme is not IND-CPA secure.

For the message \(m=0^n\), the CBC ciphertext is
\[
C=(r,c)=(r,E_K(r)).
\]
The CBC-MAC tag is
\[
T=E_K\bigl(c\oplus E_K(r)\bigr)
=E_K\bigl(E_K(r)\oplus E_K(r)\bigr)
=E_K(0^n).
\]
Thus every encryption of \(0^n\) has the **same tag**
\[
T=E_K(0^n),
\]
independent of the random IV \(r\).

Now consider the following IND-CPA adversary \(\mathcal A\):

1. Query the left-or-right oracle twice on the pair \((0^n,1^n)\).
2. Receive \((C_1,T_1)\) and \((C_2,T_2)\).
3. Output \(1\) if \(T_1\ne T_2\), and output \(0\) if \(T_1=T_2\).

Analyse the two cases.

- If the challenge bit is \(b=0\), both oracle queries encrypt \(0^n\). Hence both tags equal \(E_K(0^n)\), so \(T_1=T_2\) always. The adversary outputs \(0\), which is correct.

- If the challenge bit is \(b=1\), both oracle queries encrypt \(1^n\). For two independently chosen IVs \(r_1,r_2\), the tags are
  \[
  T_i
  =
  E_K\Bigl(E_K(1^n\oplus r_i)\oplus E_K(r_i)\Bigr),
  \qquad i=1,2.
  \]
  For a block cipher modelled as a PRP/ideal cipher, these two tags collide only with negligible probability. Let
  \[
  \delta=\Pr[T_1=T_2\mid b=1]=\mathrm{negl}(n).
  \]
  Then the adversary outputs \(1\) with probability \(1-\delta\), which is correct for \(b=1\).

Therefore
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{EtM}}(\mathcal A)
\ge 1-\delta,
\]
which is non-negligible. In fact, the adversary wins with overwhelming probability. Hence the same-key EtM scheme is **not IND-CPA secure**.

Intuitively, the tag for \(0^n\) is a constant \(E_K(0^n)\), so observing two equal tags reveals that the encrypted messages were \(0^n\).

---

## 2. Failure of integrity: INT-CTXT attack

We show that the same-key EtM scheme is not INT-CTXT secure.

Query the encryption oracle on the message \(0^n\). Receive
\[
(C,T)=\bigl((r,c),T\bigr),
\]
where
\[
c=E_K(r),
\qquad
T=E_K(0^n).
\]
In particular, the adversary learns \(T=E_K(0^n)\).

Now form the **new** ciphertext
\[
C^*=(0^n,T)
\]
and set
\[
T^*=T.
\]
This is a valid EtM ciphertext for the message \(0^n\):

- **CBC decryption of \(C^*=(0^n,T)\):**
  \[
  D_K(T)\oplus 0^n
  =
  D_K(E_K(0^n))
  =
  0^n.
  \]
  So \(C^*\) decrypts to \(0^n\in\mathcal M\).

- **CBC-MAC of \(C^*=(0^n,T)\):**
  \[
  t_1=E_K(0^n\oplus 0^n)=E_K(0^n)=T,
  \]
  \[
  t_2=E_K(T\oplus t_1)=E_K(T\oplus T)=E_K(0^n)=T.
  \]
  Hence the tag \(T^*=T\) is valid.

The forged ciphertext \(C^*\) is new unless the random IV \(r\) in the encryption-oracle answer happened to equal \(0^n\), which occurs with probability \(2^{-n}\). Therefore the adversary wins the INT-CTXT game with probability at least
\[
1-2^{-n}.
\]
Thus
\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(\mathcal B)
\ge 1-2^{-n},
\]
which is non-negligible. Hence the same-key EtM scheme is **not INT-CTXT secure**.

---

## Conclusion

For the restricted message space \(\mathcal M=\{0^n,1^n\}\), the EtM composition of CBC encryption and CBC-MAC using the **same key** is insecure as an AE scheme:

- It is **not IND-CPA secure**, because encryptions of \(0^n\) always carry the constant tag \(E_K(0^n)\).
- It is **not INT-CTXT secure**, because from one encryption of \(0^n\) the adversary learns \(E_K(0^n)\) and can construct the new valid ciphertext
  \[
  C^*=(0^n,E_K(0^n))
  \]
  with tag \(E_K(0^n)\).

This demonstrates that EtM is only generically secure when the encryption and MAC keys are **independent**. Reusing the same key in CBC encryption and CBC-MAC can break both confidentiality and integrity.
