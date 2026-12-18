# Question F — Count of appearances of $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$

## Solution

We count how many times the state $\sigma^{**} \equiv \sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ appears in the derivation tree, on both the left-hand side (input) and the right-hand side (output) of every transition $\langle s, \sigma \rangle \to \sigma'$.

By definition, $\sigma^{**}$ maps $x \mapsto -1$, $y \mapsto 3$, and every other variable to $0$.

---

### Full derivation tree (all transitions)

The derivation tree consists of the following transition nodes:

---

#### Node 1 — Root (outer $\text{WhT}_{\text{NS}}$)

$$\langle O,\; \sigma_0 \rangle \to \sigma_1$$

- Left: $\sigma_0 = \{x \mapsto 1, y \mapsto 0\} \neq \sigma^{**}$ (since $\sigma_0(x) = 1 \neq -1$).
- Right: $\sigma_1 = \{x \mapsto -1, y \mapsto 3\} = \sigma^{**}$ ✓ **(1st)**

---

#### Node 2 — First premise of root (inner $\text{WhT}_{\text{NS}}$ from $\sigma_0$)

$$\langle I,\; \sigma_0 \rangle \to \sigma_1$$

- Left: $\sigma_0 \neq \sigma^{**}$.
- Right: $\sigma_1 = \sigma^{**}$ ✓ **(2nd)**

---

##### Node 3 — First premise of Node 2 (sequential composition from $\sigma_0$)

$$\langle S,\; \sigma_0 \rangle \to \sigma_a \qquad(\text{where } \sigma_a = \{x \mapsto -1, y \mapsto 3\})$$

- Left: $\sigma_0 \neq \sigma^{**}$.
- Right: $\sigma_a = \sigma^{**}$ ✓ **(3rd)**

---

###### Node 4 — First premise of Node 3 (first assignment from $\sigma_0$) — leaf

$$\langle x := x - 2,\; \sigma_0 \rangle \to \sigma^* \qquad(\sigma^* = \{x \mapsto -1, y \mapsto 0\})$$

- Left: $\sigma_0 \neq \sigma^{**}$.
- Right: $\sigma^* \neq \sigma^{**}$ (since $\sigma^*(y) = 0 \neq 3$).

---

###### Node 5 — Second premise of Node 3 (second assignment from $\sigma^*$) — leaf

$$\langle y := y + 3,\; \sigma^* \rangle \to \sigma_a$$

- Left: $\sigma^* \neq \sigma^{**}$ (since $\sigma^*(y) = 0 \neq 3$).
- Right: $\sigma_a = \sigma^{**}$ ✓ **(4th)**

---

##### Node 6 — Second premise of Node 2 (inner while from $\sigma_a$) — $\text{WhF}_{\text{NS}}$ leaf

$$\langle I,\; \sigma_a \rangle \to \sigma_1$$

Since $\sigma_a = \sigma_1 = \sigma^{**}$, both sides match:

- Left: $\sigma_a = \sigma^{**}$ ✓ **(5th)**
- Right: $\sigma_1 = \sigma^{**}$ ✓ **(6th)**

---

#### Node 7 — Second premise of root (outer while from $\sigma_1$) — $\text{WhF}_{\text{NS}}$ leaf

$$\langle O,\; \sigma_1 \rangle \to \sigma_f \qquad(\sigma_f = \sigma_1)$$

Since $\sigma_1 = \sigma^{**}$:

- Left: $\sigma_1 = \sigma^{**}$ ✓ **(7th)**
- Right: $\sigma_f = \sigma_1 = \sigma^{**}$ ✓ **(8th)**

---

### Summary of all appearances of $\sigma^{**}$

| # | Node | Transition | Side |
|---|------|-----------|------|
| 1 | 1 | $\langle O, \sigma_0 \rangle \to \sigma_1$ | Right |
| 2 | 2 | $\langle I, \sigma_0 \rangle \to \sigma_1$ | Right |
| 3 | 3 | $\langle S, \sigma_0 \rangle \to \sigma_a$ | Right |
| 4 | 5 | $\langle y := y+3, \sigma^* \rangle \to \sigma_a$ | Right |
| 5 | 6 | $\langle I, \sigma_a \rangle \to \sigma_1$ | Left |
| 6 | 6 | $\langle I, \sigma_a \rangle \to \sigma_1$ | Right |
| 7 | 7 | $\langle O, \sigma_1 \rangle \to \sigma_f$ | Left |
| 8 | 7 | $\langle O, \sigma_1 \rangle \to \sigma_f$ | Right |

---

## Conclusion

The state $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ appears exactly **8 times** in the derivation tree:

- **4 times on the right-hand side** — at the root of the inner while, the sequence, and the second assignment — representing the accumulated state after the body has finished executing (and after the inner while and outer while terminate without further change).
- **4 times on the left-hand side** — at the entry to the inner while body-re-check and the outer while re-check (nodes 6 and 7), and as outputs of those same nodes (since $\text{WhF}_{\text{NS}}$ returns the same state it received).

**Answer: 8**
