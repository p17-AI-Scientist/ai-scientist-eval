# Problem 1 – Question G

## Setting
*   $F : \{0,1\}^k \times \mathcal{N} \rightarrow \mathcal{T}$ is a PRF (the first component of the Carter‑Wegman MAC).
*   $H_{\text{xpoly}} : \mathbb{F} \times \mathbb{F}^v \rightarrow \mathbb{F}$ is the polynomial‑based DUHF
    \[ H_{\text{xpoly}}(K, (a_1,\dots,a_v)) = K^{v+1} + a_1 K^{v} + \dots + a_v K .\]
*   The **mis‑implemented** tag algorithm *concatenates* the two values instead of adding them:
    \[ \text{Tag}_{K_1,K_2}(M,N) = \bigl\|F(K_1,N)\bigr\|\bigl\|H_{\text{xpoly}}(K_2,M)\bigr\| .\]
    The verification algorithm simply splits the received tag and checks the two parts separately.
*   The adversary $\mathcal{A}$ gets a **tag oracle** that, on a query $(M,N)$, returns the concatenated value above.
*   $\mathcal{A}$ may adaptively choose the inputs to the oracle.  We show that with **only two** oracle queries it can forge a valid tag for *any* message of its choice.

---

## High‑level attack idea
Because the two components are *independent* and are transmitted in clear, the adversary can:
1. **Recover the DUHF key $K_2$** from two evaluations of the polynomial $H_{\text{xpoly}}$ on the *same* nonce (so that the PRF part is identical and can be ignored).
2. **Reuse the PRF value** obtained for that nonce to build tags for *new* messages.  Since the MAC verification only checks the two parts separately, a tag of the form
   \[F(K_1,N_0)\,\|\,H_{\text{xpoly}}(K_2,M')\]
   is accepted for any $M'$ as long as the nonce $N_0$ is the one used in step 1.  The forged pair $(M',N_0)$ was never queried, satisfying the strong‑unforgeability requirement.

Thus the security collapses to the ability to solve the polynomial equation in $K_2$, which is trivial with two carefully chosen messages.

---

## Recovering $K_2$ from two oracle responses
Pick **one** nonce $N_0$ (any value the attacker likes) and ask the oracle for tags of **two** messages whose vectors are chosen so that the resulting polynomial equations are easy to solve.

### Choice of messages
Let $v\ge 1$ (otherwise the construction is degenerate).  Choose
* $M_0 = (0,0,\dots,0)\;$ (all coefficients $a_i = 0$),
* $M_1 = (1,0,\dots,0)$ – i.e. $a_1=1$ and $a_2=\dots=a_v=0$.
Both messages are paired with the same nonce $N_0$.
The oracle returns
\[
T_0 = \bigl\|F(K_1,N_0)\bigr\|\bigl\|H_{\text{xpoly}}(K_2,M_0)\bigr\|,
\qquad
T_1 = \bigl\|F(K_1,N_0)\bigr\|\bigl\|H_{\text{xpoly}}(K_2,M_1)\bigr\|.
\]
Split each tag into its two halves.  Denote
\[\alpha = F(K_1,N_0)\] (the same in both tags),
\[y_0 = H_{\text{xpoly}}(K_2,M_0) = K_2^{v+1},\]
\[y_1 = H_{\text{xpoly}}(K_2,M_1) = K_2^{v+1} + K_2^{v}.\]
Both $y_0$ and $y_1$ are now known values in the field $\mathbb{F}$.

### Solving for $K_2$
Subtract the two equations:
\[ y_1 - y_0 = K_2^{v}. \]
Hence we immediately obtain $K_2^{v}$.
Taking a $v$‑th root in the field (the field arithmetic is assumed to be efficiently computable) yields $K_2$:
\[ K_2 = \bigl(y_1 - y_0\bigr)^{1/v}. \]
Because $\mathbb{F}$ is a field, the $v$‑th root exists and is unique when $v$ is coprime to $|\mathbb{F}|-1$; if not, the attacker can repeat the experiment with a different pair of messages (e.g., $(0,\dots,0)$ and $(0,1,0,\dots,0)$) to obtain another linear relation and recover $K_2$.
In any case, with only **two** carefully crafted messages the adversary can compute the secret key $K_2$ with probability $1$ (or overwhelming probability when the field size is large enough).

---

## Forging tags for arbitrary messages
Having recovered $K_2$, the adversary can evaluate $H_{\text{xpoly}}(K_2, M')$ for **any** vector $M'\in\mathbb{F}^v$ by simply evaluating the polynomial (a cheap $O(v)$ operation).
The PRF component $\alpha = F(K_1,N_0)$ is already known from the two oracle responses.
Therefore, for an arbitrary target message $M^{*}$ the attacker outputs the forged tag
\[ T^{*} = \bigl\|\alpha\bigr\|\bigl\|H_{\text{xpoly}}(K_2, M^{*})\bigr\| \]
paired with the *same* nonce $N_0$ used in the oracle queries.
The verification algorithm recomputes the two halves independently:
* it checks $F(K_1,N_0) = \alpha$, which holds by construction;
* it checks $H_{\text{xpoly}}(K_2,M^{*})$, which holds because the attacker now knows $K_2$.
Thus the verifier accepts the forged pair $(M^{*},N_0,T^{*})$.
Since $(M^{*},N_0)$ was never queried to the oracle (the adversary only queried $M_0$ and $M_1$ with $N_0$), the attack constitutes a **strong forgery**.

---

## Why two queries suffice
* The *concatenation* leaks the PRF output for the chosen nonce verbatim; the attacker does not need to break the PRF.
* The polynomial DUHF is *deterministic* and, when evaluated on the same secret $K_2$ but on two messages that differ in a single coefficient, yields two values whose difference is a pure power $K_2^{v}$.  This difference directly reveals $K_2$ (up to a cheap root operation).
* Consequently, the security of the correct Carter‑Wegman construction (where the two components are added in a group) is destroyed; the additive mixing hides the PRF value from an adversary who does not know $K_2$, but concatenation makes both components independently observable.

---

## Conclusion
With only **two** oracle queries the attacker can:
1. Extract the PRF output for a chosen nonce.
2. Recover the DUHF secret key $K_2$ by a simple algebraic manipulation of the two polynomial evaluations.
3. Produce valid tags for *any* new message using the recovered $K_2$ and the extracted PRF value.
Hence the mis‑implemented MAC is completely insecure: the forgery probability is essentially $1$ after two queries, demonstrating the critical importance of correctly *adding* the two components rather than concatenating them.
