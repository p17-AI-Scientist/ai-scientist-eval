# Problem 1G — Forging Tags in a Broken Concatenation-Based MAC

## The Flawed Construction

The developer computes the tag as a **concatenation** of the two outputs:

$$\operatorname{Tag}(K_1, K_2, N, M) = F(K_1, N) \,\|\, H_{\text{xpoly}}(K_2, M)$$

and verifies by checking both components independently:

$$\operatorname{Vfy}(K_1, K_2, N, M, \tau_A \parallel \tau_B) = \text{accept} \iff \tau_A = F(K_1, N) \text{ and } \tau_B = H_{\text{xpoly}}(K_2, M)$$

The critical flaw is that the hash output is **directly revealed** in the tag. In the correct Carter-Wegman construction, the PRF and hash are added together in the field, hiding each component. With concatenation, the adversary sees each component separately.

---

## The Attack

The adversary proceeds as follows:

### Step 1: Query two messages under the same nonce

Choose an arbitrary nonce $N_1$ and two carefully chosen messages:

- $M_1 = (0, 0, \ldots, 0)$ (the all-zero vector in $\mathbb{F}^v$)
- $M_2 = (1, 0, \ldots, 0)$ (the vector with first component 1, rest 0)

Query the tag oracle:
- $\tau_1 = \operatorname{Tag}(K_1, K_2, N_1, M_1)$, then split to obtain $h_1 = H_{\text{xpoly}}(K_2, M_1)$
- $\tau_2 = \operatorname{Tag}(K_1, K_2, N_1, M_2)$, then split to obtain $h_2 = H_{\text{xpoly}}(K_2, M_2)$

### Step 2: Recover the hash key $K_2$

By the definition of $H_{\text{xpoly}}$:

$$H_{\text{xpoly}}(K, (a_1, \ldots, a_v)) = K^{v+1} + a_1 K^v + a_2 K^{v-1} + \cdots + a_v K$$

Therefore:
- $h_1 = H_{\text{xpoly}}(K_2, \vec{0}) = K_2^{v+1}$
- $h_2 = H_{\text{xpoly}}(K_2, (1, 0, \ldots, 0)) = K_2^{v+1} + 1 \cdot K_2^v + 0 + \cdots + 0 = K_2^{v+1} + K_2^v$

Subtracting:

$$h_2 - h_1 = (K_2^{v+1} + K_2^v) - K_2^{v+1} = K_2^v$$

The adversary now knows $K_2^{v+1}$ and $K_2^v$. If $K_2 \neq 0$, the adversary recovers:

$$K_2 = \frac{K_2^{v+1}}{K_2^v} = \frac{h_1}{h_2 - h_1}$$

If $K_2 = 0$, then $h_1 = h_2 = 0$, and the adversary detects this. In this degenerate case, $H_{\text{xpoly}}(K_2, M) = 0$ for **all** messages $M$, so the hash is constantly zero and the adversary can forge trivially by computing $\tau^* = F(K_1, N_1) \parallel 0$.

*(Note: In the special case $v = 1$, an even simpler recovery works. Choosing $M_1 = (0)$ and $M_2 = (1)$ yields $h_1 = K_2^2$ and $h_2 = K_2^2 + K_2$, so $K_2 = h_2 - h_1$.)*

### Step 3: Forge a valid tag for any message $M^*$

For any desired message $M^* = (a_1, \ldots, a_v)$, the adversary computes:

$$h^* = H_{\text{xpoly}}(K_2, M^*) = K_2^{v+1} + a_1 K_2^v + a_2 K_2^{v-1} + \cdots + a_v K_2$$

This is a straightforward polynomial evaluation in the field $\mathbb{F}$.

### Step 4: Output the forgery

The adversary outputs:

$$(N_1, \; M^*, \; F(K_1, N_1) \parallel h^*)$$

where $F(K_1, N_1)$ was directly obtained from the tag oracle in Step 1.

---

## Verification of the Forgery

The forgery $(N_1, M^*, \tau^*)$ is valid because:

1. **Verification passes:**
   - The PRF part matches: the tag component $F(K_1, N_1)$ was learned from the oracle, and $\operatorname{Vfy}$ checks $\tau_A = F(K_1, N_1)$, which holds.
   - The hash part matches: $\tau_B = h^* = H_{\text{xpoly}}(K_2, M^*)$ by construction, so $\operatorname{Vfy}$ checks $\tau_B = H_{\text{xpoly}}(K_2, M^*)$, which also holds.

2. **The forgery is fresh:** The adversary queried $(N_1, M_1)$ and $(N_1, M_2)$, and $M^*$ can be chosen to be different from both $M_1$ and $M_2$ (indeed, $M^*$ can be any message of the adversary's choice). Thus the nonce-message pair $(N_1, M^*)$ was never submitted to the oracle.

---

## Summary

| Aspect | Correct Carter-Wegman | Broken Concatenation |
|--------|----------------------|---------------------|
| Tag | $F(K_1, N) + H(K_2, M)$ | $F(K_1, N) \parallel H(K_2, M)$ |
| Hash revealed? | No (hidden by addition) | **Yes** (second component is $H(K_2, M)$ directly) |
| Key recovery | Impossible | **Trivial** — 2 queries recover $K_2$ |
| Forgery | Requires $H(K_2, M^*) - H(K_2, M_i)$ to match (bounded by $\epsilon$) | **Unconditional** — the adversary computes the exact hash value |

The fundamental lesson is that in Carter-Wegman MACs, the PRF and hash must be combined **in the same algebraic structure** (field addition) so that neither component is individually revealed. Concatenation defeats this protection entirely.
