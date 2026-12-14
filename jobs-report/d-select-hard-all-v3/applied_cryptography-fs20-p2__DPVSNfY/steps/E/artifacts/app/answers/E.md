# Question E – Failure of Encrypt‑then‑MAC with Key Reuse (5 points)

**Construction under consideration**

* **Block cipher**: a fixed‑key PRP $E_K:\{0,1\}^{128}\to\{0,1\}^{128}$.
* **Encryption**: CBC‑mode with **IV = 0\!^{{128}}** (deterministic for simplicity).  For a two‑block plaintext $M = M_1\|M_2$ the ciphertext is
  $$\begin{aligned}
  C_1 &= E_K(M_1),\\
  C_2 &= E_K(M_2\oplus C_1),
  \end{aligned}$$
  and the ciphertext is $C = C_1\|C_2$.
* **MAC**: CBC‑MAC computed *over the ciphertext* $C$ with **the same key $K$** and with a zero IV (the standard definition of CBC‑MAC).
  $$\begin{aligned}
  T_1 &= E_K(C_1),\\
  T   &= E_K(C_2\oplus T_1).
  \end{aligned}$$
* **Encrypt‑then‑MAC (EtM)**: output the pair $(C,T)$.

We deliberately **reuse the key $K$** for both the encryption and the MAC.  The message space is **restricted to exactly two 128‑bit blocks**; no associated data and the IV is fixed to zero.  This restriction makes the algebraic relations easy to analyse while still being non‑trivial.

---

## 1. Integrity attack (forgery)

Take two messages $M$ and $M'$ of the allowed form and obtain their encrypt‑then‑mac pairs from the encryption oracle:

* $M = 0^{128}\|0^{128}$
  * $C_1 = E_K(0^{128})$
  * $C_2 = E_K(0^{128}\oplus C_1)=E_K(C_1)$
  * $T = E_K(C_2\oplus E_K(C_1)) = E_K(E_K(C_1)\oplus E_K(C_1)) = E_K(0^{128}) = C_1$
  * Hence the tag equals the **first ciphertext block**: $T = C_1$.

* $M' = X\|0^{128}$ for an *arbitrary* first block $X$ (chosen by the attacker).  Let the corresponding ciphertext be $C'_1=E_K(X)$ and $C'_2=E_K(0^{128}\oplus C'_1)=E_K(C'_1)$.  The MAC for this ciphertext is
  $$T' = E_K(C'_2\oplus E_K(C'_1)) = E_K(E_K(C'_1)\oplus E_K(C'_1)) = E_K(0^{128}) = C'_1.$$
  Again the tag equals the first ciphertext block.

**Forgery:**  The adversary now builds a *new* ciphertext $\tilde C = C'_1\|C_2$ and uses the tag $\tilde T = C'_1$.
Because of the computation above, $\tilde T$ is a *valid* CBC‑MAC on $\tilde C$ under the same key $K$:
$$\tilde T = E_K(\tilde C_2 \oplus E_K(\tilde C_1)) = E_K(C_2 \oplus E_K(C'_1)),$$
but $C_2 = E_K(C_1)$ and $E_K(C'_1)=C'_2$, so the expression reduces to $E_K(0^{128})$, which is exactly $C'_1 = \tilde T$.
Thus the pair $(\tilde C,\tilde T)$ passes verification **without ever having been produced by the encryption oracle**.

*Adversarial advantage against INT‑CTXT:*  The forging probability is 1 (the attack always succeeds), so
$$\operatorname{Adv}^{\text{INT‑CTXT}} = 1,$$
which is non‑negligible.

---

## 2. Confidentiality attack (IND‑CPA break)

From the previous observation we have a deterministic relationship:
$$T = \text{first block of } C.$$
Hence the tag leaks the first ciphertext block directly.  Since CBC encryption with a **fixed IV** is a deterministic permutation, knowledge of $C_1$ reveals $M_1$ as
$$M_1 = E_K^{-1}(C_1).$$
The adversary does not know $K$, but in the IND‑CPA game the challenger gives the adversary a challenge ciphertext $C^* = C^*_1\|C^*_2$ together with its tag $T^* = C^*_1$.
The adversary simply **outputs the guess** $b' = 0$ if $T^*$ equals the first block of the encryption of $M_0$, and $b'=1$ otherwise.  Because $T^*$ *is* that first block, the guess is always correct:
$$\Pr[b'=b]=1.$$
Hence the IND‑CPA advantage is
$$\operatorname{Adv}^{\text{IND‑CPA}} = \big|\Pr[b'=b]-1/2\big| = 1/2,$$
which is constant and therefore non‑negligible.

---

## 3. Summary of the failure

* **Key reuse** creates a structural identity between the CBC‑encryption output and the CBC‑MAC input.  In the restricted two‑block, zero‑IV setting the tag collapses to the first ciphertext block.
* This identity yields **(i)** a trivial forgery (integrity broken) and **(ii)** a leakage of the first ciphertext block (confidentiality broken).
* Both attacks succeed with probability 1 (or ½ in the IND‑CPA game, which is still non‑negligible), demonstrating that the EtM construction **does not** provide authenticated‑encryption security when the same symmetric key is used for encryption and for CBC‑MAC.

---

### Message space supported by the example
The attack works for the message space
$$\mathcal M = \{M_1\|M_2 \mid M_1,M_2 \in \{0,1\}^{128}\},$$
i.e. **all two‑block plaintexts** (no associated data, IV fixed to $0^{128}$).  The construction is insecure even on this very small, highly structured space, which is sufficient to refute the generic claim that EtM is always secure under key reuse.
