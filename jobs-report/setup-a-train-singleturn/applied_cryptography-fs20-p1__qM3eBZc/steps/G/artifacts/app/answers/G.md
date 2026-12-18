**/app/answers/G.md**

# Problem G – Forgery attack on the “concatenated” Carter‑Wegman MAC  

The Carter‑Wegman construction should output a *single* value  

\[
\text{Tag}(K_1,K_2,N,M)=F(K_1,N)\;+\;H(K_2,M) \in\mathcal T ,
\]

i.e. the two independent values are **added** (or XOR’ed) in the tag.  
The developer mistakenly concatenates the two values instead:

\[
\boxed{\;\text{Tag}(K_1,K_2,N,M)=\bigl(F(K_1,N)\;\|\;H_{x\text{poly}}(K_2,M)\bigr)\;}
\]

and the verification algorithm checks the two components separately.

The following attack shows that, with only **two** oracle queries, an adversary can forge a valid tag for **any** message of his choice.

--------------------------------------------------------------------

## 1.  The primitives

* **PRF** \(F:\{0,1\}^{k}\times\mathcal N\rightarrow\mathcal T\).  
  The adversary never learns the key \(K_1\); the only thing it can obtain
  from the oracle is the *raw* PRF output for a chosen nonce.

* **DUHF** \(\displaystyle H_{x\text{poly}}(K,(a_1,\dots ,a_v))
     = K^{\,v+1}+a_1K^{\,v}+a_2K^{\,v-1}+\dots +a_vK\)  

  where the key \(K\) is an element of a finite field \(\mathbb F\) (the
  field size is at least \(|\mathbb F|>2\)).  
  For a *fixed* message vector \(\mathbf a\), the map  
  \(K\mapsto H_{x\text{poly}}(K,\mathbf a)\) is a univariate polynomial of
  degree \(v+1\) over \(\mathbb F\).

--------------------------------------------------------------------

## 2.  Choice of two special messages

Pick a message length \(v\) (the length used by the legitimate system) and
choose the following two vectors

\[
\begin{aligned}
\mathbf m_0 &:= (0,0,\dots ,0)\in\mathbb F^{\,v},\\
\mathbf m_1 &:= (1,0,\dots ,0)\in\mathbb F^{\,v}.
\end{aligned}
\]

For these vectors the hash evaluates to

\[
\begin{aligned}
H_{x\text{poly}}(K,\mathbf m_0) &= K^{\,v+1},\\[2mm]
H_{x\text{poly}}(K,\mathbf m_1) &= K^{\,v+1}+K^{\,v}=K^{\,v}(K+1).
\end{aligned}
\tag{1}
\]

--------------------------------------------------------------------

## 3.  Two oracle queries

The adversary selects **any** two distinct nonces, say \(N_0,N_1\), and
asks the tag oracle for the pairs \((N_0,\mathbf m_0)\) and \((N_1,\mathbf
m_1)\).

The oracle returns the concatenated tags

\[
\begin{aligned}
\text{Tag}_0 &= \bigl( \underbrace{F(K_1,N_0)}_{\alpha_0}\;\|\;
               \underbrace{H_{x\text{poly}}(K_2,\mathbf m_0)}_{\beta_0}\bigr),\\[1mm]
\text{Tag}_1 &= \bigl( \underbrace{F(K_1,N_1)}_{\alpha_1}\;\|\;
               \underbrace{H_{x\text{poly}}(K_2,\mathbf m_1)}_{\beta_1}\bigr).
\end{aligned}
\]

Thus the adversary knows the four field elements \(\alpha_0,\alpha_1\) (the
PRF parts) and \(\beta_0,\beta_1\) (the hash parts).

--------------------------------------------------------------------

## 4.  Recovering the secret key \(K_2\) of the DUHF

From (1) we have  

\[
\beta_0 = K_2^{\,v+1},\qquad
\beta_1 = K_2^{\,v+1}+K_2^{\,v}.
\]

Hence  

\[
\beta_1-\beta_0 = K_2^{\,v}\neq 0
\quad\text{(the field has no zero‑divisors and \(K_2\neq 0\) with overwhelming probability)}.
\]

Consequently  

\[
\boxed{ \;K_2 = \beta_0\;(\beta_1-\beta_0)^{-1}\;}
\tag{2}
\]

