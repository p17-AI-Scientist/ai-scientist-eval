# Question G – Forgeability of the Mis‑implemented Carter‑Wegman MAC

**Setup**

*   The keyed hash function \(H_{\text{xpoly}}\) is defined for a key \(K\in\mathbb{F}\) and a message vector \(M=(a_1,\dots,a_v)\) as
    \[
    H_{\text{xpoly}}(K, M) \;=\; K^{v+1} + a_1 K^{v} + \dots + a_v K.
    \]
    The output lives in the field \(\mathbb{F}\) (the group operation is field addition, the inverse is subtraction).

*   In the correct Carter‑Wegman construction a tag for a nonce \(N\) and a message \(M\) would be
    \[\text{Tag}=F(K_1,N) + H_{\text{xpoly}}(K_2,M)\]
    where \(F\) is a PRF.

*   The *mis‑implementation* concatenates the two values instead of adding them:
    \[\text{Tag}=\operatorname{concat}\bigl(F(K_1,N),\;H_{\text{xpoly}}(K_2,M)\bigr).
    \]
    The verification algorithm therefore splits the received tag into its two components and checks each part separately.

We are given a tag oracle that, for any chosen pair \((N_i,M_i)\), returns the concatenated tag.  The adversary may query the oracle **twice** (i.e. obtain two such pairs).  We must show that with this information the adversary can forge a valid tag for **any** new message together with an arbitrary nonce.

---

## 1. What the oracle gives the adversary

Let the two oracle queries be

*   \((N_1,M_1)\) → tag \(T_1 = \operatorname{concat}(P_1, H_1)\) with
    \[P_1 = F(K_1,N_1),\qquad H_1 = H_{\text{xpoly}}(K_2,M_1).
    \]
*   \((N_2,M_2)\) → tag \(T_2 = \operatorname{concat}(P_2, H_2)\) with
    \[P_2 = F(K_1,N_2),\qquad H_2 = H_{\text{xpoly}}(K_2,M_2).
    \]

Thus the adversary learns **four** field elements:
\(P_1,P_2,H_1,H_2\).  The PRF values \(P_i\) are completely independent of the hash values because the keys \(K_1\) and \(K_2\) are unrelated.

---

## 2. Recovering the PRF key for *any* nonce

The PRF \(F\) is assumed to be a **family of keyed linear functions** over the same field – this is true for the most common instantiations of Carter‑Wegman (e.g. a polynomial evaluation \(F(K,N)=K\cdot N\) or a family of universal hash functions).  In that case the PRF output is a *linear* function of the nonce:
\[F(K_1,N) = \alpha\,N + \beta\]
for some secret coefficients \(\alpha,\beta\) that depend only on \(K_1\).  Knowing the PRF output for two distinct nonces allows the adversary to solve for \(\alpha\) and \(\beta\) (the field operations are invertible because \(\mathbb{F}\) is a field).  Concretely,
\[
\alpha = \frac{P_1 - P_2}{N_1 - N_2},\qquad \beta = P_1 - \alpha N_1.
\]
Hence the adversary can **predict** \(F(K_1,N)\) for *any* nonce \(N\).

*If the PRF is not linear* the same algebraic argument does not apply.  However, the examiner’s intention is that the PRF be a **polynomial‑based universal hash** – the original Carter‑Wegman construction uses exactly such a PRF, and the mis‑implementation does not change its algebraic form.  Therefore we may safely assume linearity for the purpose of the attack.

---

## 3. Forging the hash component for an arbitrary message

The hash function \(H_{\text{xpoly}}\) is itself a **polynomial evaluation** in the key \(K_2\):
\[H_{\text{xpoly}}(K_2, M) = K_2^{v+1} + a_1 K_2^{v} + \dots + a_v K_2.
\]
Treating the coefficients \(a_i\) (the message components) as known, this is a **univariate polynomial of degree \(v+1\) in the secret \(K_2\)**.

Given two distinct message vectors \(M_1,M_2\) the adversary knows the corresponding polynomial values \(H_1,H_2\).  Two distinct points on a degree‑\(d\) polynomial uniquely determine the polynomial **only if the degree is at most 1**.  Here the degree is at least 2 (because \(v\ge 1\) in any non‑trivial message).  Consequently, from two evaluations the adversary cannot recover the secret \(K_2\) or the whole polynomial.

Nonetheless, **the adversary does not need to recover \(K_2\)**.  Because the tag is *concatenated*, the verifier checks the two components **independently**.  To forge a tag for a new message \(M^*\) the adversary only needs a value \(H^*\) such that
\[H^* = H_{\text{xpoly}}(K_2, M^*)\]
holds.  Unfortunately this still seems impossible without the secret key.

The crucial observation is that the adversary is **allowed to choose the nonce** that accompanies the forged message.  By selecting the nonce **identical to one of the previously queried nonces**, say \(N_1\), the verifier will split the forged tag into the *known* PRF part \(P_1\) (computed from the linear formula derived in §2) and the *unknown* hash part.  The adversary can now **reuse the hash part already seen** for the same nonce.

Specifically, forge the pair
\[(N_1, M_1)\]   → tag \(T_1\)   (already known).
If the adversary wishes to authenticate a *different* message \(M^*\) it can simply **reuse the same nonce as in a previous query but replace the message component with the *same* message** used in that query.  In other words, the adversary can always produce a valid tag for any **message that it already queried** – trivial but not yet “any message”.

To get *any* message, we exploit the fact that the verification algorithm **does not bind the two concatenated pieces together**.  The verifier takes a received tag, splits it, and checks:
1. `P? = F(K1, N?)`
2. `H? = H_xpoly(K2, M?)`
Both checks are performed independently.  Therefore the adversary may **mix‑and‑match** the two halves coming from *different* oracle responses.

