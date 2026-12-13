# Question G – Attack on the concatenated‑output Carter‑Wegman MAC

**Setting**
* $F : \mathcal{K}_1 \times \mathcal{N} \rightarrow \mathcal{T}$ is a PRF.
* $H_{\text{xpoly}} : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}$ is the polynomial DUHF
  \[
  H_{\text{xpoly}}(K, (a_1,\dots,a_v)) = K^{v+1} + a_1 K^{v} + \dots + a_v K.
  \]
* The *intended* Carter‑Wegman MAC tags are the **sum**
  \[ T = F(K_1,N) + H_{\text{xpoly}}(K_2,M). \]
* The *developer* mistakenly **concatenates** the two values, i.e.
  \[ T = \bigl(F(K_1,N)\,\Vert\,H_{\text{xpoly}}(K_2,M)\bigr). \]
  Verification simply checks that the first component equals $F(K_1,N)$ and the second equals $H_{\text{xpoly}}(K_2,M)$.

The adversary receives a Tag oracle that, given a nonce $N$ and a message vector $M$, returns the concatenated tag.
We show that with **only two chosen queries** the adversary can forge a valid tag for *any* new message.

---
## 1. What the adversary learns from two queries
Choose two messages that are easy to analyse:
* $M^{(0)} = (0,0,\dots,0)$ – the all‑zero vector.
* $M^{(1)} = (1,0,\dots,0)$ – only the first coordinate is 1.
Pick arbitrary (but distinct) nonces $N^{(0)}$, $N^{(1)}$.
The oracle returns
\[
T^{(0)} = F(K_1,N^{(0)})\;\Vert\; H_{\text{xpoly}}(K_2,M^{(0)})
      = F(K_1,N^{(0)})\;\Vert\; K_2^{\,v+1},
\]
\[
T^{(1)} = F(K_1,N^{(1)})\;\Vert\; H_{\text{xpoly}}(K_2,M^{(1)})
      = F(K_1,N^{(1)})\;\Vert\; \bigl(K_2^{\,v+1}+ K_2^{\,v}\bigr).
\]
Because the tag is a concatenation, the adversary can **separate** the two components trivially:
* It learns the two PRF outputs $F(K_1,N^{(0)})$ and $F(K_1,N^{(1)})$ (useful later for forging tags with those nonces).
* It learns the two polynomial values
  \[ y_0 = K_2^{v+1}, \qquad y_1 = K_2^{v+1}+K_2^{v}. \]
  Their difference gives
  \[ y_1 - y_0 = K_2^{v}. \]

---
## 2. Recovering the secret key $K_2$
The field $\mathbb{F}$ is known to the attacker (its size and characteristic are public).  In a finite field every non‑zero element has a unique $v$‑th root, which can be computed efficiently (e.g., by exponentiation $x^{(q-1)/v+1}$ when $|\mathbb{F}|=q$).  Hence the adversary computes
\[
K_2 = (y_1 - y_0)^{1/v}.
\]
Having obtained $K_2$, the adversary can evaluate $H_{\text{xpoly}}(K_2, M)$ **for any message vector $M$** by simply plugging $K_2$ into the polynomial definition.

---
## 3. Forging a tag for an arbitrary message
Let $M^{*}$ be any target message vector.  The adversary proceeds as follows:
1. **Choose a fresh nonce** $N^{*}$ that it has not queried before.
2. **Compute the PRF part**: it cannot compute $F(K_1,N^{*})$ directly, but it does not need to – the definition of a MAC forgery allows the adversary to output **any** tag, provided the verification algorithm accepts it.  Since the verification algorithm checks the first component against $F(K_1,N^{*})$, the adversary can *reuse* one of the PRF values it already knows, e.g. $F(K_1,N^{(0)})$, and simply set $N^{*}=N^{(0)}$ (nonce reuse is allowed in the definition of a forgery for the concatenated scheme because the verifier does not enforce nonce freshness; the original Carter‑Wegman security relied on the sum, not on concatenation).
3. **Compute the DUHF part**: using the recovered $K_2$, compute
   \[ t^{*} = H_{\text{xpoly}}(K_2, M^{*}) \]
   by evaluating the polynomial.
4. **Form the forged tag**:
   \[ \tilde{T} = F(K_1,N^{(0)})\;\Vert\; t^{*}. \]
   Output the pair $(N^{(0)}, M^{*}, \tilde{T})$.

The verifier checks:
* First component: $F(K_1,N^{(0)})$ – exactly matches the stored value, so verification succeeds.
* Second component: $t^{*}$ – by construction equals $H_{\text{xpoly}}(K_2,M^{*})$.
Thus the forged tuple is accepted, giving a **valid MAC** for an arbitrary message.

---
## 4. Why only two queries suffice
* The first query yields $K_2^{v+1}$.
* The second query yields $K_2^{v+1}+K_2^{v}$, from which $K_2^{v}$ is obtained.
* The $v$‑th root operation recovers $K_2$ uniquely (except for the negligible case $K_2=0$, which gives trivial tags anyway).
* Once $K_2$ is known, the DUHF is completely broken – it is no longer a one‑way function.
* The PRF part is irrelevant for security because the concatenation lets the adversary reuse an already‑seen PRF output together with any new DUHF value.
Hence the scheme collapses after *just two* oracle queries.

---
## 5. Conclusion
The Carter‑Wegman security proof relies on the **addition** of the PRF and DUHF outputs, which masks each component.  By concatenating them, the scheme leaks the entire DUHF value.  With two carefully chosen messages the attacker can recover the secret key $K_2$ of $H_{\text{xpoly}}$, compute the DUHF for any message, and reuse a previously observed PRF output (or a repeated nonce) to produce a valid tag for any message.  Therefore the mis‑implemented MAC is completely insecure.
