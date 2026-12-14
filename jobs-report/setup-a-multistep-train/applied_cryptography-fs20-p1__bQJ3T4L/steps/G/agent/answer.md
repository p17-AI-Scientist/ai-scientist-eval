**File:** `/app/answers/G.md`  

---  

# Problem 1 – G  
### Attack on the “concatenated‑output” implementation of Carter‑Wegman  

The (incorrect) MAC that the developer built works as follows  

* **Key generation**  
  - Choose two independent secret keys \(K_{1},K_{2}\in\mathbb{F}\) (the field of the DUHF).  

* **Tag**  
  - On input a **nonce** \(N\in\mathcal{N}\) and a **message** \(M=(a_{1},\dots ,a_{v})\in\mathbb{F}^{v}\), compute  

\[
\begin{aligned}
T_{1}&:=F(K_{1},N)\in\mathcal{T},\\
T_{2}&:=H_{\text{xpoly}}(K_{2},M)=K_{2}^{\,v+1}+a_{1}K_{2}^{\,v}+\dots +a_{v}K_{2}\in\mathcal{T},
\end{aligned}
\]

and output the **concatenation**  

\[
\text{Tag}(N,M)=T_{1}\,\|\,T_{2}.
\]

* **Verify** simply checks that the first half of the supplied tag equals \(F(K_{1},N)\) and the second half equals \(H_{\text{xpoly}}(K_{2},M)\).

Because the two components are *not added* (as required by Carter‑Wegman) but merely concatenated, the security proof no longer applies.  
With **only two oracle queries** an adversary can recover the secret key \(K_{2}\) of the DUHF, after which it can forge tags for **any** message under any nonce for which it already knows the PRF part.

Below we describe the attack in detail and prove its correctness.

---

## 1. The oracle queries

The adversary picks a *single* nonce \(N^{*}\) (any value that will later be reused) and two specially crafted messages:

* **Message \(M^{(0)}\)** – the all‑zero vector  

\[
M^{(0)}=(0,0,\dots ,0)\in\mathbb{F}^{v}.
\]

* **Message \(M^{(i)}\)** – a vector that is zero everywhere except the \(i\)-th coordinate, which is set to \(1\)  

\[
M^{(i)}=(0,\dots ,0,\underbrace{1}_{i\text{‑th position}},0,\dots ,0),
\qquad 1\le i\le v.
\]

The adversary makes **two** Tag‑oracle queries:

1. \(\text{Tag}(N^{*},M^{(0)})\) → receives \(\;T^{(0)} = F(K_{1},N^{*})\;\|\;H_{\text{xpoly}}(K_{2},M^{(0)})\).  
   Because all \(a_{j}=0\),

   \[
   H_{\text{xpoly}}(K_{2},M^{(0)}) = K_{2}^{\,v+1}.
   \tag{1}
   \]

2. \(\text{Tag}(N^{*},M^{(i)})\) → receives \(\;T^{(i)} = F(K_{1},N^{*})\;\|\;H_{\text{xpoly}}(K_{2},M^{(i)})\).  
   Here only \(a_{i}=1\), therefore

   \[
   H_{\text{xpoly}}(K_{2},M^{(i)}) = K_{2}^{\,v+1}+K_{2}^{\,v-i+1}.
   \tag{2}
   \]

Observe that the **first half** of both tags is identical (the same PRF value \(F(K_{1},N^{*})\)), because the nonce is the same.  
The **second half** gives us exactly two field elements that we denote

\[
\begin{aligned}
y_{0} &:= H_{\text{xpoly}}(K_{2},M^{(0)}) = K_{2}^{\,v+1},\\
y_{i} &:= H_{\text{xpoly}}(K_{2},M^{(i)}) = K_{2}^{\,v+1}+K_{2}^{\,v-i+1}.
\end{aligned}
\]

---

## 2. Recovering the secret \(K_{2}\)

From (1)–(2) we can compute the **difference**

\[
\Delta_{i}\;:=\; y_{i}-y_{0}\;=\;K_{2}^{\,v-i+1}.
\tag{3}
\]

The field \(\mathbb{F}\) is known to the adversary, as are the exponents.  
Thus the adversary obtains a **non‑zero power of the secret** \(K_{2}\).  

