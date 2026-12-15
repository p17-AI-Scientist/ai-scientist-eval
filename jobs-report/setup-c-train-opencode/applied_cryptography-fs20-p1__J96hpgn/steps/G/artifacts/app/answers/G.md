# Problem 1 – Question G

## Vulnerable construction
The developer incorrectly implements the MAC tag as the **concatenation** of the two independent components

$$\text{Tag}_{K_1,K_2}(N,M) = \underbrace{F(K_1,N)}_{\text{PRF part}} \;\|\; \underbrace{H_{\text{xpoly}}(K_2, M)}_{\text{DUHF part}}$$
where $\|$ denotes byte‑wise concatenation (PRF output followed by the polynomial‑hash output).  Verification recomputes the same concatenation and checks equality.

Because the two parts are independent, an adversary that can recover the secret key of the DUHF component can compute the second half of a tag for **any** message, and it can obtain the first half for **any** nonce simply by issuing a tag query for that nonce (the message used in the query does not affect the PRF part).  Hence the security of the whole MAC collapses to the ability to recover the DUHF key $K_2$.

---

## The DUHF $H_{\text{xpoly}}$
For a field $\mathbb{F}$ and a message vector $\mathbf{a}= (a_1,\dots,a_v)$,

$$H_{\text{xpoly}}(K,\mathbf{a}) = K^{v+1} + a_1 K^{v} + a_2 K^{v-1}+ \dots + a_v K.$$

Viewed as a polynomial in the *unknown* key $K$, the coefficients are completely under the attacker’s control through the chosen message vector $\mathbf{a}$.

---

## Attack (only two tag queries)
The adversary selects two deliberately simple messages that make the resulting equations easy to solve for $K_2$.

1. **First query – zero vector**
   $$M_0 = (0,0,\dots,0).$$
   The tag returned is
   $$T_0 = F(K_1,N_0) \| H_{\text{xpoly}}(K_2, M_0) = F(K_1,N_0) \| K_2^{\,v+1}.$$
   From the second half the adversary learns
   $$y_0 = K_2^{\,v+1}.$$

2. **Second query – unit vector**
   $$M_1 = (1,0,\dots,0).$$
   The tag returned is
   $$T_1 = F(K_1,N_1) \| H_{\text{xpoly}}(K_2, M_1)$$
   $$= F(K_1,N_1) \| \bigl(K_2^{\,v+1} + 1\cdot K_2^{\,v}\bigr).$$
   The second half gives the value
   $$y_1 = K_2^{\,v+1} + K_2^{\,v} = y_0 + K_2^{\,v}.$$
   Hence the adversary can compute
   $$K_2^{\,v} = y_1 - y_0.$$   Since the field operations are public, the adversary now knows both $K_2^{\,v+1}$ and $K_2^{\,v}$.

   **Recovering $K_2$**
   In any field the mapping $x \mapsto x^{v}$ is injective for $v$ coprime to $|\mathbb{F}|-1$ (e.g., when $\mathbb{F}=\mathbb{F}_{2^m}$ and $v$ is odd).  In the usual setting of Carter‑Wegman, $v$ is a small constant (the length of the message vector) and the field size is large, so the $v$‑th root can be efficiently computed (by exponentiation to the modular inverse of $v$).  Consequently the adversary obtains the key $K_2$ outright:
   $$K_2 = (K_2^{\,v})^{1/v}.$$   Even when a direct root is not trivial, knowing both $K_2^{v}$ and $K_2^{v+1}=K_2\cdot K_2^{v}$ yields
   $$K_2 = \frac{K_2^{v+1}}{K_2^{v}} = \frac{y_0}{K_2^{v}}.$$
   Thus $K_2$ is recovered with negligible effort.

---

## Forging arbitrary tags
Once $K_2$ is known, the adversary can compute $H_{\text{xpoly}}(K_2, M)$ for **any** message $M$.

* To forge a tag for a *new* nonce $N^*$ and an arbitrary message $M^*$, the adversary simply queries the tag oracle once with nonce $N^*$ (the message in that query can be anything) and obtains the PRF component $F(K_1,N^*)$.  It then concatenates this value with the freshly computed $H_{\text{xpoly}}(K_2, M^*)$ to produce a valid tag:
$$\text{Tag}_{K_1,K_2}(N^*,M^*) = F(K_1,N^*) \| H_{\text{xpoly}}(K_2, M^*).$$

* If the attacker wishes to forge a tag for a *previously used* nonce $N_j$, it already knows the corresponding PRF value $F(K_1,N_j)$ from the original tag query.  By recomputing $H_{\text{xpoly}}(K_2, M^*)$ for any desired message $M^*$ and concatenating, it produces a valid tag for the same nonce but a new message.

Thus, with only **two** oracle queries the adversary can recover the DUHF key and consequently forge valid MAC tags for **any** nonce/message pair.  The scheme is therefore completely insecure.

---

## Summary
- The correct Carter‑Wegman construction adds the PRF and DUHF outputs in the group $\mathcal{T}$, which forces the two components to interact and prevents the attacker from separating them.
- By merely concatenating the outputs, the two components become independent.  The DUHF part leaks algebraic relations that allow recovery of the secret key $K_2$ from two carefully chosen tags.
- Once $K_2$ is known, the attacker can compute the hash for any message and obtain the PRF part for any nonce via a single tag query, yielding a trivial forgery strategy.