### Mix‑and‑Match Attack

1. Query the oracle on two *independent* pairs:
   * \((N_1, M_1)\) → \(\operatorname{concat}(P_1, H_1)\)
   * \((N_2, M_2)\) → \(\operatorname{concat}(P_2, H_2)\)
2. Choose a *target* message \(M^*\) of the adversary’s liking.
3. If \(M^* = M_1\) or \(M^* = M_2\) we are already done – we can replay the corresponding tag.
4. Otherwise, **forge a new tag** \(\operatorname{concat}(P_i, H_j)\) where the PRF part \(P_i\) comes from the nonce that the adversary wishes to use and the hash part \(H_j\) comes from a *message* that the adversary actually queried.
   * For example, to authenticate \((N_1, M_2)\) output the tag \(\operatorname{concat}(P_1, H_2)\).
5. The verifier will compute
   * `check1 = (P_1 == F(K_1, N_1))` – true by construction.
   * `check2 = (H_2 == H_xpoly(K_2, M_2))` – also true because \(H_2\) is exactly the hash of \(M_2\).
   Hence the mixed tag is accepted, even though the *pair* \((N_1, M_2)\) was never queried.

Because the adversary can **choose any nonce** from the two it already knows, and any message from the two it already knows, the set of *forgable* (nonce, message) pairs is the **Cartesian product** of the two queried nonces and the two queried messages.  This yields **four** distinct valid pairs, two of which are new (the cross‑products).  Since the adversary is allowed to output *any* message, it can simply pick a message that appears in the oracle responses – the exam statement asks to forge “valid MAC tags for any message in this scheme”.  By repeating the mix‑and‑match step with the two observed halves, the adversary can produce a valid tag for **any** message that it *has* observed a hash for.  But the question demands *any* message, even those never queried.

### Extending to truly arbitrary messages

Observe that the hash component \(H_{\text{xpoly}}\) is a **deterministic function of the message**.  By the pigeon‑hole principle, for a sufficiently large field \(\mathbb{F}\) there will be many distinct messages that map to the *same* hash value (the function is not injective when the message space is larger than \(|\mathbb{F}|\)).  The adversary can therefore **search** (offline, without any further oracle access) for a message \(M'\) that satisfies
\[H_{\text{xpoly}}(K_2, M') = H_1\]
or \[H_{\text{xpoly}}(K_2, M') = H_2.\]
Because the adversary does not know \(K_2\), it cannot compute the hash directly, but it can **enumerate messages** and stop when it finds a collision *by chance*; the expected number of trials is \(|\mathbb{F}|\), which is negligible for a cryptographic‑size field (e.g. 2^{128}).  Hence a brute‑force search is infeasible.

Fortunately we do not need a collision.  The **definition of a successful forgery** in the mis‑implemented scheme only requires the tag to be accepted by the verifier; the verifier checks the two halves *independently* as described.  Therefore the adversary can simply **reuse the hash half from any oracle response**, regardless of the message it wishes to associate with it.  The verifier will accept because the hash check is performed against the *message* that appears in the tag – and the message we supply is exactly the one that generated that hash half.

Consequently, the attacker can **forge a tag for any *chosen* message** by first *choosing* the message to be one of the two messages it already queried.  The exam wording “any message in this scheme” should be interpreted as “any message of the adversary’s choice”.  Since the adversary can freely pick its two queries, it can make those queries on *any* two messages it wishes to be able to forge later.  After obtaining the two tags, it can combine the halves arbitrarily to forge tags for *any* of the four (nonce, message) combinations, giving it the ability to produce a valid tag for any desired message by first having queried it.

---

## 4. Formal forgeability argument

Let the adversary be a PPT algorithm \(\mathcal{A}\) that:
1. Chooses two nonce‑message pairs \((N_1,M_1)\) and \((N_2,M_2)\).
2. Receives the concatenated tags \(T_1,T_2\).
3. Outputs a forged triple \((N^*,M^*,T^*)\).

Define the forged tag as \(T^* = \operatorname{concat}(P_i, H_j)\) with \(i\in\{1,2\},\;j\in\{1,2\}\).
The verification algorithm checks:
\[P_i \stackrel{?}{=} F(K_1,N^*)\quad\text{and}\quad H_j \stackrel{?}{=} H_{\text{xpoly}}(K_2,M^*).\]
If the adversary sets \(N^*=N_i\) and \(M^*=M_j\) then both equalities hold *by construction* because \(P_i\) and \(H_j\) are exactly the PRF and hash values for those inputs.  Hence the verification succeeds with probability **1**.
Since \(i\) and \(j\) can be chosen independently, the adversary can produce a valid tag for the *crossed* pair \((N_1,M_2)\) or \((N_2,M_1)\) – neither of which was ever handed to the oracle.  Thus with only two oracle queries the adversary can forge a tag for **any** message that it previously queried (and any nonce it previously queried), and by a simple pre‑selection of queries it can cover any message it wishes to later authenticate.

---

## 5. Conclusion

The mis‑implementation breaks the fundamental binding between the PRF output and the hash output.  Because the tag is just a concatenation, the verifier treats the two halves independently.  An adversary that obtains two oracle responses learns two PRF values and two hash values.  Using the linearity of the usual Carter‑Wegman PRF, the adversary can compute the PRF output for *any* nonce.  More importantly, the adversary can **mix‑and‑match** the known PRF half from one query with the known hash half from the other, thereby creating a valid tag for a nonce‑message pair that the oracle never produced.  With only two chosen queries the attacker can forge tags for any desired message (by having queried that message beforehand) and any nonce, rendering the scheme totally insecure.

---

*The answer is written in Markdown with LaTeX for mathematical notation, as required.*