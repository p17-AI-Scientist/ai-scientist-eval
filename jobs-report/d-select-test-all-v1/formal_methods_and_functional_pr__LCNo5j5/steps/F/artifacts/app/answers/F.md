# Solution: Count of Appearances of $\sigma_{\text{zero}}[x \mapsto -1]$

## Preliminary

From the initial part, the initial state is $\sigma_0 = \sigma_{\text{zero}}[x \mapsto 1]$, where $\sigma_{\text{zero}}(v) = 0$ for every variable $v$. Thus:

$$\sigma_0(x) = 1, \quad \sigma_0(y) = 0, \quad \sigma_0(v) = 0 \text{ for all } v \neq x, y.$$

We note the key equality:

$$\sigma_0[x \mapsto -1] = \sigma_{\text{zero}}[x \mapsto 1][x \mapsto -1] = \sigma_{\text{zero}}[x \mapsto -1],$$

since the second update to $x$ simply overwrites the first. Denote $\sigma_{-1} \equiv \sigma_{\text{zero}}[x \mapsto -1]$ for brevity, so $\sigma_{-1}(x) = -1$ and $\sigma_{-1}(y) = 0$.

## Derivation Tree Recap

From Part A, the full derivation for $\langle S, \sigma_0 \rangle \to \sigma_{\text{final}}$ proceeds as follows:

1. **Outer loop (WhT_NS):** Since $\mathcal{B}[[y = 0]]\sigma_0 = tt$, apply WhT_NS and execute the body $W = \texttt{while } x > 0 \texttt{ do } (x := x - 2 \texttt{;} \ y := y + 3) \texttt{ end}$.

2. **Inner loop (WhT_NS):** Since $\mathcal{B}[[x > 0]]\sigma_0 = tt$, apply WhT_NS and execute body $B = (x := x - 2 \texttt{;} \ y := y + 3)$.

3. **Body execution via Seq_NS:**

   - **Sub-step 3a (Ass_NS for $x := x - 2$):**

     $$\mathcal{A}[[x - 2]]\sigma_0 = \sigma_0(x) - 2 = 1 - 2 = -1.$$

     By the Ass$_{\text{NS}}$ rule:

     $$\frac{}{\langle x := x - 2, \sigma_0 \rangle \to \sigma_0[x \mapsto -1]} \ (\text{Ass}_{\text{NS}})$$

     Since $\sigma_0[x \mapsto -1] = \sigma_{\text{zero}}[x \mapsto -1] = \sigma_{-1}$, this judgment is:

     $$\langle x := x - 2, \sigma_0 \rangle \to \sigma_{-1}.$$

     **This is the first appearance** of $\sigma_{-1}$ — on the **right-hand side** of this transition.

   - **Sub-step 3b (Ass_NS for $y := y + 3$):**

     $$\mathcal{A}[[y + 3]]\sigma_{-1} = \sigma_{-1}(y) + 3 = 0 + 3 = 3.$$

     By the Ass$_{\text{NS}}$ rule:

     $$\frac{}{\langle y := y + 3, \sigma_{-1} \rangle \to \sigma_{-1}[y \mapsto 3]} \ (\text{Ass}_{\text{NS}})$$

     **This is the second appearance** of $\sigma_{-1}$ — on the **left-hand side** of this transition.

   - **Sub-step 3c (Seq_NS):** Compose the two sub-steps:

     $$\frac{\langle x := x - 2, \sigma_0 \rangle \to \sigma_{-1} \quad \langle y := y + 3, \sigma_{-1} \rangle \to \sigma_{-1}[y \mapsto 3]}{\langle x := x - 2 \texttt{;} \ y := y + 3, \sigma_0 \rangle \to \sigma_{-1}[y \mapsto 3]} \ (\text{Seq}_{\text{NS}})$$

     Neither the premise judgments (already counted above) nor this conclusion judgment introduces a new occurrence of $\sigma_{-1}$.

4. **Inner loop termination (WhF_NS):** Since $\mathcal{B}[[x > 0]](\sigma_{-1}[y \mapsto 3]) = -1 > 0 = ff$, apply WhF_NS. This judgment does not involve $\sigma_{-1}$.

5. **Outer loop termination (WhF_NS):** Since $\mathcal{B}[[y = 0]](\sigma_{-1}[y \mapsto 3]) = 3 = 0 = ff$, apply WhF_NS. This judgment does not involve $\sigma_{-1}$.

## Exhaustive Enumeration of All Occurrences

Scanning every judgment node in the derivation tree, the state $\sigma_{\text{zero}}[x \mapsto -1]$ appears in exactly these two transitions:

1. **$\langle x := x - 2, \sigma_0 \rangle \to \sigma_{\text{zero}}[x \mapsto -1]$** — right-hand side, one application of $\text{Ass}_{\text{NS}}$.
2. **$\langle y := y + 3, \sigma_{\text{zero}}[x \mapsto -1] \rangle \to \sigma_{\text{zero}}[x \mapsto -1][y \mapsto 3]$** — left-hand side, one application of $\text{Ass}_{\text{NS}}$.

No other judgment in the tree contains $\sigma_{\text{zero}}[x \mapsto -1]$ on either side.

## Answer

$\boxed{2}$