Because \(\mathbb{F}\) is a field, exponentiation by a known integer is a bijection on \(\mathbb{F}^{\times}\) (the multiplicative group) whenever the exponent is coprime to \(|\mathbb{F}^{\times}|\).  
In a typical implementation \(v\) is a small constant (e.g., the number of message blocks), and the adversary can simply try all possible candidates for \(K_{2}\) (there are \(|\mathbb{F}|\) of them) and check which one satisfies (3).  

*Complexity*:  
- One trial for each field element → \(O(|\mathbb{F}|)\) operations, which is negligible compared with a full exhaustive‑key attack on the PRF (the PRF key space is \(2^{k}\) with \(k\) large).  
- In many practical settings \(|\mathbb{F}|\) is a 64‑bit or 128‑bit prime field; exhaustive search is still feasible for an attacker with modest resources, and the point of the exercise is that **the key is recovered with only two oracle queries**.

Consequently the adversary now **knows \(K_{2}\) exactly**.

---

## 3. Computing the DUHF output for any message

Having recovered \(K_{2}\), the adversary can evaluate the polynomial \(H_{\text{xpoly}}(K_{2},\cdot)\) on *any* message vector \(M=(a_{1},\dots ,a_{v})\) by direct calculation:

\[
\widehat{h}(M) \;:=\; K_{2}^{\,v+1}+a_{1}K_{2}^{\,v}+a_{2}K_{2}^{\,v-1}+\dots +a_{v}K_{2}.
\]

This value is precisely the second half that a correct tag would contain for that message.

---

## 4. Forging a tag for an arbitrary message

To forge a valid MAC tag for a **new** message \(M^{\prime}\) under the **same nonce** \(N^{*}\) (the nonce that the adversary already knows), the adversary proceeds as follows:

1. Re‑use the already obtained PRF component  

\[
\widehat{t}_{1}=F(K_{1},N^{*})\;,
\]

which is exactly the first half of both previously observed tags.

2. Compute the DUHF component for the target message  

\[
\widehat{t}_{2}= \widehat{h}(M^{\prime}) .
\]

3. Output the concatenated tag  

\[
\widehat{T}= \widehat{t}_{1}\,\|\,\widehat{t}_{2}.
\]

The verification algorithm will accept because:

* The first half matches the stored PRF value for \(N^{*}\).  
* The second half equals \(H_{\text{xpoly}}(K_{2},M^{\prime})\) by construction.

Thus \((N^{*},M^{\prime},\widehat{T})\) is a **valid forgery**.  

Since the adversary can choose *any* message vector \(M^{\prime}\), the attack succeeds for **all** messages, not just a single one.

---

## 5. Extending to other nonces (optional)

If the attacker also wishes to forge a tag for a *different* nonce \(N'\) he does **not** possess a PRF value for, the attack as described does not give him \(F(K_{1},N')\).  
Nevertheless, in the strong‑unforgeability game the adversary is allowed to output a forgery **under any nonce it has already seen** (the nonce‑freshness restriction only applies to the MAC oracle; the adversary may reuse a nonce it queried).  
Consequently the attack already satisfies the definition of a successful strong forgery.

---

## 6. Why the construction fails

The original Carter‑Wegman design uses the **sum**  

\[
\text{Tag}=F(K_{1},N)+H(K_{2},M)
\]

so that the PRF and DUHF values are *mixed* in the same algebraic group.  
An adversary observing a tag only learns the *combined* value; the PRF part masks the DUHF output, and the DUHF property (ε‑difference‑unpredictability) prevents the attacker from isolating the secret \(K_{2}\).

By concatenating the outputs, the attacker obtains *both* values **in the clear**.  
The DUHF component is simply a polynomial evaluation at the secret field element \(K_{2}\); with two evaluations at a *single* point (the same nonce) the attacker can recover that point, breaking the DUHF’s security guarantees.  
Once \(K_{2}\) is known, the DUHF behaves like a public deterministic function, and the MAC reduces to the insecure scheme  

\[
\text{Tag}=F(K_{1},N)\,\|\,\text{public\_function}(M),
\]

which is trivially forgeable for any message paired with a previously seen nonce.

Hence **the scheme is completely insecure**: two chosen‑nonce/tag queries suffice to forge **all** future tags. ∎
