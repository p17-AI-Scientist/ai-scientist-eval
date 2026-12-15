# Question G: Number of appearances of state $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$

## Notation

Let us denote:
- $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1] = [x \mapsto 1,\; y \mapsto 0]$
- $\sigma_1 = [x \mapsto -1,\; y \mapsto 0]$
- $\sigma_2 = \sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3] = [x \mapsto -1,\; y \mapsto 3]$ (the state in question)

## Complete Derivation Tree (from Question F)

The full derivation tree consists of the following 7 judgments:

| # | Judgment | Rule |
|---|----------|------|
| 1 | $\langle \text{outer\_while},\; \sigma_0 \rangle \to \sigma_2$ | $\text{WhT}_{\text{NS}}$ (root) |
| 2 | $\langle \text{inner\_while},\; \sigma_0 \rangle \to \sigma_2$ | $\text{WhT}_{\text{NS}}$ |
| 3 | $\langle x := x - 2;\; y := y + 3,\; \sigma_0 \rangle \to \sigma_2$ | $\text{Seq}_{\text{NS}}$ |
| 4 | $\langle x := x - 2,\; \sigma_0 \rangle \to \sigma_1$ | $\text{Ass}_{\text{NS}}$ |
| 5 | $\langle y := y + 3,\; \sigma_1 \rangle \to \sigma_2$ | $\text{Ass}_{\text{NS}}$ |
| 6 | $\langle \text{inner\_while},\; \sigma_2 \rangle \to \sigma_2$ | $\text{WhF}_{\text{NS}}$ |
| 7 | $\langle \text{outer\_while},\; \sigma_2 \rangle \to \sigma_2$ | $\text{WhF}_{\text{NS}}$ |

## Counting Appearances of $\sigma_2 = [x \mapsto -1, y \mapsto 3]$

### Left side of $\to$ (input state)

Examining each judgment:

- Judgment 6: $\langle \text{inner\_while},\; \sigma_2 \rangle \to \sigma_2$ — $\sigma_2$ appears **on the left**. ✅
- Judgment 7: $\langle \text{outer\_while},\; \sigma_2 \rangle \to \sigma_2$ — $\sigma_2$ appears **on the left**. ✅

No other judgment has $\sigma_2$ on the left side.

**Left side count: 2**

### Right side of $\to$ (output state)

Examining each judgment:

- Judgment 1: $\langle \text{outer\_while},\; \sigma_0 \rangle \to \sigma_2$ — $\sigma_2$ appears **on the right**. ✅
- Judgment 2: $\langle \text{inner\_while},\; \sigma_0 \rangle \to \sigma_2$ — $\sigma_2$ appears **on the right**. ✅
- Judgment 3: $\langle x := x - 2;\; y := y + 3,\; \sigma_0 \rangle \to \sigma_2$ — $\sigma_2$ appears **on the right**. ✅
- Judgment 5: $\langle y := y + 3,\; \sigma_1 \rangle \to \sigma_2$ — $\sigma_2$ appears **on the right**. ✅
- Judgment 6: $\langle \text{inner\_while},\; \sigma_2 \rangle \to \sigma_2$ — $\sigma_2$ appears **on the right**. ✅
- Judgment 7: $\langle \text{outer\_while},\; \sigma_2 \rangle \to \sigma_2$ — $\sigma_2$ appears **on the right**. ✅

All judgments except Judgment 4 produce $\sigma_2$ as their output.

**Right side count: 6**

## Answer

The state $\sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$ appears exactly **8** times (2 on the left + 6 on the right).

$$\boxed{8}$$
