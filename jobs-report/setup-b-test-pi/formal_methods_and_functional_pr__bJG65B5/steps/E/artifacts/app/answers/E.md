# Question E: Number of appearances of state $\sigma_{\text{zero}}[x \mapsto 1]$

## Notation

Let $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1] = [x \mapsto 1, \; y \mapsto 0]$.

The question asks us to count every occurrence of $\sigma_0$ as the second argument (the state) of any judgment $\langle s, \sigma \rangle \to \sigma'$ in the derivation tree, whether on the left (input state) or right (output state) of the $\to$.

## Full Derivation Tree

The complete derivation tree for $\langle \text{outer\_while}, \sigma_0 \rangle \to \sigma_2$ (where $\sigma_2 = [x \mapsto -1, y \mapsto 3]$) is:

```
⟨outer_while, σ₀⟩ → σ₂
│  ┌────────── WhT_NS ──────────┐
│  │   Premise 1:               │   Premise 2:
│  │   ⟨inner_while, σ₀⟩ → σ₂    │   ⟨outer_while, σ₂⟩ → σ₂
│  │   │  ┌───────── WhT_NS ─────┤  ───── WhF_NS ─────
│  │  ┌─┤   Premise 1:           │
│  │  │ │   ⟨body, σ₀⟩ → σ₂       │
│  │  │ │   │  ┌────── Seq_NS ───┐
│  │  │ │  ┌─┤   Premise 1:       ├── Premise 2:
│  │  │ │  │ │   ⟨x:=x-2, σ₀⟩ → σ₁
│  │  │ │  │ └─┤   Premise 2:
│  │  │ │     │   ⟨y:=y+3, σ₁⟩ → σ₂
│  │  │ │     │
│  │  │ │     │
│  │  │ └─────┘
│  │  │
│  │  └─ Premise 2:
│  │     ⟨inner_while, σ₂⟩ → σ₂
│  │     ───── WhF_NS ─────
└──┘
```

## Counting Appearances of $\sigma_0$

### Left side of $\to$ (initial states)

The judgment $\langle s, \sigma_0 \rangle \to \dots$ appears for the following subprograms:

1. $\langle x := x - 2, \; \sigma_0 \rangle \to \sigma_1$ — assignment executed in the body
2. $\langle x := x - 2;\; y := y + 3, \; \sigma_0 \rangle \to \sigma_2$ — the sequential composition in the body
3. $\langle \text{inner\_while}, \; \sigma_0 \rangle \to \sigma_2$ — premise of inner loop's $\text{WhT}_{\text{NS}}$ (executing body from $\sigma_0$)
4. $\langle \text{outer\_while}, \; \sigma_0 \rangle \to \sigma_2$ — the root goal

That gives **4** appearances on the left.

### Right side of $\to$ (final states)

Could $\sigma_0$ appear as a result of any transition? For this to happen, some judgment $\langle s, \sigma' \rangle \to \sigma_0$ must exist in the tree.

Looking at all transitions in the tree, the only final states are:
- $\sigma_1 = [x \mapsto -1, y \mapsto 0]$ (from $\text{Ass}_{\text{NS}}$ on $x := x - 2$)
- $\sigma_2 = [x \mapsto -1, y \mapsto 3]$ (from $\text{Seq}_{\text{NS}}$ on the body, and from both $\text{WhF}_{\text{NS}}$ rules)

None of these equal $\sigma_0 = [x \mapsto 1, y \mapsto 0]$. Therefore, $\sigma_0$ appears **0** times on the right.

## Answer

The state $\sigma_{\text{zero}}[x \mapsto 1]$ appears exactly **4** times in the derivation tree.

$$\boxed{4}$$
