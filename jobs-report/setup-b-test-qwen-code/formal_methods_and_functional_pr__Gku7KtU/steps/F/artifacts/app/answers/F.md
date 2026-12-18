# Question F — Count of appearances of $\sigma_{\text{zero}}[x \mapsto -1]$

## Solution

We count how many times the state $\sigma^* \equiv \sigma_{\text{zero}}[x \mapsto -1]$ appears in the derivation tree, on both the left and right sides of every transition $\langle s, \sigma \rangle \to \sigma'$.

By definition, $\sigma^*$ maps $x \mapsto -1$ and every other variable to $0$. In particular:

$$\sigma^*(x) = -1 \qquad \sigma^*(y) = 0$$

and $\sigma^*(z) = 0$ for any variable $z \notin \{x, y\}$.

For comparison, the state $\sigma_a = \{x \mapsto -1, y \mapsto 3\}$ produced after the full body is **not** equal to $\sigma^*$, since $\sigma^*(y) = 0$ but $\sigma_a(y) = 3$.

---

### Complete derivation tree (all transitions listed)

We list every transition node in the tree, from root to leaves, and check whether the left or right state equals $\sigma^*$.

---

#### Node 1 (root — outer $\text{WhT}_{\text{NS}}$)

$$\langle \text{outer\_while},\; \sigma_0 \rangle \to \sigma_1$$

- Left: $\sigma_0 = \{x \mapsto 1, y \mapsto 0\} \neq \sigma^*$ (since $\sigma_0(x) = 1 \neq -1$).
- Right: $\sigma_1 = \sigma_a = \{x \mapsto -1, y \mapsto 3\} \neq \sigma^*$ (since $\sigma_1(y) = 3 \neq 0$).

#### Node 2 (premise of outer $\text{WhT}_{\text{NS}}$ — inner $\text{WhT}_{\text{NS}}$)

$$\langle \text{inner\_while},\; \sigma_0 \rangle \to \sigma_1$$

- Left: $\sigma_0 \neq \sigma^*$.
- Right: $\sigma_1 \neq \sigma^*$.

#### Node 3 (premise of inner $\text{WhT}_{\text{NS}}$ — $\text{Seq}_{\text{NS}}$)

$$\langle x := x - 2 \texttt{; } y := y + 3,\; \sigma_0 \rangle \to \sigma_a$$

- Left: $\sigma_0 \neq \sigma^*$.
- Right: $\sigma_a = \sigma_1 \neq \sigma^*$.

#### Node 4 (premise of $\text{Seq}_{\text{NS}}$ — first $\text{Ass}_{\text{NS}}$)

$$\langle x := x - 2,\; \sigma_0 \rangle \to \sigma^*$$

- Left: $\sigma_0 \neq \sigma^*$.
- Right: $\sigma^*$ ✓ (1st appearance).

This is a leaf. The result is $\sigma^* = \sigma_0[x \mapsto \mathcal{A}[\![x-2]\!]\sigma_0] = \sigma_0[x \mapsto 1-2] = \sigma_0[x \mapsto -1] = \sigma^*$.

#### Node 5 (second premise of $\text{Seq}_{\text{NS}}$ — second $\text{Ass}_{\text{NS}}$)

$$\langle y := y + 3,\; \sigma^* \rangle \to \sigma_a$$

- Left: $\sigma^*$ ✓ (2nd appearance).
- Right: $\sigma_a = \sigma^*[y \mapsto \mathcal{A}[\![y+3]\!]\sigma^*] = \sigma^*[y \mapsto 0+3] = \sigma^*[y \mapsto 3] = \{x \mapsto -1, y \mapsto 3\} \neq \sigma^*$ (since the right state has $y \mapsto 3$ while $\sigma^*$ has $y \mapsto 0$).

#### Node 6 (second premise of inner $\text{WhT}_{\text{NS}}$ — inner while re-entered)

$$\langle \text{inner\_while},\; \sigma_a \rangle \to \sigma_1$$

- Left: $\sigma_a = \sigma_1 \neq \sigma^*$.
- Right: $\sigma_1 \neq \sigma^*$.

#### Node 7 (leaf of inner while — $\text{WhF}_{\text{NS}}$)

$$\langle \text{inner\_while},\; \sigma_1 \rangle \to \sigma_1$$

- Left: $\sigma_1 \neq \sigma^*$.
- Right: $\sigma_1 \neq \sigma^*$.

#### Node 8 (premise of outer $\text{WhT}_{\text{NS}}$ — outer while re-entered)

$$\langle \text{outer\_while},\; \sigma_1 \rangle \to \sigma_f$$

- Left: $\sigma_1 \neq \sigma^*$.
- Right: $\sigma_f = \sigma_1 \neq \sigma^*$.

#### Node 9 (leaf of outer while — $\text{WhF}_{\text{NS}}$)

$$\langle \text{outer\_while},\; \sigma_1 \rangle \to \sigma_1$$

- Left: $\sigma_1 \neq \sigma^*$.
- Right: $\sigma_1 \neq \sigma^*$.

---

## Conclusion

The state $\sigma_{\text{zero}}[x \mapsto -1]$ appears exactly **2 times**:

1. Once on the **right** of the first assignment $\langle x := x - 2, \sigma_0 \rangle \to \sigma^*$.
2. Once on the **left** of the second assignment $\langle y := y + 3, \sigma^* \rangle \to \sigma_a$.

No other transition in the tree has $\sigma^*$ on either side.

**Answer: 2**
