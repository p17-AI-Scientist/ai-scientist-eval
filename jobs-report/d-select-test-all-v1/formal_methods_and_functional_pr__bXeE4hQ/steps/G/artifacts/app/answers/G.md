# Answer G

**Number of appearances of the state \(\sigma_{zero}[x \mapsto -1][y \mapsto 3]\): 7**

### Reasoning

The program is
```text
while y = 0 do
    while x > 0 do
        x := x - 2;
        y := y + 3
    end
end
```
and we start from the state \(\sigma_{0}=\sigma_{zero}[x \mapsto 1]\) (so \(x=1, y=0\)).

#### 1.  Derivation tree overview

The big‑step (natural) semantics yields the following transitions (each line is a node of the derivation tree):

1. **Outer while (WhT)**
   \[\langle\texttt{while }y=0\texttt{ do }s\texttt{ end},\sigma_{0}\rangle \to \sigma_{b}\]
   – the body (inner while) is evaluated from \(\sigma_{0}\) to \(\sigma_{b}\).
2. **Inner while (WhT)**
   \[\langle\texttt{while }x>0\texttt{ do }t\texttt{ end},\sigma_{0}\rangle \to \sigma_{b}\]
   – the body (the two assignments) is evaluated from \(\sigma_{0}\) to \(\sigma_{b}\).
3. **First assignment**
   \[\langle x:=x-2,\sigma_{0}\rangle \to \sigma_{a}\]
   where \(\sigma_{a}=\sigma_{zero}[x\mapsto -1][y\mapsto 0]\).
4. **Second assignment**
   \[\langle y:=y+3,\sigma_{a}\rangle \to \sigma_{b}\]
   where \(\sigma_{b}=\sigma_{zero}[x\mapsto -1][y\mapsto 3]\).
5. **Inner while (WhF)**
   \[\langle\texttt{while }x>0\texttt{ do }t\texttt{ end},\sigma_{b}\rangle \to \sigma_{b}\]
   – guard false, loop terminates.
6. **Outer while (WhF)**
   \[\langle\texttt{while }y=0\texttt{ do }s\texttt{ end},\sigma_{b}\rangle \to \sigma_{b}\]
   – guard false, outer loop terminates.

#### 2.  Counting appearances of \(\sigma_{b}=\sigma_{zero}[x\mapsto -1][y\mapsto 3]\)

A state counts **once** for each occurrence on the left‑hand side of a transition and **once** for each occurrence on the right‑hand side.  Using the list above:

| Transition | Left side state | Right side state | Appearances of \(\sigma_{b}\) |
|------------|----------------|-----------------|------------------------------|
| (1) Outer WhT | \(\sigma_{0}\) | \(\sigma_{b}\) | **1** |
| (2) Inner WhT | \(\sigma_{0}\) | \(\sigma_{b}\) | **1** |
| (3) Assignment 1 | – | – | 0 |
| (4) Assignment 2 | \(\sigma_{a}\) | \(\sigma_{b}\) | **1** |
| (5) Inner WhF | \(\sigma_{b}\) | \(\sigma_{b}\) | **2** |
| (6) Outer WhF | \(\sigma_{b}\) | \(\sigma_{b}\) | **2** |

Adding them up: 1 + 1 + 1 + 2 + 2 = **7**.

Hence the state \(\sigma_{zero}[x \mapsto -1][y \mapsto 3]\) appears **seven** times in the derivation tree.
