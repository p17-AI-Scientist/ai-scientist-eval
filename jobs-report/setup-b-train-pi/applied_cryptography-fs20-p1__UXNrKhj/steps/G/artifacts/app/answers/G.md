# Problem 1G: Breaking the Concatenated Carter-Wegman MAC

## The Broken Construction

The developer mis-implements the Carter-Wegman construction by **concatenating** the two components instead of adding them:

- **Tag**$(K_1, K_2, N, M) = \big(F(K_1, N),\; \text{H}_{\text{xpoly}}(K_2, M)\big)$, i.e., the tag is a pair $(t_1, t_2)$ where $t_1 = F(K_1, N)$ and $t_2 = \text{H}_{\text{xpoly}}(K_2, M)$.
- **Verify**$(K_1, K_2, N, M, (t_1, t_2))$: Output $1$ iff $t_1 = F(K_1, N)$ **and** $t_2 = \text{H}_{\text{xpoly}}(K_2, M)$.

The verification algorithm checks each component independently. This is the critical flaw: in the correct construction, the PRF output "covers" (masks) the DUHF output via group addition, making $H(K_2, M)$ hidden from the adversary. With concatenation, the adversary sees both values directly.

---

## Attack

The adversary chooses two simple queries with messages of length $v = 1$ (single field elements), since $\text{H}_{\text{xpoly}}$ simplifies dramatically in this case.

### Step 1: Two Oracle Queries

Let $\mathbb{F}$ be the underlying field. The adversary chooses:

- **Query 1**: $(N_1, M_1)$ where $M_1 = (a_1)$ for some chosen $a_1 \in \mathbb{F}$.
  - Returns tag $T_1 = \big(F(K_1, N_1),\; K_2^2 + a_1 K_2\big)$.

- **Query 2**: $(N_2, M_2)$ where $M_2 = (a_2)$ for some chosen $a_2 \in \mathbb{F}$ with $a_2 \neq a_1$.
  - Returns tag $T_2 = \big(F(K_1, N_2),\; K_2^2 + a_2 K_2\big)$.

The adversary extracts the second components:
$$h_1 = K_2^2 + a_1 K_2, \qquad h_2 = K_2^2 + a_2 K_2.$$

### Step 2: Recover $K_2$

Subtract the two equations:
$$h_1 - h_2 = (K_2^2 + a_1 K_2) - (K_2^2 + a_2 K_2) = (a_1 - a_2) K_2.$$

Since $a_1 \neq a_2$, the field element $a_1 - a_2$ has a multiplicative inverse in $\mathbb{F}$. Therefore:
$$K_2 = (h_1 - h_2) \cdot (a_1 - a_2)^{-1}.$$

The adversary recovers the entire DUHF secret key $K_2$.

### Step 3: Forge Any Tag

With $K_2$ known, the adversary can compute $\text{H}_{\text{xpoly}}(K_2, M)$ for **any** message $M$ and **any** message length $v$.

The adversary then forges on a nonce already seen but with a new message. Specifically, let $M^* = (a^*)$ for some $a^* \neq a_1$, and set $N^* = N_1$ (a previously used nonce). The adversary computes:
$$h^* = \text{H}_{\text{xpoly}}(K_2, M^*) = K_2^2 + a^* K_2,$$
and obtains $f = F(K_1, N_1)$ directly from $T_1$.

The forgery is $(N^*, M^*, (f, h^*))$, which is:
- **Valid**: $\text{Verify}$ checks $f = F(K_1, N_1)$ (true, obtained from $T_1$) and $h^* = \text{H}_{\text{xpoly}}(K_2, M^*)$ (true, computed with the known $K_2$).
- **A forgery**: The pair $(N^*, M^*) = (N_1, M^*)$ was not queried (the query was $(N_1, M_1)$ and $M^* \neq M_1$), so this is a valid SUF forgery.

---

## Why This Works (and Why the Correct Construction Does Not)

The fundamental issue is that **concatenation leaks both components independently**. In the correct Carter-Wegman construction, the tag is:
$$t = F(K_1, N) + \text{H}_{\text{xpoly}}(K_2, M),$$
where $+$ is a group operation on $\mathcal{T}$. An adversary sees the **sum**, not the individual values. Without knowing $F(K_1, N)$, the adversary cannot isolate $\text{H}_{\text{xpoly}}(K_2, M)$, and therefore cannot recover $K_2$ by solving a system of polynomial equations.

With concatenation, the adversary sees both $F(K_1, N)$ and $\text{H}_{\text{xpoly}}(K_2, M)$ outright, completely defeating the masking property that makes the Carter-Wegman construction secure.

---

## Summary

- **Two queries** with messages of length $v = 1$ yield two linear equations in the single unknown $K_2$.
- Subtracting eliminates the quadratic term, allowing $K_2$ to be recovered via simple field arithmetic.
- Once $K_2$ is known, the adversary can forge tags for **any** message, since $\text{H}_{\text{xpoly}}(K_2, M)$ is efficiently computable for any $M$.
- The attack exploits the fact that concatenation provides **no masking** between the PRF and DUHF components.
