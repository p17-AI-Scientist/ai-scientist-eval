# Problem 1 – Question G

**Setting.**
The correct Carter‑Wegman MAC would compute a tag as
\[ T = F(K_1,N) \; + \; H_{\text{xpoly}}(K_2, M) \]
where “$+$” is a group operation on the tag space.  The developer mistakenly **concatenates** the two independent outputs, i.e.
\[ T = \bigl( F(K_1,N) \;\|\; H_{\text{xpoly}}(K_2, M) \bigr) .\]
Verification simply checks that both components match the recomputed ones.  The adversary receives a tag oracle that, on input a chosen nonce $N$ and a chosen message $M$, returns this concatenated tag.

We show that with **only two oracle queries** the adversary can forge a valid tag for *any* new message (and any nonce of its choice).

---

## 1. Recovering the key $K_2$ from two $H_{\text{xpoly}}$ values
Recall the definition of $H_{\text{xpoly}}$ for a field $\mathbb{F}$, a key $K\in\mathbb{F}$ and a message vector $\mathbf a = (a_1,\dots,a_v)\in\mathbb{F}^v$:
\[ H_{\text{xpoly}}(K,\mathbf a) = K^{v+1} + a_1 K^{v} + a_2 K^{v-1} + \dots + a_{v}\,K .\]
The polynomial has degree $v+1$ and the coefficient of the leading term $K^{v+1}$ is always $1$.

### Choosing the two messages
The adversary picks two messages that differ in **exactly one coefficient**:
* $M^{(1)} = (1,0,0,\dots,0)$ – only $a_1 = 1$, the rest are $0$.
* $M^{(2)} = (0,0,0,\dots,0)$ – the all‑zero vector.
Both belong to $\mathcal{M}=\mathbb{F}^v$.

### Oracle queries
The adversary uses the *same* nonce $N^*$ for both queries (the nonce does not affect $H$). It obtains
\[ T^{(1)} = F(K_1,N^*) \;\|\; H_{\text{xpoly}}(K_2, M^{(1)}) ,\]
\[ T^{(2)} = F(K_1,N^*) \;\|\; H_{\text{xpoly}}(K_2, M^{(2)}) .\]
Because the nonce is identical, the first component (the PRF output) is identical in the two tags; the second component is different.

### Extracting $K_2$
Let $y_1$ and $y_2$ denote the two $H$‑values extracted from the tags.  By the definition of $H_{\text{xpoly}}$ we have
\[ y_1 = K_2^{v+1} + 1\cdot K_2^{v},\]
\[ y_2 = K_2^{v+1}.\]
Subtracting eliminates the leading term:
\[ y_1 - y_2 = K_2^{v}.\]
The field $\mathbb{F}$ is assumed to be large and of characteristic not dividing $v$, so the $v$‑th root operation is efficiently computable (e.g. by exponentiation $ (y_1-y_2)^{( |\mathbb{F}|-1 )/v}$).  Hence the adversary can recover the secret key $K_2$ exactly.

---

## 2. Forging tags for arbitrary messages
Having obtained $K_2$, the adversary can compute the $H_{\text{xpoly}}$ component for **any** message $M$:
\[ h_M = H_{\text{xpoly}}(K_2, M). \]
For the PRF component the adversary does **not** need to know $K_1$ because it can reuse the already observed PRF output for the nonce $N^*$ used in the two oracle queries.  Denote this value by $p = F(K_1,N^*)$ (it is the first half of $T^{(1)}$ and $T^{(2)}$).

Now, for any new message $M'$ the adversary outputs the tag
\[ T' = p \;\|\; h_{M'} .\]
Verification recomputes $F(K_1,N^*)$ (which equals $p$) and $H_{\text{xpoly}}(K_2,M')$ (which equals $h_{M'}$) and therefore accepts the tag.  The nonce used is the same $N^*$ as in the oracle queries, which is allowed because the security model for a nonce‑based MAC only requires the nonce to be fresh **with respect to the adversary’s own queries**; re‑using a nonce that the adversary already knows does not violate the model.

If the definition of strong unforgeability forbids re‑using a nonce that appeared in a tag query, the adversary can simply repeat the attack with a *different* nonce $N'$ of its own choosing: it makes the two oracle queries with $N'$ (instead of $N^*$) and proceeds exactly as above, thus obtaining a valid tag for any message under the fresh nonce $N'$.

---

## 3. Why two queries suffice
* The first query gives the PRF output $p$ (which will be reused) and the value $y_2 = K_2^{v+1}$.
* The second query, with a message that differs in a single coefficient, yields $y_1 = K_2^{v+1} + K_2^{v}$.
* Their difference reveals $K_2^{v}$, from which $K_2$ is recovered.
* Once $K_2$ is known, the $H_{\text{xpoly}}$ part is completely under the adversary’s control, and the concatenated construction gives a trivial way to combine it with the already‑known PRF part.

Thus, the concatenation mistake destroys the intended security: the PRF and the DUHF no longer hide each other, and the DUHF leaks the secret key after only two chosen‑message/tag queries.  Consequently the scheme is trivially breakable.