because  

\[
\beta_0(\beta_1-\beta_0)^{-1}
      = K_2^{\,v+1}\bigl(K_2^{\,v}\bigr)^{-1}
      = K_2 .
\]

All operations are performed in the field \(\mathbb F\); the inverse exists
since \(\beta_1-\beta_0\neq 0\) except with negligible probability (the case
\(K_2=0\) can be handled separately, but then the hash is identically zero
and the attack is even simpler).

Thus with **only two tag queries** the adversary has recovered the hidden
key \(K_2\) of the polynomial‑hash function.

--------------------------------------------------------------------

## 5.  Computing the hash for *any* message

Knowing \(K_2\), the adversary can evaluate the polynomial
\(H_{x\text{poly}}(K_2,\cdot)\) on *any* vector \(\mathbf m\in\mathbb F^{\,v}\) by
direct substitution – a trivial \(\mathcal O(v)\) computation.

--------------------------------------------------------------------

## 6.  Forging a tag for an arbitrary message

Pick **one** of the previously used nonces, say \(N_0\).  
The adversary already knows the correct PRF value \(\alpha_0 = F(K_1,N_0)\),
because it was revealed by the first oracle answer.

For a target message \(\mathbf m^{\*}\) (any vector of length \(v\)) the
adversary computes

\[
\gamma^{\*}=H_{x\text{poly}}(K_2,\mathbf m^{\*})
\]

using the recovered \(K_2\).  
He then outputs the forged tag

\[
\boxed{\text{Tag}^{\*}= \bigl(\alpha_0\;\|\;\gamma^{\*}\bigr)} ,
\]
together with nonce \(N_0\).

The verification algorithm, which checks the two components **separately**, will
accept because:

* the PRF part matches the stored value for nonce \(N_0\);
* the hash part is exactly \(H_{x\text{poly}}(K_2,\mathbf m^{\*})\), which the
  verifier computes using the same secret key \(K_2\).

No knowledge of the PRF key \(K_1\) is required for the forgery; the attacker
re‑uses a PRF value that was already disclosed.

--------------------------------------------------------------------

## 7.  Why the attack works – comparison with the correct construction

In the correct Carter‑Wegman MAC the tag is the **sum**  

\[
t = F(K_1,N) + H_{x\text{poly}}(K_2,M),
\]

so a single oracle answer reveals only the *sum* of the two secret values.
Recovering either secret would require solving a hidden‑value equation
involving the unknown PRF output, which is assumed hard (the PRF is
pseudorandom).  

By concatenating the two values, the implementation exposes *both* secret
components *independently*. The polynomial‑hash component becomes a
**stand‑alone** keyed function, and with two evaluations the key can be
recovered exactly as shown above. Once the hash key is known, the attacker can
forge tags for any message while re‑using any previously observed PRF output.
Hence the scheme collapses to a trivial “lookup + polynomial evaluation”
and provides no security at all.

--------------------------------------------------------------------

## 8.  Formal statement of the attack

> **Theorem.**  
> Let the MAC be defined by  
> \(\text{Tag}(K_1,K_2,N,M)=F(K_1,N)\,\|\,H_{x\text{poly}}(K_2,M)\).  
> An adversary that obtains tags for the two pairs  
> \((N_0,\mathbf m_0)\) and \((N_1,\mathbf m_1)\) (with the messages defined
> above) can, with overwhelming probability, produce a valid tag for
> *any* fresh message \(\mathbf m^{\*}\) under a *previously used* nonce
> \(N_0\).  
> Consequently the scheme does **not** satisfy even existential
> unforgeability under chosen‑message attacks.

*Proof.*  The construction in Sections 1‑6 exactly describes a polynomial‑time
algorithm that, after two oracle queries, outputs a pair \((N_0,\text{Tag}^{\*})\)
such that the verification algorithm accepts. ∎

--------------------------------------------------------------------

**Conclusion.**  
The mis‑implemented “concatenated” Carter‑Wegman MAC is completely broken:
two adaptive tag queries suffice to recover the hidden DUHF key and to forge
valid MACs for arbitrary messages. This demonstrates the importance of
implementing the additive combination (or any other *binding* operation) as
prescribed, rather than exposing the two components separately.
