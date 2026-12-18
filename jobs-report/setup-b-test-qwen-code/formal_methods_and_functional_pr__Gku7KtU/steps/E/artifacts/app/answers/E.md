# Question E — Count of appearances of $\sigma_{\text{zero}}[x \mapsto 1]$

## Solution

We need to count how many times the state $\sigma_0 \equiv \sigma_{\text{zero}}[x \mapsto 1]$ appears anywhere in the derivation tree — on both the left-hand side (input) and the right-hand side (output) of every transition $\langle s, \sigma \rangle \to \sigma'$.

By definition, $\sigma_0(y) = 0$ for every variable $y \neq x$, and $\sigma_0(x) = 1$. So $\sigma_0$ is the state that maps $x \mapsto 1$ and all other variables to $0$.

---

### Full derivation tree

We now list **every** transition node in the derivation tree, from the root down.

---

#### Root node (outer while, initial state)

$$\langle \text{while } y = 0 \texttt{ do body end},\; \sigma_0 \rangle \to \sigma_1 \quad \leftarrow \sigma_0 \text{ on LEFT (1st)}$$

---

#### First premise of outer $\text{WhT}_{\text{NS}}$ (inner while, $\sigma_0$)

$$\langle \text{while } x > 0 \texttt{ do body end},\; \sigma_0 \rangle \to \sigma_1 \quad \leftarrow \sigma_0 \text{ on LEFT (2nd)}$$

---

##### First premise of inner $\text{WhT}_{\text{NS}}$ (sequence, $\sigma_0$)

$$\langle x := x - 2 \texttt{; } y := y + 3,\; \sigma_0 \rangle \to \sigma_a \quad \leftarrow \sigma_0 \text{ on LEFT (3rd)}$$

---

###### First premise of $\text{Seq}_{\text{NS}}$ (first assignment, $\sigma_0$)

$$\langle x := x - 2,\; \sigma_0 \rangle \to \sigma_0' \quad \leftarrow \sigma_0 \text{ on LEFT (4th)}$$

This is a leaf (rule $\text{Ass}_{\text{NS}}$). The output is $\sigma_0' = \sigma_{\text{zero}}[x \mapsto -1] \neq \sigma_0$.

###### Second premise of $\text{Seq}_{\text{NS}}$ (second assignment, $\sigma_0'$)

$$\langle y := y + 3,\; \sigma_0' \rangle \to \sigma_a \quad \leftarrow \sigma_0' \text{ on LEFT (not } \sigma_0)$$

This is a leaf (rule $\text{Ass}_{\text{NS}}$). The output is $\sigma_a = \{x \mapsto -1, y \mapsto 3\} \neq \sigma_0$.

---

##### Second premise of inner $\text{WhT}_{\text{NS}}$ (inner while re-entered, $\sigma_a$)

$$\langle \text{while } x > 0 \texttt{ do body end},\; \sigma_a \rangle \to \sigma_1 \quad \leftarrow \sigma_a \neq \sigma_0 \text{ on LEFT}$$

This premise is proved by $\text{WhF}_{\text{NS}}$:

$$\langle \text{while } x > 0 \texttt{ do body end},\; \sigma_1 \rangle \to \sigma_1 \quad \leftarrow \sigma_1 \text{ on LEFT and RIGHT (not } \sigma_0)$$

---

#### Second premise of outer $\text{WhT}_{\text{NS}}$ (outer while re-entered, $\sigma_1$)

$$\langle \text{while } y = 0 \texttt{ do body end},\; \sigma_1 \rangle \to \sigma_f \quad \leftarrow \sigma_1 \neq \sigma_0 \text{ on LEFT}$$

This premise is proved by $\text{WhF}_{\text{NS}}$:

$$\langle \text{while } y = 0 \texttt{ do body end},\; \sigma_1 \rangle \to \sigma_1 \quad \leftarrow \sigma_1 \text{ on LEFT and RIGHT (not } \sigma_0)$$

Thus $\sigma_f = \sigma_1$.

---

### Summary of all appearances of $\sigma_0$

| # | Transition | Side |
|---|-----------|------|
| 1 | $\langle \text{outer\_while}, \sigma_0 \rangle \to \sigma_1$ | LEFT |
| 2 | $\langle \text{inner\_while}, \sigma_0 \rangle \to \sigma_1$ | LEFT |
| 3 | $\langle \text{seq}, \sigma_0 \rangle \to \sigma_a$ | LEFT |
| 4 | $\langle x := x - 2, \sigma_0 \rangle \to \sigma_0'$ | LEFT |

No transition produces $\sigma_0$ on its right-hand side (all right-hand sides are $\sigma_0' = \sigma_{\text{zero}}[x \mapsto -1]$ or $\sigma_1 = \{x \mapsto -1, y \mapsto 3\}$).

---

## Conclusion

The state $\sigma_{\text{zero}}[x \mapsto 1]$ appears exactly **4 times**, all as input states of successive transitions along the single execution path (root, inner while entry, sequence entry, and first assignment entry).

**Answer: 4**
